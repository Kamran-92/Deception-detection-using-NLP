# Research Plan

**Title:** Evaluating Heterogeneous Model Disagreement for Error Detection and Selective Abstention in Deception Classification Under Cross-Construct Shift

Prepared: 2026-12-26, from Rohit's literature file (47 papers, 2021–2026; dataset EDA sheet).

---

## 1. Problem

Deception classifiers are usually evaluated only on accuracy/F1 on the same dataset they were trained on. In real use, the *construct* changes: a model trained on political fact-checks (LIAR) may be applied to fake news articles or deceptive reviews. Accuracy drops, but the model still gives a confident answer. A wrong confident answer is more harmful than "I don't know."

This study does **not** propose another classifier. It evaluates whether **disagreement among heterogeneous models** is a reliable signal that a prediction is wrong, and whether abstaining on high-disagreement cases improves safety under cross-construct shift.

## 2. Key definitions

- **Construct:** what "deception" means in a dataset — e.g. political claim truthfulness, news article veracity, deceptive opinion/review. Different label definitions, text lengths, and author intent.
- **Cross-construct shift:** train on construct A, test on construct B (A ≠ B), with no target labels used for training or threshold selection.
- **Heterogeneous models:** models that see the text differently (word counts vs. deep context vs. writing style), so their errors are less correlated than same-architecture seeds.
- **Error detection:** ranking examples by probability that the ensemble prediction is wrong.
- **Selective abstention:** answer only when the error score is below a threshold; otherwise abstain / route to human review. Coverage = fraction answered. Selective risk = error rate among answered.

## 3. Research questions

- **RQ1.** Does heterogeneous model disagreement detect prediction errors better than standard confidence (max probability, entropy, margin)?
- **RQ2.** Is the advantage of disagreement larger under cross-construct shift than in-domain?
- **RQ3.** Does heterogeneous disagreement beat homogeneous disagreement (same architecture, different seeds)?
- **RQ4.** If the abstention threshold is chosen on the source construct only, how much risk/coverage is lost on the target construct (threshold transfer)?

## 4. Hypotheses

- **H1:** Disagreement scores achieve higher error-detection AUROC and lower AURC than max-probability confidence, especially cross-construct.
- **H2:** The disagreement-vs-confidence gap is larger cross-construct than in-domain.
- **H3:** Heterogeneous disagreement outperforms homogeneous (seed-only) disagreement at equal ensemble size.
- **H4:** Source-chosen thresholds do not transfer exactly: achieved target coverage/risk will differ from the source target, quantifying the need for target-side monitoring. (A negative result here is still a publishable finding.)

## 5. Datasets — three constructs

| Construct | Dataset | Size | Text | Label mapping to binary |
|---|---|---:|---|---|
| A. Political claim truthfulness | LIAR (Wang, 2017) | 12,836 statements, 6 labels | Short claim (~18 tokens) | pants-fire / false / barely-true → deceptive (1); half-true / mostly-true / true → truthful (0) |
| B. News article veracity | ISOT Fake News | 44,898 articles (21,417 real, 23,481 fake) | Long article | fake → 1, real → 0 |
| C. Deceptive opinion | Deceptive Opinion Spam (Ott et al.) | 1,600 hotel reviews (800/800) | Review paragraph | deceptive → 1, truthful → 0 |

Notes and safeguards:

- LIAR is 12,836 PolitiFact statements with six truthfulness labels (pants-fire … true). Sensitivity analysis: repeat LIAR with the ambiguous middle removed (drop barely-true and half-true) to check the mapping is not driving results.
- ISOT real articles come from Reuters and fake from flagged unreliable sites, so source/style leakage can inflate in-domain scores. Report this openly; use title + first ~256 tokens for the main run and title-only as a sensitivity run. This leakage is itself part of why cross-construct testing matters.
- OpSpam deceptive reviews were crowdsourced (Mechanical Turk) and truthful ones crawled (TripAdvisor); same caveat, stated in limitations.
- Use **text only** everywhere. No LIAR speaker/party/history metadata — metadata does not exist in the other constructs and would break comparability.
- Class balance differs by construct; report macro-F1 and balanced accuracy alongside accuracy, and never tune thresholds on target labels.

## 6. Models — heterogeneous set

| # | View | Model | Why it is different |
|---|---|---|---|
| M1 | Lexical | TF-IDF (word 1–2 grams + char 3–5 grams) + Logistic Regression | Word counts, linear |
| M2 | Lexical-margin | TF-IDF + Linear SVM, probabilities via calibration on validation | Margin-based, different errors than LR |
| M3 | Contextual | RoBERTa-base (or DeBERTa-v3-base; DistilBERT if compute is limited) fine-tuned | Deep semantics |
| M4 | Stylometric | Hand-crafted style features (length, pronouns, negation, certainty/hedging words, punctuation, readability, sentiment lexicon) + Random Forest / XGBoost | Writing style, no topic words |

Optional extension (only if time/compute allow): a small open LLM zero-shot as M5. Not in the core design — cost and reproducibility.

**Homogeneous control:** 3 fine-tuned RoBERTa models with different seeds (and/or 3 TF-IDF LR with different feature subsets). Same ensemble size logic, so RQ3 is a fair comparison.

