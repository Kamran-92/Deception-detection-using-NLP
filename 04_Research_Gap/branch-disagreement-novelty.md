# Targeted Novelty Investigation: Transformer–Psycholinguistic Branch Disagreement for Error Identification in Deception Detection Under Domain Shift

Date: 2026-12-24. Exact RQ: *"Does disagreement between a transformer-based contextual language model and an independently trained psycholinguistic-feature model provide additional information for identifying incorrect predictions in text-based deception detection under domain shift, compared with ordinary confidence-based abstention?"*

## Conclusion: B — partial prior work, defensible empirical gap remains (narrow)

Every component exists separately; the exact combination was not found. Generic disagreement-abstention in fake news exists (CAWE-X 2026, homogeneous TF-IDF ensemble, no confidence-only matched-coverage baseline, selective results in-domain). Transformer+psycholinguistic fusion exists (X-FRAME, H-FuseNet) but fused before classification — no independent branch predictions, no disagreement measure, no abstention. Adjacent ML establishes disagreement can beat confidence as a *replacement* score (Jiang 2018; Schirmer 2023) and that confidence is shift-fragile (Ovadia 2019; Varshney 2022), but no paper found tests *incremental* value of heterogeneous-branch disagreement *conditioned on* confidence, in deception, on an unseen domain. Absence in these searches is not proof of absence (see limits).

## Search log
Three parallel clusters, browser.search + browser.open of OA full texts, 2026-12-24. Cluster 1 (deception/fake-news selective prediction): 20 queries, ~146 hits screened. Cluster 2 (ensemble disagreement / psycholinguistic uncertainty / fusion): 19 queries, ~115 hits. Cluster 3 (adjacent general NLP/ML): 24 queries, 137 hits. Queries covered all 7 user-listed combinations plus selective classification, reject option, risk-coverage, co-training disagreement, ensemble diversity, misclassification/failure prediction, OOD error detection, heterogeneous ensemble disagreement. Sources surfaced: ACL Anthology, arXiv, Semantic Scholar/Google Scholar-indexed pages, Crossref DOIs, IEEE, Springer, ScienceDirect (Neurocomputing), MDPI, NeurIPS/ICLR/UAI proceedings. Not a systematic Scopus/Web of Science review; paywalled full texts not read; 2026 low-selectivity venues flagged.

Notable negative result: queries for selective prediction/abstention in *deception / deceptive-review* detection returned no peer-reviewed empirical paper — empirical selective-prediction work is in fake-news/misinformation/rumor/fact-checking, a different construct.

## Comparison table (18 papers)
Coding: Sep=separate contextual+psycholinguistic branches retained · Dis=explicit disagreement measured · Abs=disagreement used to abstain/reject · Unseen=unseen-domain test · vsConf=compared vs confidence abstention (matched coverage/incremental).

| Paper | Venue/year, type | DOI/URL | Sep | Dis | Abs | Unseen | vsConf |
|---|---|---|---|---|---|---|---|
| CAWE-X, Hatem | IJAIML 2026, journal (low assurance, "illustrative" results) | 10.51483/IJAIML.2896 | No (4 TF-IDF learners) | Yes (2-2 split, err 0.449 vs 0.244 unanimous) | Yes (split+margin) | Cross-dataset AUC only; selective in-domain | No |
| Pelrine et al. | EMNLP 2023, peer-reviewed | 10.18653/v1/2023.emnlp-main.395 | No | No (post-hoc overlap) | Self-uncertainty only | Partial | No |
| Zaghouani | InDor@LREC 2026 workshop position | aclanthology.org/2026.indor-1.7 | Proposed | Proposed | Proposed conformal | No | No |
| Suprem & Pu / Suprem et al. | arXiv:2205.07154; IEEE CIC 2022 | 10.1109/CIC56439.2022.00022 | No | Partial (prediction vs cluster proxy) | Yes | Yes, 9 datasets | Partial |
| Das, Basak & Dutta | Neurocomputing 2022, peer-reviewed | 10.1016/j.neucom.2021.12.037 | No (metadata fused) | No (MC-dropout var) | No | No | No |
| Qazi et al. | Sci Rep 2026, peer-reviewed | 10.1038/s41598-026-39046-w | No | No | Prompted | Partial (language) | No |
| Likha et al. | Sci Rep 2026, peer-reviewed | 10.1038/s41598-026-74619-9 | No | Generic ensemble var | No rule | No | No |
| SAFE-MR, Ni | arXiv:2610.06708, preprint | arxiv.org/abs/2610.06708 | No | No (evidence sufficiency) | Yes | Not established | Yes (AURC 0.105→0.075 vs MaxProb) |
| X-FRAME, Nwaiwu et al. | Applied Sciences 2025, peer-reviewed | 10.3390/app15179498 | Partial (fused) | No | No | Weak (aggregated) | No |
| H-FuseNet, Abdullah et al. | MAKE 2026, peer-reviewed | 10.3390/make8070205 | Partial (fused; feature ablation 92.91%) | No | No | Yes cross-dataset | No |
| Salminen et al. | J Marketing Analytics 2025, peer-reviewed | 10.1057/s41270-025-00393-8 | Separate families, not paired | No | No | No | No |
| Ilias et al. | arXiv:2210.03080, preprint | 10.48550/arXiv.2210.03080 | Partial (LIWC fused variant) | No | No | No | No |
| Ali & Hanan | JAICF 2025, venue unverified | 10.5281/zenodo.24652429 | Regimes compared | No | No | Yes | No |
| Xin et al. (adjacent) | ACL-IJCNLP 2021, peer-reviewed | 10.18653/v1/2021.acl-long.84 | No | No | Confidence-based | No | Defines baseline |
| Jiang et al. (adjacent) | NeurIPS 2018, peer-reviewed | proceedings.neurips.cc (trust score) | Partly (NN density check) | Agreement concept | Ranking only | No | Replacement, beat confidence |
| Kamath et al. (adjacent) | ACL 2020, peer-reviewed | 10.18653/v1/2020.acl-main.503 | No (RF error calibrator) | No | Yes | Yes QA shift | Yes (56.1 vs 48.2% cov @80% acc) |
| Varshney et al. (adjacent) | Findings ACL 2022, peer-reviewed | 10.18653/v1/2022.findings-acl.158 | No | No | Yes | Yes OOD/adversarial | Yes; nothing beat MaxProb consistently |
| Schirmer et al. (adjacent) | NeurIPS 2023 DistShift workshop | arxiv.org/abs/2312.08033 | Partly (19 vision archs) | Yes divergence | No | Yes corruptions | Replacement OOD AUC; no incremental |
| Jiang, Nagarajan et al. (adjacent) | ICLR 2022, peer-reviewed | arxiv.org/abs/2106.13799 | No homogeneous SGD | Yes aggregate | No | Yes OOD | Theory only |
| Chen et al. (adjacent) | NeurIPS 2021, peer-reviewed | arxiv.org/abs/2106.15728 | No | Yes ensemble vs model | Error flagging | Yes shift | No |

