"""Experiment 1 (pilot): heterogeneous disagreement vs confidence.

Professional pattern copied from prior work (CAWE-X, Pelrine et al.,
Raman et al., selective-prediction literature):
  leakage cleaning -> independent heterogeneous branches -> calibration ->
  disagreement vs confidence at MATCHED coverage -> AURC / error-AUROC ->
  source-only thresholds -> paired bootstrap CIs -> weak-branch analysis.

Constructs: LIAR (claim veracity) <-> Deceptive Opinion Spam (deceptive reviews).
Models: word TF-IDF LR | char TF-IDF calibrated SVM | stylometric RF.
No transformer branch yet (pilot); no target labels used for training,
calibration, stacking, or thresholds.

Usage:
  python pilot.py --data-dir /path/to/zips --out-dir results/pilot1
Data: liar_dataset.zip (cs.ucsb.edu/~william/data), op_spam_v1.4.zip (myleott.com)
"""
import argparse, json, re, sys, zipfile
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score, average_precision_score, brier_score_loss
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import LinearSVC

sys.path.insert(0, str(Path(__file__).parent))
from metrics import (vote_disagreement, pairwise_js, one_minus_msp, entropy_score,
                     ensemble_prob, ensemble_pred, aurc, selective_risk_at_coverage,
                     threshold_for_coverage, apply_threshold)

SEED = 42
rng_global = np.random.default_rng(SEED)


def norm(t):
    return re.sub(r"\s+", " ", str(t).lower()).strip()


# ---------------- data ----------------
def load_liar(data_dir):
    frames = {}
    with zipfile.ZipFile(Path(data_dir) / "liar_dataset.zip") as z:
        for split in ["train", "valid", "test"]:
            with z.open(f"{split}.tsv") as f:
                df = pd.read_csv(f, sep="\t", header=None, quoting=3,
                                 names=["id", "label", "text"] + [f"c{i}" for i in range(11)])
            frames[split] = df[["text", "label"]].dropna()
    binary = {"pants-fire": 1, "false": 1, "barely-true": 1,
              "half-true": 0, "mostly-true": 0, "true": 0}
    report = {}
    seen = set()
    for split in ["train", "valid", "test"]:  # leakage cleaning
        df = frames[split].copy()
        df["y"] = df["label"].map(binary)
        df = df.dropna(subset=["y"]); df["y"] = df["y"].astype(int)
        df["key"] = df["text"].map(norm)
        before = len(df)
        df = df.drop_duplicates("key")
        overlap = df["key"].isin(seen).sum()
        df = df[~df["key"].isin(seen)]  # remove split overlaps (keep earlier split)
        seen |= set(df["key"])
        report[split] = {"before": int(before), "after": int(len(df)),
                         "overlap_removed": int(overlap), "pos_rate": round(float(df.y.mean()), 3)}
        frames[split] = df[["text", "y"]].reset_index(drop=True)
    return frames, report


def load_opspam(data_dir):
    rows = []
    with zipfile.ZipFile(Path(data_dir) / "op_spam_v1.4.zip") as z:
        for name in z.namelist():
            if not name.endswith(".txt"):
                continue
            parts = name.split("/")
            # op_spam_v1.4/{pos,neg}_polarity/{deceptive,truthful}_from_*/fold*/file
            label = 1 if "deceptive" in parts[2] else 0
            polarity = parts[1]
            text = z.read(name).decode("utf-8", errors="ignore").strip()
            rows.append({"text": text, "y": label, "polarity": polarity})
    df = pd.DataFrame(rows)
    df["key"] = df["text"].map(norm)
    before = len(df)
    df = df.drop_duplicates("key").reset_index(drop=True)
    strat = df["y"].astype(str) + df["polarity"]
    train, rest = train_test_split(df, test_size=0.30, random_state=SEED, stratify=strat)
    strat_r = rest["y"].astype(str) + rest["polarity"]
    valid, test = train_test_split(rest, test_size=0.50, random_state=SEED, stratify=strat_r)
    frames = {"train": train[["text", "y"]].reset_index(drop=True),
              "valid": valid[["text", "y"]].reset_index(drop=True),
              "test": test[["text", "y"]].reset_index(drop=True)}
    report = {k: {"after": int(len(v)), "pos_rate": round(float(v.y.mean()), 3)}
              for k, v in frames.items()}
    report["duplicates_removed"] = int(before - len(df))
    return frames, report


# ---------------- stylometric branch ----------------
LEX = {
    "pronoun_i": {"i", "me", "my", "we", "our"}, "pronoun_they": {"they", "them", "he", "she"},
    "negation": {"not", "no", "never", "n't", "cannot", "don't", "didn't"},
    "certainty": {"always", "never", "definitely", "certainly", "absolutely", "every", "all"},
    "hedge": {"maybe", "perhaps", "probably", "possibly", "might", "seems", "somewhat"},
    "pos": {"good", "great", "best", "excellent", "amazing", "love", "perfect", "wonderful"},
    "neg": {"bad", "worst", "terrible", "awful", "hate", "poor", "horrible", "wrong"},
}

