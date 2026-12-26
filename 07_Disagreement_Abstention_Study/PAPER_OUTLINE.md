# Paper Outline

**Title:** Evaluating Heterogeneous Model Disagreement for Error Detection and Selective Abstention in Deception Classification Under Cross-Construct Shift

## Abstract (write last, 200–250 words)
Problem → gap (47 reviewed studies, none evaluate abstention) → method (4 heterogeneous models, 3 constructs, 3×3 matrix) → main result (fill after experiments) → implication (when to abstain / human review).

## 1. Introduction
- Deception classifiers deployed outside their training construct.
- Confident wrong answers vs abstention.
- Contribution list: (1) cross-construct evaluation protocol, (2) disagreement vs confidence error detection, (3) threshold-transfer analysis, (4) heterogeneous vs homogeneous comparison.

## 2. Related Work
- 2.1 Deception / fake-news classification (from your 47-paper sheet: LIAR-heavy, BERT/CNN/LSTM/GPT trend 2021–2026)
- 2.2 Cross-domain / cross-corpus deception (limited generalisation — UniDecor)
- 2.3 Selective classification and abstention (Geifman & El-Yaniv; risk–coverage)
- 2.4 Model disagreement / uncertainty for error detection
- End with gap table: prior work vs this study (abstention? disagreement? cross-construct? calibration?)

## 3. Method
- 3.1 Constructs and datasets (LIAR / ISOT / OpSpam, label harmonisation)
- 3.2 Heterogeneous models M1–M4 + homogeneous control
- 3.3 Disagreement and confidence scores (formulas)
- 3.4 Selective abstention and threshold selection (source validation only)
- 3.5 Evaluation protocol and metrics (AUROC/AUPRC, AURC, risk@coverage, ECE; bootstrap CIs)

## 4. Results
- 4.1 In-domain vs cross-construct classification performance (Table: 3×3 accuracy/macro-F1)
- 4.2 Error detection: disagreement vs confidence (Table: AUROC per cell; Figure: risk–coverage curves)
- 4.3 Selective abstention benefit (risk at 80/90% coverage, in vs cross)
- 4.4 Threshold transfer (target vs achieved coverage/risk)
- 4.5 Ablations (heterogeneous vs homogeneous, pairs, combined score, label mapping, title-only)

## 5. Error Analysis
- Examples where models disagree and are wrong / disagree and are right / agree and are wrong (the dangerous case).
- Length and construct-specific patterns.

## 6. Discussion
- When disagreement helps, when it does not, deployment guidance (human-review routing), cost of abstention.

## 7. Limitations
- Construct harmonisation, ISOT/OpSpam source leakage, English only, length confound.

## 8. Conclusion

## Tables & figures checklist
- [ ] T1 Dataset statistics
- [ ] T2 Literature gap comparison
- [ ] T3 3×3 classification results
- [ ] T4 Error-detection AUROC/AUPRC by score and direction
- [ ] T5 Selective risk at fixed coverages + AURC
- [ ] T6 Ablations
- [ ] F1 Method diagram (models → disagreement → answer/abstain)
- [ ] F2 Risk–coverage curves (in-domain vs cross-construct)
- [ ] F3 Threshold transfer (target vs achieved)
- [ ] F4 Disagreement distribution for correct vs wrong predictions
