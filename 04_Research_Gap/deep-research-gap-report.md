# Deep Research Report: A Genuine, Unexplored Research Gap in Cross-Domain Deception Detection Using NLP

**Date:** 24 December 2026 · **Prepared for:** undergraduate beginner researcher · **Companion file:** `literature-matrix.csv` (47 rows)
**Access honesty:** Of the 47 papers in your spreadsheet, 34 were read as full-text PDFs, 11 from spreadsheet + abstract, and 2 from spreadsheet only (paywalled/blocked). Every row of the matrix labels its access tier. No paper below is claimed as fully read unless it was. External papers were verified by search + opening the strongest hits; peer-reviewed vs preprint/low-selectivity venue is labelled throughout. Absence of a paper in these searches is evidence, not proof of absence.

---

## Part 1: Executive Summary

Your first idea — "hybrid BERT + Random Forest for better accuracy" — does not survive scrutiny. That architecture is already published repeatedly (2025–2026), and the eye-catching accuracies in this field (99% on ISOT) are largely dataset leakage: models recognising the publisher's style, not deception.

A previous quick analysis of your papers recommended "calibration and selective abstention under domain shift" as an open gap. **This deeper investigation tried to disprove that — and partly succeeded.** Calibration, uncertainty and abstention in misinformation detection have a real research line since Pelrine et al. (EMNLP 2023), and in 2026 two papers directly measured calibration collapse under cross-domain transfer (ECE rising from ~0.01 to as high as 0.49). So the broad claim "nobody checks whether confidence can be trusted" is **false** and must never be made to a supervisor.

What survives — narrowly, and only in this exact conjunction — is:

> **When a hybrid transformer + psycholinguistic-feature detector is moved across *constructs* (deceptive reviews ↔ political claim veracity ↔ fake-news articles) under a leakage-cleaned protocol, does the *disagreement between its two branches* provide a selective-abstention signal that keeps its remaining predictions trustworthy — and do conformal coverage guarantees survive that shift?**

No paper found combines all of: cross-construct transfer + psycholinguistic fusion + calibration + selective abstention measured *cross-domain* + leakage cleaning. Two 2026 papers each cover three of the four components (CAWE-X: calibration+abstention, no psycholinguistic/transformer fusion; H-FuseNet: fusion+calibration, no abstention). That makes this **Category 2 (partially investigated), borderline Category 3** — defensible only with the differentiators in Part 5 stated upfront, and framed as a *measurement* contribution, not a new architecture.

This is feasible for an undergraduate: all core datasets are already downloaded, DistilBERT + Random Forest runs on Colab, and the metrics (ECE, Brier, risk–coverage) are standard. A null result (fusion does *not* help calibration) is still publishable knowledge if the protocol is clean — recent evidence (stylometric transfer at chance level, AUC 0.492) makes that outcome genuinely possible.

---

## Part 2: Analysis of the 47 Uploaded Papers

Full extraction is in `literature-matrix.csv`. Summary of patterns:

### 2.1 What the 47 papers actually study (construct warning)
Despite the shared label "deception detection," the corpus mixes at least four different tasks, which must not be conflated:
- **Deception by design** (writer instructed to lie): Deceptive Opinion Spam, Real-life Trial, open-domain/cross-cultural essays — a minority.
- **Claim veracity** (is the statement true?): LIAR/LIAR-PLUS/LIAR-New (PolitiFact ratings; a false claim need not be intentionally deceptive).
- **Fake-news classification** (article from a fake vs real source): ISOT, FakeNewsNet, Kaggle, Fakeddit.
- **Deception *by* LLMs** (2026 papers: Abdulhai, Kretschmar, Yang Xu) — a different problem entirely.
Most "cross-domain" claims in the sheet silently cross these constructs without discussing label meaning. Your study should make the construct difference explicit — it becomes part of the research design, not a flaw.