def style_features(texts):
    feats = []
    for t in texts:
        words = re.findall(r"[a-z']+", str(t).lower())
        n = max(len(words), 1)
        sents = max(len(re.findall(r"[.!?]", str(t))), 1)
        row = [len(words), np.mean([len(w) for w in words]) if words else 0,
               len(set(words)) / n, n / sents,
               str(t).count("!") / n, str(t).count("?") / n,
               sum(c.isupper() for c in str(t)) / max(len(str(t)), 1),
               sum(ch.isdigit() for ch in str(t)) / n]
        ws = set(words)
        for lex in LEX.values():
            row.append(sum(w in lex for w in words) / n)
        feats.append(row)
    return np.array(feats, dtype=float)


# ---------------- models ----------------
def make_models():
    word_lr = Pipeline([("tfidf", TfidfVectorizer(ngram_range=(1, 2), max_features=30000,
                                                  sublinear_tf=True, min_df=2)),
                        ("clf", LogisticRegression(max_iter=1000, class_weight="balanced"))])
    char_svm = Pipeline([("tfidf", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5),
                                                   max_features=30000, sublinear_tf=True, min_df=2)),
                         ("clf", CalibratedClassifierCV(
                             LinearSVC(class_weight="balanced", max_iter=3000),
                             method="sigmoid", cv=3))])
    style_rf = Pipeline([("sc", StandardScaler()),
                         ("clf", CalibratedClassifierCV(
                             RandomForestClassifier(n_estimators=400, random_state=SEED,
                                                    class_weight="balanced", n_jobs=-1),
                             method="sigmoid", cv=3))])
    return {"word_lr": (word_lr, lambda x: x),
            "char_svm": (char_svm, lambda x: x),
            "style_rf": (style_rf, style_features)}


def predict_probs(models, texts):
    cols = []
    for name, (model, prep) in models.items():
        cols.append(model.predict_proba(prep(texts))[:, 1])
    return np.column_stack(cols)  # n x 3, order = model names


def scores_from_probs(probs, stacker=None, scaler=None):
    s = {"disagreement_js": pairwise_js(probs),
         "vote_disagreement": vote_disagreement(probs),
         "confidence_1msp": one_minus_msp(probs),
         "entropy": entropy_score(probs)}
    if stacker is not None:
        X = np.column_stack([s["disagreement_js"], s["vote_disagreement"],
                             s["confidence_1msp"], s["entropy"]])
        s["combined_stack"] = stacker.predict_proba(scaler.transform(X))[:, 1]
    return s


def ece(y, p, bins=10):
    y, p = np.asarray(y), np.asarray(p)
    edges = np.linspace(0, 1, bins + 1); out = 0.0
    for i in range(bins):
        m = (p > edges[i]) & (p <= edges[i + 1]) if i else (p >= 0) & (p <= edges[1])
        if m.sum():
            out += m.mean() * abs(y[m].mean() - p[m].mean())
    return float(out)


def boot_diff(y, pred, score_a, score_b, metric="auroc", n_boot=1000, seed=SEED):
    """Paired bootstrap CI for metric(a) - metric(b). Error = positive class."""
    rng = np.random.default_rng(seed)
    err = (pred != y).astype(int)
    def val(s, idx):
        if metric == "auroc":
            return roc_auc_score(err[idx], s[idx]) if len(np.unique(err[idx])) > 1 else np.nan
        return aurc(y[idx], pred[idx], s[idx])
    diffs = []
    for _ in range(n_boot):
        idx = rng.integers(0, len(y), len(y))
        if len(np.unique(err[idx])) < 2:
            continue
        diffs.append(val(score_a, idx) - val(score_b, idx))
    diffs = np.array(diffs)
    return {"diff": round(float(val(score_a, np.arange(len(y))) - val(score_b, np.arange(len(y)))), 4),
            "ci95": [round(float(np.quantile(diffs, .025)), 4),
                     round(float(np.quantile(diffs, .975)), 4)]}


