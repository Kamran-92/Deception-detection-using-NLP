# Experiment 2 Results — Structured Disagreement + Homogeneous Control + 3 Constructs

Date: 2026-12-26. Seeds 42/1/7 (splits fixed). Code: `code/src/experiment2.py`.
Outputs: `results.json`, `summary.csv` in this folder.

## What changed vs Pilot 1
- Third construct added: Fake-or-Real News (cleaned: train 4,238 / valid 908 / test 909;
  241 duplicates/empty removed) → full 3×3 matrix.
- Homogeneous control: 3 bagged word-TF-IDF LRs vs heterogeneous
  (word LR + char SVM + stylometric RF). Direct test of the kill criterion.
- Structured disagreement scores: focal isolation, SPAR-style isolation×peer-confidence,
  prob std, max pairwise difference, vote, JS — all in the combined stack.
- Multi-seed (3) means reported; paired bootstrap CIs on seed 42.

## Accuracy (mean over seeds, heterogeneous / homogeneous)
| Train → Test | Hetero | Homo |
|---|---:|---:|
| LIAR → LIAR | 0.625 | 0.621 |
| LIAR → OpSpam | 0.533 | 0.536 |
| LIAR → FakeOrReal | 0.539 | 0.574 |
| OpSpam → LIAR | 0.564 | 0.556 |
| OpSpam → OpSpam | 0.908 | 0.893 |
| OpSpam → FakeOrReal | 0.499 | 0.501 |
| FakeOrReal → LIAR | 0.487 | 0.447 |
| FakeOrReal → OpSpam | 0.500 | 0.506 |
| FakeOrReal → FakeOrReal | 0.949 | 0.928 |

Cross-construct accuracy stays near chance in every direction (0.45–0.57).
In-domain is strong for OpSpam/FakeOrReal, modest for LIAR.

## Error detection (AUROC, mean over seeds)
Combined stack vs confidence (heterogeneous):
- Better in 7 of 9 cells; bootstrap-significant in FakeOrReal→FakeOrReal
  (+0.022 [0.009, 0.034]), OpSpam→FakeOrReal (+0.030 [0.003, 0.057]),
  FakeOrReal→OpSpam (+0.007 [0.001, 0.014]).
- Worse in OpSpam→LIAR (−0.016) and OpSpam→OpSpam (−0.002), CIs include zero.

Heterogeneous combined vs homogeneous combined (kill-criterion test):
- Hetero better in 6 of 9 cells; significant in LIAR→LIAR (+0.032 [0.003, 0.059])
  and FakeOrReal→FakeOrReal (+0.076 [0.040, 0.113]).
- Homo significantly better in OpSpam→FakeOrReal (−0.106 [−0.145, −0.069]) —
  where hetero accuracy is chance and the weak branches add noise.
- **Kill criterion not triggered overall, but heterogeneity is not uniformly better.**

Structured (SPAR-style) score alone: usually far below confidence
(e.g. FakeOrReal in-domain AUROC 0.30 vs 0.89). Isolation alone signals that one
branch differs — often because that branch is *right* or simply weak — not that the
ensemble is wrong. Its value, if any, is inside the combined stack, not standalone.
Vote disagreement remains the best single disagreement score.

## Honest conclusions
1. Disagreement alone (any variant) does not beat confidence. Confirmed across 9 cells.
2. Combined disagreement+confidence gives small, sometimes significant gains,
   including on two cross-construct cells. This is the first positive signal.
3. Heterogeneous branches help error detection in-domain and in some transfer cells,
   hurt in one chance-level cell. Branch quality matters more than branch count.
4. Still no transformer branch; stylometric branch is weak. Next: DistilBERT/RoBERTa
   branch (needs GPU or frozen-embedding CPU run), branch weighting, and
   length/confound stratification before any claim is written up.