### 2.2 Saturated directions (do not repeat)
- Single-dataset transformer/LSTM/CNN classification on LIAR or ISOT reporting accuracy only.
- Ensemble/hybrid architecture variants (blending, CNN-LSTM, capsule nets, fuzzy hybrids) tested within one dataset.
- "LLM zero-shot vs BERT on LIAR" comparisons (2023–2025, many).
- SHAP/LIME word-highlight demos without faithfulness testing.
- New Urdu/Hindi dataset + fine-tuned transformer + 95–98% in-distribution accuracy (external literature, Part 3).

### 2.3 Limitation clusters (45 papers state limitations)
| Cluster | n/45 |
|---|---:|
| Dataset scale/quality/bias/inconsistency | 17 (38%) |
| Cross-domain generalisation failure | 13 (29%) |
| Computational/resource cost | 11 |
| Evaluation methodology (single-dataset, accuracy-only, static) | 10 |
| Performance ceiling (mostly LIAR) | 9 |
| Explainability / localisation / semantic understanding | 9 |
| Short text / limited context | 7 |
| Narrow scope (political/English/human only) | 7 |
| LLM-specific (cost, opacity, prompt sensitivity) | 7 |
| Adversarial / AI-generated deception untested | 6 |
| Incomplete theory of deception | 5 |
| Multimodal absence | 5 |
| Class imbalance | 4 |
| No external evidence/retrieval | 4 stated, ≥9 as future work |

**Biggest blind spot:** leakage/artefact learning is named by only **one** of 47 papers, despite the sheet's own ~99% in-domain vs ~50% out-of-sample results (Iceland 2023) and our EDA of the downloaded files (ISOT: 25.7% duplicate fake texts, 630 empty, subject field separating classes almost perfectly; LIAR: 9 statements overlapping splits). Within the 34 PDFs, "calibration" appears in only 2 and no paper reports ECE/Brier/risk–coverage — but Part 3 shows this is a blind spot of *your corpus*, not of the field.

### 2.4 Contradictory findings (scientifically useful)
- Same architecture: >99% on ISOT/FakeNewsNet, ~27–66% on LIAR (Al-obaidi 2024; Thakar 2024) — dataset, not model, drives the headline.
- Multi-source training *reduces* performance (Panda 2022) vs domain-independent training helping (Shahriar 2021/2023).
- Deep models collapse out-of-sample while simpler models degrade gracefully (Iceland 2023) vs hybrids claiming robustness in-domain.
- Implausible results that must not be cited at face value: Reddy 98% and Shalini 99.1% on LIAR (protocol unclear vs six-class norm ~27–48%), Aslam 89.8% LIAR, Al Mukhaini 99.9% (metadata/label leakage almost certain). The matrix flags these.
- Sheet errors found: no titles; Gupta row conflated with Wang 2017 and the identified paper is retracted; Dong is 2020 not 2022; Yoshida 2024 not 2025; Hasan submitted Dec 2025 not 2024; "Anonymous 2026" is Abdulhai et al.

### 2.5 Future work already addressed by later papers
Transformers, ensembles/hybrids, retrieval hybrids (Aspromonte 2025), explanation generation (Yoshida, still below expert quality), psycholinguistic analysis (Salminen 2025), new benchmarks (Dinges/Kretschmar 2026) were all attempted — yet dataset quality and generalisation remain joint-#1 limitations in the 2025–2026 papers. **Lesson: authors' future-work lists are not gaps; the recurring *unfixed* limitations are.**


---

## Part 3: External Literature Review (2023 – December 2026)

Verified closest work per dimension. Full tables: `external-lit-ABC.md`, `external-lit-DEF-novelty.md`, `gap-web-verification.md`.

