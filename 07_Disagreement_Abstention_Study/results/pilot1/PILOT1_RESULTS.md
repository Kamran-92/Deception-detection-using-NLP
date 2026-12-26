# Pilot 1 Results — Heterogeneous Disagreement vs Confidence

Date: 2026-12-26. Seed 42. Code: `code/src/pilot.py`. Raw outputs: `results.json`,
`summary.csv`, `predictions.csv`, `risk_coverage.png` in this folder.

## Professional pattern used (learned from prior work, not invented)

| Technique | Where professionals use it | How we applied it |
|---|---|---|
| Leakage cleaning | CAWE-X leakage control; repo EDA | Dedupe normalised text; removed LIAR split overlaps (5 valid, 4 test); text only, no metadata |
| Independent heterogeneous branches | Fusion papers fuse — we keep branches separate to measure disagreement | Word TF-IDF LR, char TF-IDF SVM, stylometric RF (no fusion) |
| Calibration | CAWE-X Platt/isotonic OOF; Raman et al. ECE audit | Sigmoid calibration (3-fold) for SVM + RF; ECE/Brier reported |
| Matched-coverage comparison | Selective-prediction literature; Knowing When to Ask (Dec 2026) | Risk at 80%/90% coverage for every score, same coverage |
| AURC + error-AUROC/AUPRC | Geifman & El-Yaniv; ICLR 2026 cross-model disagreement | Both reported per score per cell |
| Source-only thresholds | Threshold-transfer failure (Dec 2026) | 80%-coverage threshold from source validation only, applied unchanged to target |
| Paired bootstrap CIs | CAWE-X bootstrap; Raman multi-seed audit | 1,000 paired resamples for AUROC/AURC differences vs confidence |
| Weak-branch analysis | Salminen et al. branch-strength confound | Per-branch accuracy; unanimous vs split error rates |
| Combined stack | Incremental-value test (our gap) | Logistic error-detector on source validation: disagreement + confidence features |

## Data after cleaning

- LIAR: train 10,252 / valid 1,279 / test 1,279 (binary: pants-fire/false/barely-true = deceptive).
- OpSpam: train 1,117 / valid 239 / test 240 (4 duplicates removed; stratified by label × polarity).

## Classification (ensemble = mean probability)

| Train → Test | n | Accuracy | Macro-F1 | ECE | Branch accuracy (word / char / style) |
|---|---:|---:|---:|---:|---|
| LIAR → LIAR | 1,279 | 0.625 | 0.586 | 0.051 | 0.636 / 0.610 / 0.567 |
| LIAR → OpSpam | 240 | 0.529 | 0.481 | 0.038 | 0.504 / 0.488 / 0.500 |
| OpSpam → LIAR | 1,279 | 0.565 | 0.372 | 0.108 | 0.558 / 0.561 / 0.555 |
| OpSpam → OpSpam | 240 | 0.908 | 0.908 | 0.208 | 0.908 / 0.917 / 0.692 |

Cross-construct transfer is near chance (LIAR→OpSpam 52.9%), confirming the shift is real.
OpSpam in-domain ECE is high (0.208) despite calibration — the weak stylometric branch
(0.692) drags the mean probability; branch weighting/calibration needs work.

## Error detection: disagreement vs confidence (AUROC, higher = better)

| Cell | JS disagreement | Vote disagreement | Confidence (1−MSP) | Combined stack | Combined − confidence [95% CI] |
|---|---:|---:|---:|---:|---|
| LIAR → LIAR | 0.448 | 0.554 | 0.621 | 0.625 | +0.004 [−0.011, +0.019] |
| LIAR → OpSpam | 0.473 | 0.458 | 0.524 | 0.544 | +0.021 [−0.018, +0.055] |
| OpSpam → LIAR | 0.519 | 0.543 | 0.556 | 0.551 | −0.005 [−0.016, +0.006] |
| OpSpam → OpSpam | 0.355 | 0.694 | 0.835 | 0.840 | +0.005 [−0.019, +0.030] |

**Honest reading:**
1. **JS disagreement alone is worse than confidence in every cell** (AUROC < 0.5 in three).
   Reason: JS is low both when models agree confidently *and* when all are uncertain (~0.5),
   so it confounds agreement with uncertainty. This matches the Nov 2026 warning that
   disagreement alone can capture far fewer errors than entropy.
2. **Vote disagreement** is a better disagreement signal than JS, but still below confidence.
3. **Combined stack** gives small gains in 3 of 4 cells, but **every CI includes zero** —
   no significant incremental value yet at pilot scale. AURC differences tell the same story.
4. Unanimous predictions are safer than split ones in 3 of 4 cells
   (e.g. OpSpam in-domain error 3.8% unanimous vs 19.8% split;
   LIAR in-domain 31.4% vs 44.3%), except LIAR→OpSpam where transfer is near chance.

## Threshold transfer (target 80% coverage, threshold from source validation)

| Cell | JS achieved coverage | Confidence achieved | Combined achieved |
|---|---:|---:|---:|
| LIAR → LIAR | 0.827 | 0.798 | 0.798 |
| LIAR → OpSpam | 0.938 | 0.679 | 0.679 |
| OpSpam → LIAR | 0.631 | 0.816 | 0.868 |
| OpSpam → OpSpam | 0.838 | 0.754 | 0.754 |

Thresholds do **not** transfer across constructs (80% target → 63–94% achieved).
This is a real, reportable finding and matches the December 2026 threshold warning.

## What this pilot does and does not prove

- Does prove: pipeline works end-to-end professionally; cross-construct shift is severe;
  JS disagreement alone is a poor error signal; thresholds don't transfer.
- Does not prove: that heterogeneous disagreement has no value. No transformer branch yet,
  one seed, small OpSpam test (n=240), weak stylometric branch, no homogeneous control,
  no Fake-or-Real construct. Kill criteria are **not** triggered by a pilot — they apply
  to the full design.

## Next experiment (Experiment 2)

1. Add transformer branch (DistilBERT/RoBERTa) + homogeneous seed control.
2. Add Fake-or-Real News as third construct (3×3 matrix).
3. Replace/augment JS with structured disagreement (which branch is isolated — SPAR, Dec 2026)
   and vote/margin disagreement.
4. Multi-seed (≥3) + larger OpSpam evaluation (cross-validation) for tighter CIs.
5. Branch weighting / better calibration so the weak branch does not poison the ensemble mean.
