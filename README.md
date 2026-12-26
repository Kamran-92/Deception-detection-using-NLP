# Research Paper Deception Detection — START HERE

Space: **Research Paper Deception Detection** (slug `research-paper-deception-detection`) — papers loaded there as a literature library.

## Folder guide
| Folder | What is inside |
|---|---|
| `00_START_HERE/` | This guide |
| `01_Papers/Downloaded_PDFs/` | 34 downloaded paper PDFs |
| `01_Papers/Paywalled_and_Blocked/` | Index of 13 papers not downloaded, DOI links in manifest |
| `02_Datasets/` | 50 dataset folders (38 downloaded, 12 gated/skipped with access notes; ~1.3 GB) |
| `03_Literature_Review/` | Your Literature_Details.xls, literature-matrix.csv (47 papers), manifest.md, batch reports |
| `04_Research_Gap/` | Gap analysis, deep-research report, branch-disagreement novelty investigation |
| `05_EDA_and_Experiments/` | Starter EDA |
| `06_Exports_DOCX_Excel/` | Master DOCX + Excel workbook (easy access) |
| `07_Disagreement_Abstention_Study/` | Chosen study: heterogeneous disagreement, error detection & selective abstention under cross-construct shift — plan, paper outline, metrics code |

## Key findings (10 lines)
1. 47 papers identified; 34 PDFs downloaded, 5 paywalled, 8 open-access but host-blocked.
2. 38 datasets downloaded; Deceptive Opinion Spam is cleanest/balanced and measures deception by design.
3. ISOT is a leakage trap: 25.7% duplicate fake texts, subject field near-perfectly separates classes.
4. Top literature limitations: dataset quality/bias 17/45, cross-domain generalisation 13/45.
5. Hybrid BERT+Random Forest architecture is already done — not novelty.
6. Calibration/abstention partially done (CAWE-X, H-FuseNet, Raman 2026) — earlier claim narrowed.
7. Novelty conclusion B: narrow defensible gap remains.
8. Gap: branch-disagreement selective abstention vs confidence, leakage-cleaned cross-construct shift.
9. Title: Knowing When It Doesn't Know: Branch-Disagreement Selective Abstention and Conformal Coverage for Hybrid Deception Detection Under Leakage-Cleaned Cross-Construct Shift.
10. Kill criteria pre-registered: combined <= confidence-only, or homogeneous matches heterogeneous, claim is dead.

## Next steps
Chosen topic (2026-12-26): Evaluating Heterogeneous Model Disagreement for Error Detection and Selective Abstention in Deception Classification Under Cross-Construct Shift — see `07_Disagreement_Abstention_Study/`. Run baseline + calibration experiment (Opinion Spam/LIAR/Fake-or-Real), homogeneous-ensemble control, matched-coverage risk-coverage, multi-seed CIs. Re-search novelty before submission.