**A. Cross-domain generalisation — crowded at top venues.** Shahriar et al. (RANLP 2023, peer-reviewed) already do cross-*construct* transfer (news/tweets/reviews); Boumber et al. (LREC-COLING 2024) DIFrauD benchmark, 7 domains; FADED (COLING 2025) adversarial domain-invariant training; MMHT (WWW 2025); StruACL (ACL Findings 2025); Verhoeven et al. (*Computational Linguistics* 2026, DOI 10.1162/COLI.a.585) OOD benchmark; Świerk & Olszowski (2026, DOI 10.3390/info17090866) 15-benchmark transfer matrix, leave-one-dataset-out AUC ≤0.65. Generic "improve cross-domain generalisation" is not a gap.

**B. Psycholinguistic + transformer fusion — recipe settled, added value contradictory.** LingML (2024/ICPR 2026), X-FRAME (2025, DOI 10.3390/app15179498, 286k pooled items), Hashmi et al. (2025, DOI 10.1007/s13278-025-01551-7) show in-domain fusion gains. Against: Salminen et al. (2025, DOI 10.1057/s41270-025-00393-8) LIWC-only ceiling ~67.5% on realistic fake reviews; Hoy & Koulouri (2025) stylistic features transfer better than tokens but still poorly; Świerk & Olszowski (2026) stylometric transfer AUC **0.492 (chance)**, feature directions flipping across benchmarks. Whether fusion helps *calibration* (not accuracy) under shift is untested — and a null result is plausible.

