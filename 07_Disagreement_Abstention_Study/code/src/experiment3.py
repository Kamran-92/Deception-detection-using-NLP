"""Experiment 3: add a fine-tuned transformer branch (GPU).

Heterogeneous ensemble v2: RoBERTa (fine-tuned) + word TF-IDF LR +
stylometric RF. Same protocol as Experiment 2: 3 constructs, 3x3 matrix,
structured disagreement + confidence combined stack (source validation only),
matched coverage, bootstrap CIs. Homogeneous control: 3 transformer seeds
is expensive; run --seeds 42 1 7 and the seed ensemble is reported separately.

Run on GPU (Colab/Kaggle/local):
  pip install torch transformers scikit-learn pandas
  python experiment3.py --data-dir data --out-dir results/experiment3 \
      --model roberta-base --seeds 42
Data files in --data-dir: liar_dataset.zip, op_spam_v1.4.zip, fake_or_real_news.csv
"""
import argparse, json, sys
from pathlib import Path
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from pilot import load_liar, load_opspam, style_features, boot_diff
from experiment2 import load_fakeorreal, structured_scores, fit_stack, add_stack, cell_metrics
from metrics import ensemble_pred


def finetune_probs(model_name, train, valid, targets, seed, epochs=3, max_len=256):
    """Fine-tune transformer on train, early-stop on valid macro-F1.
    Returns {name: prob array} for valid + each target test set."""
    import torch
    from torch.utils.data import Dataset, DataLoader
    from transformers import AutoTokenizer, AutoModelForSequenceClassification, get_linear_schedule_with_warmup
    from sklearn.metrics import f1_score

    torch.manual_seed(seed); np.random.seed(seed)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"device={device} model={model_name} seed={seed}", flush=True)
    tok = AutoTokenizer.from_pretrained(model_name)

    class DS(Dataset):
        def __init__(self, df):
            self.enc = tok(df["text"].astype(str).tolist(), truncation=True,
                           max_length=max_len, padding="max_length", return_tensors="pt")
            self.y = torch.tensor(df["y"].values, dtype=torch.long)
        def __len__(self): return len(self.y)
        def __getitem__(self, i):
            return {k: v[i] for k, v in self.enc.items()}, self.y[i]

    model = AutoModelForSequenceClassification.from_pretrained(
        model_name, num_labels=2).to(device)
    train_dl = DataLoader(DS(train), batch_size=8, shuffle=True)  # 8GB GPU safe
    opt = torch.optim.AdamW(model.parameters(), lr=2e-5, weight_decay=0.01)
    sched = get_linear_schedule_with_warmup(opt, int(0.1 * len(train_dl) * epochs),
                                            len(train_dl) * epochs)
    counts = np.bincount(train["y"].values, minlength=2).astype(float)
    weights = torch.tensor(counts.sum() / (2 * counts), dtype=torch.float).to(device)
    loss_fn = torch.nn.CrossEntropyLoss(weight=weights)
    scaler = torch.cuda.amp.GradScaler(enabled=(device == "cuda"))

    def predict(df):
        model.eval(); probs = []
        dl = DataLoader(DS(df), batch_size=32)
        with torch.no_grad():
            for batch, _ in dl:
                batch = {k: v.to(device) for k, v in batch.items()}
                logits = model(**batch).logits
                probs.append(torch.softmax(logits, dim=1)[:, 1].cpu().numpy())
        return np.concatenate(probs)

    best_f1, best_state = -1, None
    for epoch in range(epochs):
        model.train()
        for batch, y in train_dl:
            batch = {k: v.to(device) for k, v in batch.items()}; y = y.to(device)
            opt.zero_grad()
            with torch.cuda.amp.autocast(enabled=(device == "cuda")):
                loss = loss_fn(model(**batch).logits, y)
            scaler.scale(loss).backward(); scaler.step(opt); scaler.update(); sched.step()
        vp = predict(valid)
        f1 = f1_score(valid["y"].values, (vp >= 0.5).astype(int), average="macro")
        print(f"epoch {epoch+1} valid macro-F1 {f1:.4f}", flush=True)
        if f1 > best_f1:
            best_f1 = f1
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
    if best_state is not None:
        model.load_state_dict(best_state)
    out = {"valid": predict(valid)}
    for name, df in targets.items():
        out[name] = predict(df)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--model", default="roberta-base")
    ap.add_argument("--seeds", nargs="+", type=int, default=[42])
    ap.add_argument("--epochs", type=int, default=3)
    args = ap.parse_args()
    out = Path(args.out_dir); out.mkdir(parents=True, exist_ok=True)

    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.calibration import CalibratedClassifierCV
    from sklearn.preprocessing import StandardScaler

    liar, _ = load_liar(args.data_dir)
    opspam, _ = load_opspam(args.data_dir)
    fake, _ = load_fakeorreal(args.data_dir)
    datasets = {"LIAR": liar, "OpSpam": opspam, "FakeOrReal": fake}
    style = {d: {sp: style_features(fr[sp]["text"].tolist()) for sp in fr}
             for d, fr in datasets.items()}

    results = {"model": args.model, "seeds": args.seeds, "runs": []}
    pred_frames = []
    for source, frames in datasets.items():
        ytr = frames["train"]["y"].values
        word_vec = TfidfVectorizer(ngram_range=(1, 2), max_features=30000,
                                   sublinear_tf=True, min_df=2).fit(frames["train"]["text"])
        Xw = {d: {sp: word_vec.transform(fr[sp]["text"]) for sp in fr}
              for d, fr in datasets.items()}
        word_lr = LogisticRegression(max_iter=1000, class_weight="balanced").fit(
            Xw[source]["train"], ytr)
        style_scaler = StandardScaler().fit(style[source]["train"])
        for seed in args.seeds:
            style_rf = CalibratedClassifierCV(
                RandomForestClassifier(n_estimators=400, random_state=seed,
                                       class_weight="balanced", n_jobs=-1),
                method="sigmoid", cv=3).fit(
                style_scaler.transform(style[source]["train"]), ytr)
            targets = {d: fr["test"] for d, fr in datasets.items()}
            tprobs = finetune_probs(args.model, frames["train"], frames["valid"],
                                    targets, seed, epochs=args.epochs)

            def hetero(d, sp, tprob):
                return np.column_stack([
                    tprob,
                    word_lr.predict_proba(Xw[d][sp])[:, 1],
                    style_rf.predict_proba(style_scaler.transform(style[d][sp]))[:, 1]])

            val_probs = hetero(source, "valid", tprobs["valid"])
            stacker, scaler = fit_stack(val_probs, frames["valid"]["y"].values)
            for target, tfr in datasets.items():
                probs = hetero(target, "test", tprobs[target])
                scores = add_stack(structured_scores(probs), stacker, scaler)
                y = tfr["test"]["y"].values
                run = {"source": source, "target": target, "seed": seed,
                       "n": int(len(y)),
                       "transformer_only_accuracy": round(
                           float(((tprobs[target] >= 0.5).astype(int) == y).mean()), 4),
                       **cell_metrics(y, probs, scores)}
                run["bootstrap_auroc_combined_minus_confidence"] = boot_diff(
                    y, ensemble_pred(probs), scores["combined_stack"],
                    scores["confidence_1msp"])
                results["runs"].append(run)
                pf = pd.DataFrame({"source": source, "target": target, "seed": seed,
                                   "y": y, "pred": ensemble_pred(probs),
                                   "p_transformer": probs[:, 0], "p_word_lr": probs[:, 1],
                                   "p_style_rf": probs[:, 2]})
                for k, v in scores.items():
                    pf[f"score_{k}"] = v
                pred_frames.append(pf)
                print(source, "->", target, seed, "acc", run["accuracy"],
                      "transformer acc", run["transformer_only_accuracy"],
                      "combAUROC", run["scores"]["combined_stack"]["error_auroc"],
                      "confAUROC", run["scores"]["confidence_1msp"]["error_auroc"],
                      flush=True)
            (out / "results.json").write_text(json.dumps(results, indent=2))
    rows = []
    for r in results["runs"]:
        for sname, s in r["scores"].items():
            rows.append({"source": r["source"], "target": r["target"], "seed": r["seed"],
                         "n": r["n"], "accuracy": r["accuracy"],
                         "transformer_only_accuracy": r["transformer_only_accuracy"],
                         "score": sname, **s})
    pd.DataFrame(rows).to_csv(out / "summary.csv", index=False)
    pd.concat(pred_frames).to_csv(out / "predictions.csv", index=False)
    print("saved to", out)


if __name__ == "__main__":
    main()
