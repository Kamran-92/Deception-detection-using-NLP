# Research Gap Analysis — Deception Detection NLP
Date: 24 Dec 2026. Sources: 47-paper literature sheet (mined in full: gap-sheet-mining.md), 34 downloaded PDFs spot-checked (gap-pdf-spotcheck.md), starter EDA, and 2024–2026 web verification beyond the sheet (gap-web-verification.md, URLs there).

## 1. What the 47 papers themselves say is broken
45/47 state a limitation; 39 state future work. Cluster counts (papers can be in multiple):
| Limitation cluster | n/45 |
|---|---:|
| Dataset scale/quality/bias/inconsistency | 17 (38%) |
| Cross-domain generalisation failure | 13 (29%) |
| Computational/resource cost | 11 |
| Evaluation methodology (single-dataset, accuracy-only, static, LLM-judge bias) | 10 |
| Performance ceiling / low accuracy (mostly LIAR) | 9 |
| Explainability / localisation / semantic understanding | 9 |
| Short text / limited context | 7 |
| Narrow scope (political-only, English-only, human-only) | 7 |
| LLM-specific (cost, opacity, prompt sensitivity, hallucination) | 7 |
| Adversarial / AI-generated deception | 6 |
| Incomplete theory of deception | 5 |
| Multimodal absence | 5 |
| Class imbalance | 4 |
| No external evidence/retrieval | 4 stated, ≥9 proposed as future work |

**Biggest blind spot:** leakage/artefact learning is named by only ONE paper (Hao Yu 2023, re closed-LLM contamination), despite the sheet's own ~99% in-domain vs ~50% out-of-sample results (Iceland 2023) and our EDA (ISOT subject field separates classes; 25.7% duplicate fake texts; LIAR split overlaps). PDF check confirms: "calibrat*" in only 2/34 PDFs, no ECE/Brier anywhere; split/feature leakage discussed by nobody.

**Solved since 2021–2023:** transformers, ensembles/hybrids (neither closed transfer), retrieval hybrids (Aspromonte 2025), explanation generation (Yoshida, still below expert), psycholinguistic features (Salminen 2025), new benchmarks (Dinges/Kretschmar 2026).
**Still open in 2025–2026 papers (13):** dataset quality/bias (5) + generalisation/controlled-to-real transfer (5) joint #1; evaluation validity (4); narrow scope (4); AI-generated/adversarial untested (4, fastest-growing); cost (3); explainability faithfulness (2); incomplete deception theory (2).

## 2. Honest verdict on hybrid BERT + Random Forest
**As an architecture, it is already done — do not claim it as novelty.** Web verification: X-FRAME 2025 (XLM-R + psycholinguistic/source features, 286k pooled items), Springer SNAM 2025 (BERT + LFTK linguistic features + XGBoost), IJETAE 2026 (RoBERTa + 32 LIWC-style features). Within user's 34 PDFs, Salminen 2025 runs LIWC→LR, TF-IDF→XGBoost, transformers *separately* and explicitly names psycholinguistic+transformer hybrid integration as future work (p.14); DRES 2025 selects among transformer representations × RF/XGBoost but no psycholinguistic inputs, within-dataset CV only. So the hybrid is a sound *testbed*, not the contribution.

## 3. Candidate gaps scored (1–5)
| Gap | Novelty | Feasibility (downloaded data, modest compute) | Measurability | Viva defensibility | Hybrid fit | Verdict |
|---|---:|---:|---:|---:|---:|---|
| Calibration/uncertainty/abstention under domain shift | 5 | 5 | 5 | 5 | 5 | **Recommended core** |
| Leakage-aware cross-corpus evaluation protocol | 3 (ISOT diagnosis crowded 2026; protocol open) | 5 | 5 | 5 | 4 | Recommended wrapper |
| Explanation faithfulness under shortcuts | 4 | 4 | 4 | 4 | 5 | Strong secondary |
| Cross-domain generalisation (generic) | 2 (COLING/WWW 2025 crowded) | 4 | 5 | 3 | 5 | Only narrow angle |
| Roman Urdu/Hindi code-mixed | 3 (plain Urdu crowded: Sci Rep 2025/2026 ~98%) | 2 (no downloaded Roman-Urdu corpus) | 4 | 4 | 3 | Optional extension |
| LLM-generated deception detection | 2 (very crowded) | 3 | 4 | 3 | 2 | Test condition only |
| Hybrid architecture alone | 1 | 5 | 5 | 1 | 5 | Not a gap |

