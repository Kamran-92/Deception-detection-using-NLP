"""Experiment 2: structured disagreement + homogeneous control + 3 constructs.

Upgrades over Pilot 1 (from Dec 2026 literature):
  - Structured disagreement (SPAR-inspired): focal isolation vs peer ambiguity,
    prob std, max pairwise difference -- not only scalar JS.
  - Homogeneous control: 3 bagged word-TF-IDF LRs (same type) vs heterogeneous
    word-LR + char-SVM + stylometric-RF. Tests the pre-registered kill criterion.
  - Third construct: Fake-or-Real News -> full 3x3 train/test matrix.
  - Multi-seed: seeds 42/1/7 (model randomness; splits fixed for comparability).
No transformer branch yet (CPU pilot); no target labels for training/stacking.
"""
import argparse, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import LinearSVC

sys.path.insert(0, str(Path(__file__).parent))
from pilot import load_liar, load_opspam, style_features, norm, ece, boot_diff
from metrics import (vote_disagreement, pairwise_js, one_minus_msp, entropy_score,
                     ensemble_prob, ensemble_pred, aurc, selective_risk_at_coverage)

SEEDS = [42, 1, 7]


def load_fakeorreal(data_dir):
    df = pd.read_csv(Path(data_dir) / "fake_or_real_news.csv")
    df["y"] = (df["label"] == "FAKE").astype(int)
    df = df.dropna(subset=["text"])
    df = df[df["text"].astype(str).str.strip().str.len() > 20]
    df["key"] = df["text"].map(norm)
    before = len(df)
    df = df.drop_duplicates("key").reset_index(drop=True)
    train, rest = train_test_split(df, test_size=0.30, random_state=42, stratify=df["y"])
    valid, test = train_test_split(rest, test_size=0.50, random_state=42, stratify=rest["y"])
    frames = {k: v[["text", "y"]].reset_index(drop=True)
              for k, v in [("train", train), ("valid", valid), ("test", test)]}
    report = {k: {"after": int(len(v)), "pos_rate": round(float(v.y.mean()), 3)}
              for k, v in frames.items()}
    report["duplicates_or_empty_removed"] = int(before - len(df))
    return frames, report


def structured_scores(probs):
    """SPAR-inspired decomposition for 3 branches."""
    n, m = probs.shape
    isolation = np.zeros(n); peer_conf = np.zeros(n)
    for i in range(m):
        peers = np.delete(probs, i, axis=1)
        iso_i = np.abs(probs[:, i] - peers.mean(1))
        conf_i = np.abs(peers.mean(1) - 0.5) * 2
        upd = iso_i > isolation
        isolation = np.where(upd, iso_i, isolation)
        peer_conf = np.where(upd, conf_i, peer_conf)
    pair = np.abs(probs[:, :, None] - probs[:, None, :])
    return {"disagreement_js": pairwise_js(probs),
            "vote_disagreement": vote_disagreement(probs),
            "prob_std": probs.std(1),
            "max_pair_diff": pair.max(axis=(1, 2)),
            "focal_isolation": isolation,
            "structured_spar": isolation * peer_conf,
            "confidence_1msp": one_minus_msp(probs),
            "entropy": entropy_score(probs)}


FEATS = ["disagreement_js", "vote_disagreement", "prob_std", "max_pair_diff",
         "focal_isolation", "structured_spar", "confidence_1msp", "entropy"]


def add_stack(scores, stacker, scaler):
    X = np.column_stack([scores[k] for k in FEATS])
    out = dict(scores)
    out["combined_stack"] = stacker.predict_proba(scaler.transform(X))[:, 1]
    return out


def fit_stack(val_probs, val_y):
    s = structured_scores(val_probs)
    X = np.column_stack([s[k] for k in FEATS])
    scaler = StandardScaler().fit(X)
    err = (ensemble_pred(val_probs) != val_y).astype(int)
    stacker = LogisticRegression(max_iter=1000, class_weight="balanced").fit(
        scaler.transform(X), err)
    return stacker, scaler