**C. Calibration / uncertainty / abstention — NOT untouched (prior claim corrected).** Pelrine et al. (EMNLP 2023, https://aclanthology.org/2023.emnlp-main.395.pdf) built a generalisation+uncertainty programme; Rivera et al. (UncertaiNLP 2024, DOI 10.18653/v1/2024.uncertainlp-1.10 companion paper 1.12) report ECE/Brier on LIAR; Orlovskiy et al. (2024) defer-to-user via missing-context questions; Raman et al. (2026, DOI 10.4018/IJSWIS.424691) full LIAR/McIntire/ISOT transfer matrix: transformer ECE 0.011–0.018 in-domain → up to **0.49** under transfer; Yelmen (2026, *Applied Sciences*, https://www.mdpi.com/2076-3417/16/21/11026) leakage-controlled calibration error ×2.2–4.4; Likha et al. (2026, *Scientific Reports*, DOI 10.1038/s41598-026-74619-9) full UQ stack in-domain; SPAT-UAD (2026, DOI 10.1007/s10791-026-10961-w) Brier+temperature scaling under paraphrase shift. Zaghouani (InDor@LREC 2026, DOI 10.63317/23yq8ix5asa6) *proposes* conformal abstention without empirical validation. CAWE-X (2026, low-selectivity journal) applies calibrated abstention + risk–coverage on LIAR/FakeNewsNet with a TF-IDF ensemble.

**D. Explainability — stability published, faithfulness-under-shortcut open.** IEEE cross-domain explainable-transformers study (CoAID vs PHEME) already measures SHAP/LIME stability under shift. HEMT-Fake (2025) reports human-judged meaningfulness (plausibility ≠ faithfulness). Open: comprehensiveness/sufficiency faithfulness when the model exploits leakage shortcuts — do explanations expose source tokens or rationalise them?

**E. Leakage/evaluation — ISOT diagnosis saturated in 2026.** Multiple audits (Verma arXiv:2609.25006 preprint: subject-only F1=1.0; Alkhazaleh 2026, DOI 10.11591/eei.v15i6.12782; Decision-Threshold 2026) document duplicates, publisher artefacts, source confounds. "ISOT leaks" is not novelty. Open only as one pre-registered protocol applied consistently across constructs, measuring how rankings/calibration/explanations change per mitigation.

**F. Emerging.** LLM-generated deception: crowded (NAACL 2024/2025, ICLR 2025 MMFakeBench); key warning — psycholinguistic cues *invert* for AI fakes (Gargova & Pérez-Montero, InDor@LREC 2026). Adversarial style rewriting breaks calibration itself (arXiv:2611.11239, preprint). Roman Urdu deception corpus now exists (RU-FRDC, 5,026 reviews, leakage-safe splits, TF-IDF > XLM-R; IJIST 2026, DOI 10.33411/IJIST/1905) — kills "no data" claims, opens English↔Roman-Urdu transfer. Efficient models crowded alone; efficiency × calibration-under-shift untested.

---

## Part 4: Candidate Research Gaps (10) with Novelty Classification

Categories per your brief: 1 = already investigated (reject), 2 = partially investigated, 3 = limited empirical investigation, 4 = potentially unexplored.

| # | Candidate gap | Dim | Category | Closest prior work / what remains |
|---|---|---|---|---|
| G1 | Branch-disagreement selective abstention + conformal coverage, leakage-cleaned, cross-construct hybrid | A+B+C+E | **2 (borderline 3)** | CAWE-X (no fusion), H-FuseNet (no abstention); exact conjunction not found |
| G2 | Explanation faithfulness under leakage-shortcut reliance | D+E | 2/3 | Stability published; faithfulness-vs-shortcut untested |
| G3 | One pre-registered leakage-audit protocol across constructs | E | 2 | ISOT audits saturated; cross-construct protocol open |
| G4 | English↔Roman-Urdu calibrated cross-lingual transfer | F+A+C | 3 | RU-FRDC exists; calibrated transfer not found; data not yet downloaded |
| G5 | Psycholinguistic cue inversion: human vs LLM deception | F+B | 2 | Gargova 2026 shows inversion; detector design response open |
| G6 | Efficiency (distillation/quantisation) × calibration under shift | F+C | 3 | Each alone crowded; interaction untested |
| G7 | Human-uplift: does abstention help fact-checkers? | C | 3 | Proposed (Zaghouani); needs human study — hard for undergrad |
| G8 | Class-conditional/subgroup calibration under shift | C | 3 | Thin everywhere; fold into G1 as analysis |
| G9 | Generic cross-domain generalisation / domain-invariant reps | A | **1 — reject** | COLING/WWW/ACL 2025 |
| G10 | Hybrid BERT+RF architecture for accuracy; LLM-fake detection; plain Urdu classifier | B/F | **1 — reject** | Repeatedly published 2025–2026 |


---

## Part 5: Novelty Verification (component-wise disproof)

Top candidate G1 decomposed: **A** cross-domain transfer · **B** psycholinguistic fusion with transformer · **C** calibration (ECE/Brier/scaling) · **D** selective abstention (risk–coverage) · wrapper **E** leakage-cleaned.

- **4 components (A+B+C+D+E): not found.** Nearest misses, each missing exactly one: **CAWE-X** (Hatem 2026, low-selectivity IJAIML, https://www.svedbergopen.com/index.php/ijaiml/article/download/2896/1818/6442) — A✓ C✓ D✓ E✓, B✗ (TF-IDF ensemble; selective results appear in-domain, cross-dataset selective risk–coverage not clearly reported). **H-FuseNet** (Abdullah et al. 2026, *Machine Learning and Knowledge Extraction*, DOI 10.3390/make8070205) — A✓ B✓ C✓ (in-domain ECE), D✗ (no abstention/risk–coverage), E weak (WELFake leakage unaudited). **HDLF** (IJETAE 2026, low-selectivity) — A✓ B✓ C-claimed, D✗ E✗ (99.2% ISOT).
- **3-component subsets: essentially all done** (A+B+C: H-FuseNet/HDLF; A+C+D: CAWE-X; B+C+D with psycholinguistic B: none found).
- **2-component subsets: crowded** (A+B: X-FRAME/SNAM 2025; A+C: Raman/Yelmen 2026; A+D: Pelrine EMNLP 2023; C+D: CAWE-X) — except **B+D (psycholinguistic + abstention): none found**, the least occupied cell.
- **Alternate terminology** (selective classification, reject option, confidence-/uncertainty-/trust-aware, risk–coverage, conformal) surfaces CAWE-X, SPAT-UAD, AQFND, Zaghouani — no rescue except **conformal coverage checked out-of-distribution**, still only proposed.
- **Citation chains** lead back to Pelrine et al. 2023 (must cite), Xin et al. ACL 2021 (selective prediction), Angelopoulos & Bates (conformal). Orlovskiy 2024 is question-generation, not calibrated abstention; Kretschmar 2026 is LLM-lie FPR thresholding, adjacent only.

**Verdict: G1 = Category 2, borderline 3.** A reviewer will ask "isn't this CAWE-X + features?" Survival requires these differentiators, stated upfront: (i) selective risk–coverage measured *cross-domain* (not in-domain selective + cross AUC separately); (ii) bidirectional transfer across *constructs* under leakage cleaning; (iii) branch-disagreement abstention signal vs margin-only; (iv) conformal coverage checked OOD. Without (i)+(iii), it collapses to already-done-by-parts.

Other candidates: G2 Category 2/3 (stability done, faithfulness-under-shortcut open); G3 Category 2; G4 Category 3 (corpus exists, calibrated transfer not found, but data access unconfirmed); G6 Category 3; G7 Category 3 but human-study feasibility low; G9/G10 Category 1, rejected.

---

## Part 6: Ranked Research Opportunities (weighted scoring)

Weights: Novelty 25, Significance 20, Undergraduate feasibility 15, Datasets 10, Measurability 10, Compute 10, Contribution 10. Scores /100, deliberately uninflated.

| Rank | Candidate | Nov/25 | Sig/20 | Feas/15 | Data/10 | Meas/10 | Comp/10 | Contrib/10 | **Total** |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | G1 Disagreement abstention + conformal, cross-construct, leakage-cleaned | 16 | 17 | 13 | 10 | 10 | 9 | 8 | **83** |
| 2 | G2 Explanation faithfulness under shortcuts | 17 | 15 | 11 | 9 | 8 | 8 | 8 | **76** |
| 3 | G4 EN↔Roman-Urdu calibrated transfer | 18 | 16 | 8 | 5 | 9 | 8 | 8 | **72** |
| 4 | G3 Cross-construct leakage protocol | 12 | 16 | 14 | 10 | 9 | 10 | 6 | **77*** |
| 5 | G6 Efficiency × calibration under shift | 16 | 12 | 13 | 9 | 9 | 10 | 6 | **75** |
| 6 | G5 Cue inversion human vs LLM deception | 14 | 15 | 9 | 6 | 8 | 7 | 8 | **67** |
| 7 | G8 Subgroup calibration | 15 | 13 | 12 | 9 | 8 | 9 | 6 | **72** |
| 8 | G7 Human-uplift abstention | 18 | 18 | 5 | 6 | 7 | 8 | 9 | **71** |
| — | G9/G10 rejected (Category 1) | — | — | — | — | — | — | — | — |

*G3 scores high on feasibility but low on novelty/contribution alone; best used as G1's protocol wrapper, not the headline. G2 is the strongest secondary chapter/extension. G4 is attractive if RU-FRDC data can be obtained — verify access before committing.

---

## Part 7: Final Recommended Research Gap (three formats)

**Simple explanation:** A deception detector trained on hotel reviews may sound confident on political claims — and be confidently wrong. We don't know if a hybrid model that combines a transformer (what text says) with psycholinguistic features (how text behaves) can *notice its own uncertainty* when the domain changes, by checking whether its two halves agree, and refuse to answer when they don't. This study measures that, honestly, after removing dataset leakage that inflates most published scores.

**Formal academic gap statement:** Although calibration degradation under domain shift has been documented for fake-news classifiers (Raman et al. 2026; Yelmen 2026) and calibrated abstention has been applied with TF-IDF ensembles (CAWE-X 2026), no empirical study has evaluated selective prediction where the abstention signal derives from disagreement between a contextual transformer branch and a psycholinguistic-feature branch, under leakage-cleaned bidirectional transfer across deception constructs, nor tested whether conformal coverage guarantees hold under such shift (proposed, unvalidated: Zaghouani 2026).

**Precise research problem:** Given binary deception/veracity classifiers trained on one construct (deceptive opinion spam, political claim veracity, fake-news articles) and evaluated on another after deduplication and artefact removal, quantify (a) calibration degradation, (b) risk–coverage trade-offs of margin-based vs branch-disagreement-based vs conformal abstention, and (c) empirical conformal coverage OOD, for transformer-only, feature-only, and hybrid models.

## Part 8: Proposed Research Topic

**"Knowing When It Doesn't Know: Branch-Disagreement Selective Abstention and Conformal Coverage for Hybrid Deception Detection Under Leakage-Cleaned Cross-Construct Shift"**

## Part 9: Research Questions

- **RQ1:** After leakage cleaning, how do accuracy, ECE and Brier score degrade in bidirectional cross-construct transfer (Opinion Spam ↔ LIAR ↔ Fake-or-Real News) for transformer-only, psycholinguistic-feature-only, and hybrid models, relative to within-domain performance and to Raman/Yelmen baselines?
- **RQ2:** Does psycholinguistic fusion improve cross-domain *calibration and risk–coverage* beyond accuracy — or does it replicate the chance-level stylometric transfer of Świerk & Olszowski (2026)? (Pre-registered as genuinely two-sided.)
- **RQ3:** Does branch disagreement provide a better abstention signal than prediction margin, and what coverage must be sacrificed to restore ≥90% precision cross-domain?
- **RQ4:** Do split-conformal prediction sets maintain nominal coverage under cross-construct shift, and how does coverage failure relate to calibration degradation?


---

## Part 10: Research Methodology

### Datasets (all already downloaded; verify counts from files before use)
| Dataset | Construct / labels | Size (verified) | Source / licence |
|---|---|---|---|
| Deceptive Opinion Spam | Deception by design; truthful/deceptive × pos/neg | 1,600, perfectly balanced, median 128 words | https://myleott.com/op_spam_v1.4.zip · CC BY-NC-SA 3.0 |
| LIAR | Claim veracity; 6-way pants-fire→true | 10,240/1,284/1,267 train/valid/test, median 16–17 words | https://www.cs.ucsb.edu/~william/data/liar_dataset.zip · research only |
| Fake-or-Real News | Fake-news articles; FAKE/REAL | 6,335 in EDA (3,164/3,171), median 597 words; folder README says ~11k — **reconcile from file** | https://github.com/joolsa/fake_real_news_dataset · licence unstated |
| ISOT (sanity check only) | Fake-news; subject-field leakage | 23,481 fake/21,417 true; 25.7% duplicate fakes | UVic ISOT page · research use |
| FakeNewsNet (optional, title-only) | Fake-news titles/URLs only in download — full text requires crawl; do not claim article-level results | 4 CSVs | https://github.com/KaiDMML/FakeNewsNet |

**Compatibility problems to state openly:** constructs differ (intent vs veracity vs source); text length differs 16 vs 597 median words (truncate/pad policy + length-stratified analysis required); LIAR binary mapping is a modelling choice — primary mapping {pants-fire, false, barely-true} vs {half-true, mostly-true, true}, sensitivity analysis excluding half-true, plus 6-way secondary results.

### Leakage protocol (apply before any modelling)
Exact + near-duplicate removal before splitting; remove LIAR split overlaps; speaker-disjoint LIAR split as robustness check; drop ISOT subject/datelines; artefact-only baseline (metadata/source tokens) reported; no test-set threshold tuning (validation only).

### Models & baselines
TF-IDF + Logistic Regression; Random Forest/XGBoost on psycholinguistic/stylometric features (certainty/hedging, pronouns, lexical diversity, readability, punctuation, sentiment, numeric-claim density — open feature extraction, no proprietary LIWC licence assumed); DistilBERT (and RoBERTa if compute allows); hybrid late-fusion stacking with disagreement feature |p_transformer − p_feature|. Calibration: temperature scaling, isotonic; abstention: margin threshold, disagreement threshold, split-conformal.

### Design & metrics
Within-domain CV + full bidirectional cross-construct matrix (3×3) + leave-one-dataset-out pooled training; ≥3 seeds; accuracy, macro-F1, AUC, **ECE, Brier, risk–coverage curves/AURC, precision@coverage, conformal empirical coverage vs nominal**. Ablations: remove psycholinguistic branch; remove disagreement feature; artefact features on/off; binary-mapping sensitivity. Statistics: bootstrap CIs, paired comparisons across seeds. **Compute:** DistilBERT fine-tunes on ≤12k short/medium texts + RF — Colab free/ modest GPU feasible; total well under a day of GPU time.

## Part 11: Expected Contribution
1. First leakage-cleaned, cross-construct risk–coverage audit of a disagreement-based hybrid, against Raman/Yelmen calibration baselines — a measurement contribution the field's framework paper (Zaghouani 2026) explicitly calls for.
2. Evidence (positive or null) on whether psycholinguistic fusion improves *trustworthiness* under shift, resolving contradictory B-dimension findings in the calibration dimension.
3. Empirical conformal-coverage failure profile OOD for text deception/veracity.
4. Reusable protocol + artefact-baseline reporting template for undergraduate-scale trustworthy NLP.

## Part 12: Risks and Limitations (why this might NOT be novel)
- **Near-duplicates exist:** CAWE-X + H-FuseNet between them cover every component; without differentiators (i)+(iii) in Part 5, reviewers will reject as incremental. CAWE-X/H-FuseNet are low/mid-selectivity venues — that weakens, but does not erase, prior art.
- **Field moving fast:** three key C-dimension papers are Nov–Dec 2026; re-run component searches before submission and before viva. A 2027 hybrid+conformal paper would close the conjunction.
- **Construct mismatch** may dominate results (models may fail because labels mean different things, not because deception cues don't transfer) — frame as cross-construct study, include within-construct controls.
- **Null result risk:** stylometric transfer at chance (Świerk & Olszowski) and cue inversion for AI text (Gargova 2026) make H2 genuinely uncertain; pre-register two-sided hypotheses.
- **Search limits:** web-indexed literature, not a systematic review; IEEE/Springer/ScienceDirect paywalled items verified at abstract level where noted; 13/47 corpus papers not full-text; Yelmen author details and some 2026 MDPI items need verification before citing.
- **Dataset licences** (LIAR research-only, Fake-or-Real unstated) constrain redistribution; publish code/protocol, not data.

## Part 13: Beginner-to-Researcher Roadmap
1. **Weeks 1–2 — Foundations:** Python/pandas/scikit-learn; TF-IDF+LR baseline on Opinion Spam and LIAR (starter EDA protocol); learn ECE/Brier/risk–coverage on toy examples.
2. **Weeks 3–4 — Leakage protocol:** dedupe/artefact baselines; reproduce ISOT subject-field leakage; freeze pre-registered protocol.
3. **Weeks 5–7 — Branches:** psycholinguistic feature extractor + RF; DistilBERT fine-tune; within-domain results table.
4. **Weeks 8–10 — Transfer matrix:** cross-construct evaluation, calibration methods, multi-seed runs.
5. **Weeks 11–13 — Abstention:** margin vs disagreement vs conformal; risk–coverage analysis; ablations.
6. **Weeks 14–16 — Write-up:** compare against Pelrine/Raman/Yelmen/CAWE-X/H-FuseNet explicitly; limitations; supervisor draft. Optional extension: G2 faithfulness chapter or G4 Roman-Urdu if data access confirmed.

**Supervisor one-liner:** "Everyone reports accuracy; calibration collapse under shift is now documented — but nobody has tested whether a hybrid's two branches disagreeing can drive trustworthy abstention across deception constructs after leakage removal, or whether conformal guarantees survive. That's the measurement I will make."
