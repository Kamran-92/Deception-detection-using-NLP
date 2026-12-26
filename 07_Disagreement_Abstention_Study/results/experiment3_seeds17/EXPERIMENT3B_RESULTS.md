# Experiment 3b Results — RoBERTa Seeds 1 and 7 (Colab T4)

Date: 2026-12-26. Same protocol as Experiment 3 (seed 42), plus prediction
export and paired bootstrap CIs for combined-vs-confidence AUROC.
`results.json` retrieved from Downloads; `summary.csv` regenerated from it.
Note: `predictions.csv` did not land in Downloads (browser multiple-download
limit); bootstrap CIs are in `results.json`, so analysis is unaffected.

## Three-seed aggregate (42 + 1 + 7, mean)
| Train → Test | Accuracy | Combined AUROC | Confidence AUROC | Diff |
|---|---:|---:|---:|---:|
| LIAR → LIAR | 0.650 | 0.607 | 0.621 | −0.014 |
| LIAR → OpSpam | 0.544 | 0.500 | 0.522 | −0.022 |
| LIAR → FakeOrReal | 0.620 | 0.600 | 0.597 | +0.003 |
| OpSpam → LIAR | 0.548 | 0.549 | 0.548 | +0.001 |
| OpSpam → OpSpam | 0.933 | 0.826 | 0.788 | +0.037 |
| OpSpam → FakeOrReal | 0.415 | 0.433 | 0.379 | +0.054 |
| FakeOrReal → LIAR | 0.552 | 0.545 | 0.510 | +0.036 |
| FakeOrReal → OpSpam | 0.500 | 0.462 | 0.493 | −0.031 |
| FakeOrReal → FakeOrReal | 0.995 | 0.988 | 0.975 | +0.013 |

Combined beats confidence on mean in 6 of 9 cells (same count as seed 42 alone).
Per-run bootstrap (seeds 1/7): combined significantly better in 4 of 18 runs,
significantly worse in 3 of 18. Gains concentrate where confidence collapses
under shift (OpSpam→FakeOrReal, FakeOrReal→LIAR); losses where the transformer
is already well calibrated in-domain or transfer is at chance.

## Interpretation
- The incremental value of disagreement is **conditional, not universal**:
  it helps most under severe shift / confidence collapse, hurts or is neutral
  elsewhere. This is a defensible, nuanced finding — stronger than a blanket claim.
- Cross-construct accuracy remains near chance in most directions even with
  RoBERTa; LIAR→FakeOrReal (0.620) is the only clearly above-chance transfer.
- FakeOrReal in-domain ~0.995 across seeds confirms the artefact concern;
  audit (near-duplicates, source style) is required before using that cell.

## Next
1. FakeOrReal leakage/artefact audit.
2. Condition analysis: when does disagreement help? (confidence level, branch
   agreement pattern, text length) — the "conditional value" story.
3. Paper draft with Experiments 1–3 as the evidence chain.