def cell_metrics(y, probs, scores):
    pred = ensemble_pred(probs); err = (pred != y).astype(int)
    out = {"accuracy": round(float(accuracy_score(y, pred)), 4),
           "macro_f1": round(float(f1_score(y, pred, average="macro")), 4),
           "ece": round(ece(y, ensemble_prob(probs)), 4), "scores": {}}
    for name, s in scores.items():
        out["scores"][name] = {
            "error_auroc": round(float(roc_auc_score(err, s)), 4),
            "aurc": round(float(aurc(y, pred, s)), 4),
            "risk_at_80cov": round(float(selective_risk_at_coverage(y, pred, s, 0.80)), 4)}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    args = ap.parse_args()
    out = Path(args.out_dir); out.mkdir(parents=True, exist_ok=True)

    liar, liar_rep = load_liar(args.data_dir)
    opspam, op_rep = load_opspam(args.data_dir)
    fake, fake_rep = load_fakeorreal(args.data_dir)
    datasets = {"LIAR": liar, "OpSpam": opspam, "FakeOrReal": fake}
    print("cleaning:", liar_rep, op_rep, fake_rep, flush=True)

    # Precompute features per dataset/split (vectorizers fit per SOURCE below for
    # word/char; style features are source-independent)
    style = {d: {sp: style_features(fr[sp]["text"].tolist()) for sp in fr}
             for d, fr in datasets.items()}

    results = {"seeds": SEEDS, "cleaning": {"LIAR": liar_rep, "OpSpam": op_rep,
                                            "FakeOrReal": fake_rep}, "runs": []}
    boot42 = {}
    for source, frames in datasets.items():
        ytr = frames["train"]["y"].values
        word_vec = TfidfVectorizer(ngram_range=(1, 2), max_features=30000,
                                   sublinear_tf=True, min_df=2)
        char_vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5),
                                   max_features=30000, sublinear_tf=True, min_df=2)
        word_vec.fit(frames["train"]["text"])
        char_vec.fit(frames["train"]["text"])
        Xw = {d: {sp: word_vec.transform(fr[sp]["text"]) for sp in fr}
              for d, fr in datasets.items()}
        Xc = {d: {sp: char_vec.transform(fr[sp]["text"]) for sp in fr}
              for d, fr in datasets.items()}
        for seed in SEEDS:
            rng = np.random.default_rng(seed)
            # --- heterogeneous branches ---
            word_lr = LogisticRegression(max_iter=1000, class_weight="balanced").fit(
                Xw[source]["train"], ytr)
            char_svm = CalibratedClassifierCV(
                LinearSVC(class_weight="balanced", max_iter=3000),
                method="sigmoid", cv=3).fit(Xc[source]["train"], ytr)
            style_scaler = StandardScaler().fit(style[source]["train"])
            style_rf = CalibratedClassifierCV(
                RandomForestClassifier(n_estimators=400, random_state=seed,
                                       class_weight="balanced", n_jobs=-1),
                method="sigmoid", cv=3).fit(
                style_scaler.transform(style[source]["train"]), ytr)
            # --- homogeneous control: 3 bagged word LRs ---
            homo = []
            for b in range(3):
                idx = rng.integers(0, len(ytr), len(ytr))
                homo.append(LogisticRegression(max_iter=1000, class_weight="balanced").fit(
                    Xw[source]["train"][idx], ytr[idx]))

            def hetero_probs(d, sp):
                return np.column_stack([
                    word_lr.predict_proba(Xw[d][sp])[:, 1],
                    char_svm.predict_proba(Xc[d][sp])[:, 1],
                    style_rf.predict_proba(style_scaler.transform(style[d][sp]))[:, 1]])

            def homo_probs(d, sp):
                return np.column_stack([m.predict_proba(Xw[d][sp])[:, 1] for m in homo])

            for kind, prob_fn in [("heterogeneous", hetero_probs),
                                  ("homogeneous", homo_probs)]:
                val_probs = prob_fn(source, "valid")
                stacker, scaler = fit_stack(val_probs, frames["valid"]["y"].values)
                for target, tfr in datasets.items():
                    probs = prob_fn(target, "test")
                    scores = add_stack(structured_scores(probs), stacker, scaler)
                    y = tfr["test"]["y"].values
                    run = {"source": source, "target": target, "kind": kind,
                           "seed": seed, "n": int(len(y)), **cell_metrics(y, probs, scores)}
                    results["runs"].append(run)
                    print(source, "->", target, kind, seed,
                          "acc", run["accuracy"],
                          "combAUROC", run["scores"]["combined_stack"]["error_auroc"],
                          "confAUROC", run["scores"]["confidence_1msp"]["error_auroc"],
                          flush=True)
                    if seed == 42:
                        boot42[(source, target, kind)] = (y, ensemble_pred(probs), scores)
    # paired bootstrap seed42: hetero combined vs homo combined; combined vs confidence
    results["bootstrap_seed42"] = {}
    for source in datasets:
        for target in datasets:
            yh, ph, sh = boot42[(source, target, "heterogeneous")]
            _, _, so = boot42[(source, target, "homogeneous")]
            results["bootstrap_seed42"][f"{source}->{target}"] = {
                "auroc_hetero_combined_minus_homo_combined":
                    boot_diff(yh, ph, sh["combined_stack"], so["combined_stack"]),
                "auroc_hetero_combined_minus_confidence":
                    boot_diff(yh, ph, sh["combined_stack"], sh["confidence_1msp"]),
                "auroc_structured_minus_confidence":
                    boot_diff(yh, ph, sh["structured_spar"], sh["confidence_1msp"])}
    (out / "results.json").write_text(json.dumps(results, indent=2))
    rows = []
    for r in results["runs"]:
        for sname, s in r["scores"].items():
            rows.append({"source": r["source"], "target": r["target"], "kind": r["kind"],
                         "seed": r["seed"], "n": r["n"], "accuracy": r["accuracy"],
                         "macro_f1": r["macro_f1"], "ece": r["ece"], "score": sname, **s})
    pd.DataFrame(rows).to_csv(out / "summary.csv", index=False)
    print("saved to", out)


if __name__ == "__main__":
    main()