def evaluate_cell(source, target, y, probs, scores, val_scores):
    pred = ensemble_pred(probs); err = (pred != y).astype(int)
    ens_p = ensemble_prob(probs)
    cell = {"source": source, "target": target, "n": int(len(y)),
            "pos_rate": round(float(y.mean()), 3),
            "accuracy": round(float(accuracy_score(y, pred)), 4),
            "macro_f1": round(float(f1_score(y, pred, average="macro")), 4),
            "ece": round(ece(y, ens_p), 4),
            "brier": round(float(brier_score_loss(y, ens_p)), 4),
            "error_rate": round(float(err.mean()), 4), "scores": {}}
    for name, s in scores.items():
        cell["scores"][name] = {
            "error_auroc": round(float(roc_auc_score(err, s)), 4),
            "error_auprc": round(float(average_precision_score(err, s)), 4),
            "aurc": round(float(aurc(y, pred, s)), 4),
            "risk_at_80cov": round(float(selective_risk_at_coverage(y, pred, s, 0.80)), 4),
            "risk_at_90cov": round(float(selective_risk_at_coverage(y, pred, s, 0.90)), 4)}
    # threshold transfer: threshold for 80% coverage on SOURCE validation only
    cell["threshold_transfer_80cov"] = {}
    for name in ["disagreement_js", "confidence_1msp", "combined_stack"]:
        thr = threshold_for_coverage(val_scores[name], 0.80)
        cov, risk = apply_threshold(y, pred, scores[name], thr)
        cell["threshold_transfer_80cov"][name] = {
            "achieved_coverage": round(cov, 4), "selective_risk": round(risk, 4)}
    # paired bootstrap: does disagreement / combined add beyond confidence?
    cell["bootstrap"] = {
        "auroc_js_minus_conf": boot_diff(y, pred, scores["disagreement_js"], scores["confidence_1msp"]),
        "auroc_combined_minus_conf": boot_diff(y, pred, scores["combined_stack"], scores["confidence_1msp"]),
        "aurc_combined_minus_conf": boot_diff(y, pred, scores["combined_stack"], scores["confidence_1msp"], "aurc")}
    # weak-branch / unanimity analysis
    votes = (probs >= 0.5).astype(int)
    unanimous = (votes.sum(1) == 0) | (votes.sum(1) == votes.shape[1])
    cell["unanimous"] = {"share": round(float(unanimous.mean()), 4),
                         "error_rate_unanimous": round(float(err[unanimous].mean()), 4) if unanimous.any() else None,
                         "error_rate_split": round(float(err[~unanimous].mean()), 4) if (~unanimous).any() else None}
    return cell


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    args = ap.parse_args()
    out = Path(args.out_dir); out.mkdir(parents=True, exist_ok=True)

    liar, liar_rep = load_liar(args.data_dir)
    opspam, op_rep = load_opspam(args.data_dir)
    datasets = {"LIAR": liar, "OpSpam": opspam}
    print("LIAR cleaning:", liar_rep); print("OpSpam cleaning:", op_rep)

    results = {"seed": SEED, "cleaning": {"LIAR": liar_rep, "OpSpam": op_rep}, "cells": []}
    pred_frames = []
    for source, frames in datasets.items():
        models = make_models()
        for name, (model, prep) in models.items():
            model.fit(prep(frames["train"]["text"].tolist()), frames["train"]["y"].values)
            print(f"trained {source} / {name}")
        # combined error-detector stacker on SOURCE validation only
        val_probs = predict_probs(models, frames["valid"]["text"].tolist())
        val_scores0 = scores_from_probs(val_probs)
        val_err = (ensemble_pred(val_probs) != frames["valid"]["y"].values).astype(int)
        Xv = np.column_stack([val_scores0[k] for k in
                              ["disagreement_js", "vote_disagreement", "confidence_1msp", "entropy"]])
        scaler = StandardScaler().fit(Xv)
        stacker = LogisticRegression(max_iter=1000, class_weight="balanced").fit(
            scaler.transform(Xv), val_err)
        val_scores = scores_from_probs(val_probs, stacker, scaler)
        for target, tframes in datasets.items():
            test = tframes["test"]
            probs = predict_probs(models, test["text"].tolist())
            scores = scores_from_probs(probs, stacker, scaler)
            cell = evaluate_cell(source, target, test["y"].values, probs, scores, val_scores)
            # per-branch accuracy (weak-branch context)
            cell["branch_accuracy"] = {
                name: round(float(accuracy_score(test["y"].values, (probs[:, i] >= .5).astype(int))), 4)
                for i, name in enumerate(models)}
            results["cells"].append(cell)
            pf = pd.DataFrame({"source": source, "target": target, "y": test["y"].values,
                               "ens_prob": ensemble_prob(probs), "pred": ensemble_pred(probs)})
            for i, name in enumerate(models):
                pf[f"p_{name}"] = probs[:, i]
            for k, v in scores.items():
                pf[f"score_{k}"] = v
            pred_frames.append(pf)
            print(json.dumps(cell, indent=1))

    (out / "results.json").write_text(json.dumps(results, indent=2))
    pd.concat(pred_frames).to_csv(out / "predictions.csv", index=False)
    rows = []
    for c in results["cells"]:
        for sname, s in c["scores"].items():
            rows.append({"source": c["source"], "target": c["target"], "n": c["n"],
                         "accuracy": c["accuracy"], "macro_f1": c["macro_f1"], "ece": c["ece"],
                         "score": sname, **s})
    pd.DataFrame(rows).to_csv(out / "summary.csv", index=False)
    print("saved to", out)


if __name__ == "__main__":
    main()