Ensemble prediction = mean predicted probability of deceptive; predicted label = argmax. Also report majority vote as a check.

## 7. Disagreement and confidence scores

For each example, with model probabilities p₁…pₖ for class "deceptive":

Disagreement (higher = more likely wrong):
- **Vote disagreement:** 1 − (largest vote share)
- **Probability variance / std:** Var(pᵢ)
- **Mean pairwise Jensen–Shannon divergence** between model distributions
- **Pairwise label disagreement rate**

Confidence baselines (converted so higher = more likely wrong):
- **1 − MSP:** 1 − max(mean p, 1 − mean p)
- **Entropy** of the mean distribution
- **1 − margin:** 1 − |mean p − 0.5| × 2 … (equivalently margin = |2·mean p − 1|)

Combined score: logistic regression error-detector trained **only on source validation** using [disagreement, MSP, entropy] as features. This tests whether disagreement adds information beyond confidence. No target labels ever touch it.

## 8. Experiment matrix

Train on each construct, test on all three → 3 in-domain + 6 cross-construct directions:

```
Train \ Test   LIAR(A)   ISOT(B)   OpSpam(C)
LIAR(A)        in        A→B       A→C
ISOT(B)        B→A       in        B→C
OpSpam(C)      C→A       C→B       in
```

- Fixed splits: LIAR official train/val/test; ISOT stratified 80/10/10; OpSpam stratified 80/10/10 (or 5-fold for training the small models, with a held-out test fold). Seeds fixed and reported.
- Thresholds and calibration use **source validation only**.
- Every cell reports: accuracy, macro-F1, error-detection AUROC/AUPRC per score, AURC, selective risk at 50/70/80/90/95% coverage, coverage at target risk, ECE and Brier score.

## 9. Metrics (exact)

- **Classification:** accuracy, balanced accuracy, macro-F1.
- **Error detection:** AUROC and AUPRC where positive = ensemble prediction is wrong, score = disagreement/confidence.
- **Selective prediction:** risk–coverage curve; **AURC** (area under risk–coverage, lower is better); selective risk at fixed coverages; coverage achieved when threshold targets source risk levels.
- **Calibration:** ECE (10 bins), Brier score — reported because confidence baselines depend on calibration.
- **Statistics:** bootstrap 95% CIs (1,000 resamples, paired across scores on the same examples); paired bootstrap or DeLong test for AUROC differences. Report effect sizes, not only p-values.

## 10. Ablations

1. Heterogeneous (M1–M4) vs homogeneous (3× RoBERTa seeds) disagreement.
2. Each model pair's disagreement (which views disagree most usefully?).
3. Disagreement alone vs confidence alone vs combined error-detector.
4. LIAR label mapping: full binary vs middle-removed.
5. ISOT input: title+body-truncated vs title-only (leakage sensitivity).
6. Ensemble size: 2 vs 3 vs 4 heterogeneous models.

## 11. Threats to validity (write these before reviewers ask)

- Constructs are not the same task; binary harmonisation is an assumption, tested by ablation 4.
- Source/style leakage in ISOT and OpSpam inflates in-domain performance; cross-construct cells are the main evidence.
- Text length differs hugely (LIAR ~18 tokens vs ISOT articles); length is a confound — report length-stratified error detection.
- Threshold transfer failure (RQ4) is expected; oracle target thresholds are shown only as a diagnostic upper bound, never as the method.
- English only; no claim about other languages or multimodal deception.

## 12. Timeline (8 weeks, adjustable)

| Week | Work | Output |
|---|---|---|
| 1 | Download + clean 3 datasets, label mapping, splits, EDA | Clean CSVs, EDA table |
| 2 | Fast pilot: M1, M2, M4 on LIAR→LIAR and LIAR→OpSpam | First disagreement-vs-error numbers |
| 3 | Fine-tune M3 (RoBERTa) per construct; homogeneous seeds | Model probabilities saved for all cells |
| 4 | Full 3×3 matrix, all scores, AURC / risk–coverage | Main results tables + curves |
| 5 | Ablations + bootstrap CIs + length analysis | Ablation tables |
| 6 | Error analysis: read 50 high-disagreement examples per direction | Qualitative section |
| 7 | Write paper draft | Full draft |
| 8 | Revise, reproducibility check, references, submission format | Final paper |

## 13. Reproducibility rules

- Save every model's predicted probabilities per example (CSV) — all disagreement analysis runs from those files, so results can be rechecked without retraining.
- Fixed seeds, library versions in `requirements.txt`, config per run.
- No target labels in training, calibration, or threshold selection. Ever. This is the core honesty rule of the paper.

## 14. Sources checked for this plan

- LIAR: Wang (2017), 12,836 PolitiFact statements, six labels — ACL Anthology P17-2067.
- OpSpam: Ott et al., 1,600 reviews (800 deceptive / 800 truthful), via UniDecor survey (arXiv:2306.02827).
- ISOT: 44,898 articles (21,417 real from Reuters, 23,481 fake from flagged sites).
- Selective classification / risk–coverage / AURC framing: Geifman & El-Yaniv (2017) and standard selective-prediction literature.
- Gap counts (47 papers; 0 abstention/disagreement/calibration) computed directly from Rohit's sheet on 2026-12-26.