Evidence calibration is open: strongest 2026 hit is a framework paper (Zaghouani, InDor@LREC 2026) proposing conformal abstention/calibration/human-uplift *without empirical validation*; CAWE-X 2026 (weak venue) applies calibrated abstention to LIAR/FakeNewsNet. Rigorous risk–coverage under cross-domain, leakage-cleaned shift is largely undone. In user's corpus: Orlovskiy 2024 abstention+questions and Kretschmar 2026 FPR thresholds are nearest neighbours; nobody reports ECE/Brier/risk-coverage.

## 4. RECOMMENDED GAP — precise problem
**"Deception detectors are evaluated as if their scores were trustworthy, but nobody knows whether their confidence means anything once the domain shifts and leakage is removed. Can a hybrid transformer + psycholinguistic-feature model know when it doesn't know — i.e., stay calibrated and abstain selectively under cross-domain transfer, where single models silently fail?"**

Working title: *Calibrated Hybrid Deception Detection Under Domain Shift: Leakage-Aware Evaluation of Transformer–Psycholinguistic Fusion with Selective Abstention.*

Research questions:
- RQ1: How badly do BERT-only, RF-features-only, and hybrid models miscalibrate (ECE, Brier) when moved across domains (Deceptive Opinion Spam ↔ LIAR ↔ FakeNewsNet) under leakage-cleaned splits, vs within-domain?
- RQ2: Does psycholinguistic-feature fusion improve cross-domain calibration and risk–coverage (accuracy on non-abstained) beyond accuracy alone — i.e., do behavioural cues transfer more honestly than tokens (cf. Hoy & Koulouri 2025 stylistic-transfer finding)?
- RQ3: Can conformal/temperature-scaled abstention recover a trustworthy operating point (e.g. ≥90% precision at stated coverage) cross-domain, and what coverage must be sacrificed?
- RQ4 (secondary): Do SHAP/feature-importance explanations expose shortcut reliance (e.g. ISOT artefacts) or rationalise it — faithfulness check via artefact-ablation?

Hypotheses:
- H1: Within-domain accuracy overstates cross-domain trustworthiness; ECE at least doubles under shift for transformer-only.
- H2: Hybrid fusion has smaller calibration degradation than either branch alone, even where accuracy gains are modest.
- H3: Selective abstention at 70–80% coverage restores precision close to within-domain levels cross-domain.

Why hybrid fits: fusion gives two independent signal types whose *disagreement* is itself an uncertainty signal — a mechanism single models lack. RF branch is interpretable (feature importance for RQ4) and cheap.

Experiment sketch:
1. Leakage protocol first: dedupe before splitting, drop ISOT subject/datelines, LIAR speaker-disjoint + overlap removal, report artefact-only baseline.
2. Models: TF-IDF+LR, RF/XGBoost on psycholinguistic features, DistilBERT/RoBERTa, hybrid late-fusion stacking (+ disagreement feature).
3. Matrix: within-domain CV + leave-one-dataset-out across Opinion Spam / LIAR (binary + 6-way) / FakeNewsNet; ISOT only as leakage sanity check.
4. Metrics: accuracy, macro-F1, AUC, ECE, Brier, risk–coverage curves, precision@coverage; calibration methods: temperature scaling, isotonic, conformal prediction.
5. Ablations: remove psycholinguistic branch; remove artefact features; explanation faithfulness via deletion/ablation tests.
Compute: DistilBERT fine-tunes + RF — feasible on modest GPU/Colab. All datasets already downloaded.

Risks: (a) calibration-under-shift is niche — frame contribution as trustworthy deployment, cite Zaghouani framework as motivation; (b) cross-domain label mismatch (deception vs veracity vs fake news) — state construct difference explicitly, it is part of the study; (c) 2026 preprints may close parts — re-check before submission; (d) Hansrajh/Madani PDFs not yet fetched — read before claiming "none in corpus" beyond the 34.

## 5. Bottom line for viva
Don't sell "hybrid BERT+RF = better accuracy" (done, and 99% ISOT numbers are leakage). Sell: "everyone reports accuracy; nobody checks whether the model's confidence can be trusted on a new domain after leakage removal — I built the hybrid specifically so its two branches can disagree, and measured calibration + abstention cross-domain." That gap is documented in your own 47 papers (evaluation validity + generalisation = top still-open clusters), verified open in 2024–2026 literature, and feasible with data already on disk.
