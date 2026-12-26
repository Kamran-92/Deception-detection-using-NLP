# Code

- `src/metrics.py` — disagreement scores (vote, variance, pairwise JS),
  confidence baselines (1-MSP, entropy), risk-coverage / AURC,
  selective risk, and source-only threshold transfer.
- Next: `src/data.py` (LIAR / ISOT / OpSpam loaders + label mapping),
  `src/train_fast.py` (TF-IDF LR, calibrated SVM, stylometric RF pilot).

Rule: thresholds and calibration are fit on source validation only.