Access: OA full text read for CAWE-X, Pelrine, Zaghouani, Das, Likha, X-FRAME, H-FuseNet, Salminen, Ilias, and all cluster-3 adjacent papers; abstract/excerpts for Suprem, Ali & Hanan, Xin, Jiang (SGD), Chen, SAFE-MR.

## Closest prior work — deep dives
1. **CAWE-X 2026** — closest mechanism: disagreement (2-2 split) forces abstention, error-rate strata reported, cross-dataset AUCs. Different: homogeneous TF-IDF learners (no transformer, no psycholinguistic branch), selective/risk-coverage only in-domain, no confidence-only selector at matched coverage → incremental value unisolated. Low-assurance venue, self-described illustrative results.
2. **H-FuseNet 2026** — closest architecture+shift: transformer + handcrafted deception features, cross-dataset 87/84/91%, calibration in-domain, standalone feature model viable. Different: fused single classifier; disagreement never measured; no abstention.
3. **Pelrine et al. EMNLP 2023** — closest established misinformation-uncertainty: GPT-4 self-uncertainty abstention, transfer analysis, model complementarity noted. Different: single-model uncertainty; disagreement analysed post-hoc, never used as selector; no psycholinguistic branch, no risk-coverage.
4. **Salminen et al. 2025 + Ali & Hanan 2025** — motivation + confound: LIWC model far weaker than transformer (67.5 vs 81.9%); linguistic features degrade differently cross-dataset. Neither measures per-instance disagreement. Implication: naive disagreement may just detect the weak branch's errors — design must control this.
5. **Adjacent: Jiang 2018 / Schirmer 2023 / Varshney 2022** — disagreement/trust scores can beat confidence as replacement (no shift / vision OOD); but in NLP OOD selective prediction, nothing consistently beat MaxProb (Varshney). Prior probability the RQ answer is "no incremental value" is substantial — that null is itself publishable if measured cleanly, but plan for it.

## Recommendation: CONTINUE, but NARROW — critical conditions
Do not claim "disagreement abstention for deception" or "hybrid fusion" as novel. Defensible narrowed RQ: *"On leakage-cleaned cross-construct transfer (deceptive reviews ↔ claims ↔ fake news), does transformer–psycholinguistic disagreement improve error identification (AUROC/AUPR for incorrect predictions) and selective risk-coverage beyond (a) transformer confidence alone, (b) confidence+homogeneous-ensemble disagreement, at matched coverage?"*

Minimum defensible experiment: independent branches (DistilBERT/RoBERTa; LIWC-style features + RF/LR), disagreement scores (label mismatch, |p1-p2|, JS divergence), selectors compared at matched coverage (confidence-only, disagreement-only, combined logistic stack), homogeneous control (2 transformers, different seeds), leave-one-dataset-out both directions, leakage cleaning (dedupe, drop ISOT subject), CIs/multi-seed, branch-strength confound analysis (condition on which branch is right).
Kill criteria: combined selector ≤ confidence-only within CI on ≥2 transfer directions, or homogeneous disagreement matches heterogeneous → heterogeneity claim dead; pivot to reporting null + calibration analysis or abandon.
Risks: CAWE-X/H-FuseNet reviewers' "incremental combination" objection; weak-branch confound; construct mismatch; field closing fast (re-search before submission); search limits above.
