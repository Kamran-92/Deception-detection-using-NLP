# Experiment 3 Results — RoBERTa Branch Added (Google Colab)

Date: 2026-12-26. Seed 42 only. Model: roberta-base fine-tuned (3 epochs, early stop
on source validation), ensemble with word TF-IDF LR + stylometric RF.
Outputs: `results.json`, `summary.csv` (downloaded from Colab).

## Accuracy (ensemble / transformer alone)
| Train → Test | Ensemble | RoBERTa alone | Exp2 hetero (for comparison) |
|---|---:|---:|---:|
| LIAR → LIAR | 0.654 | 0.644 | 0.625 |
| LIAR → OpSpam | 0.533 | 0.513 | 0.533 |
| LIAR → FakeOrReal | 0.654 | 0.687 | 0.539 |
| OpSpam → LIAR | 0.568 | 0.547 | 0.564 |
| OpSpam → OpSpam | 0.938 | 0.904 | 0.908 |
| OpSpam → FakeOrReal | 0.471 | 0.420 | 0.499 |
| FakeOrReal → LIAR | 0.557 | 0.560 | 0.487 |
| FakeOrReal → OpSpam | 0.504 | 0.504 | 0.500 |
| FakeOrReal → FakeOrReal | 0.996 | 0.999 | 0.949 |

RoBERTa improves some transfer directions (LIAR→FakeOrReal, FakeOrReal→LIAR)
but others stay at chance. **Caution:** FakeOrReal in-domain 99.6–99.9% is
suspiciously high and likely reflects source/style artefacts in that corpus
(exact-duplicate removal only); treat that cell as a leakage/artefact warning,
not a triumph. Near-duplicate and source-stratified checks are needed.

## Error detection (AUROC): combined vs confidence
| Cell | Combined | Confidence | Vote | JS |
|---|---:|---:|---:|---:|
| LIAR → LIAR | 0.619 | 0.631 | 0.552 | 0.428 |
| LIAR → OpSpam | 0.520 | 0.521 | 0.507 | 0.483 |
| LIAR → FakeOrReal | 0.619 | 0.614 | 0.498 | 0.421 |
| OpSpam → LIAR | 0.537 | 0.533 | 0.539 | 0.528 |
| OpSpam → OpSpam | 0.796 | 0.739 | 0.619 | 0.363 |
| OpSpam → FakeOrReal | 0.457 | 0.353 | 0.457 | 0.618 |
| FakeOrReal → LIAR | 0.538 | 0.504 | 0.497 | 0.475 |
| FakeOrReal → OpSpam | 0.472 | 0.492 | 0.496 | 0.598 |
| FakeOrReal → FakeOrReal | 0.987 | 0.980 | 0.850 | 0.991 |

Combined beats confidence in 6 of 9 cells, consistent with Experiment 2.
Single seed, so no significance claim yet; multi-seed transformer runs and
bootstrap CIs are required before writing this up. JS alone remains unreliable
(0.36–0.99 across cells).

## Next
1. Seeds 1 and 7 for RoBERTa (same Colab notebook, `--seeds 1 7` or edit cell).
2. FakeOrReal artefact audit: near-duplicates, source/title leakage, length stratification.
3. Bootstrap CIs for combined-vs-confidence per cell (needs saved predictions —
   add prediction export to experiment3.py before multi-seed runs).
