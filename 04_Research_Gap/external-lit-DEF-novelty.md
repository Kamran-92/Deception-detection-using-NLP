# External literature + novelty disproof — Dimensions D–F
Date: 2026-12-24. Method: browser.search (varied queries, log §5) + browser.open verification of closest hits (H-FuseNet, Cross-Domain Explainable Transformers, Roman Urdu, Decision-Threshold Misalignment). Prior: gap-web-verification.md, research-gap-analysis.md. No invented citations; venue quality flagged. Absence = not found in these searches, not proof of non-existence.

**Headline disproof result:** No exact 4-component paper found (cross-domain + psycholinguistic fusion + calibration + selective abstention, leakage-cleaned). BUT two 2026 papers each cover 3 of 4, and one covers the evaluation wrapper almost entirely. Novelty is narrower than prior report implied — see §4 verdict Category 2.

## D. Explainability / faithfulness stability cross-domain
| Work | Venue/type | What it does | Gap left |
|---|---|---|---|
| Cross-Domain Analysis of Fake News Detection With Explainable Transformers, IEEE Expert (?) magazine, computer.org https://www.computer.org/csdl/magazine/ex/5555/01/11373278/2dZJoUAUwes | Peer-reviewed magazine (verify year/authors before citing; page text omitted them) | RoBERTa/DistilBERT + SHAP/LIME on CoAID vs PHEME; explicitly studies explanation stability/coherence under domain shift, polarity/length/virality perturbations; SHAP more stable biomedical, LIME sensitive syntactic; agreement >85% stable, 63% perturbed | Stability/agreement ≠ faithfulness (no comprehensiveness/sufficiency/deletion vs ground truth); no leakage/shortcut induction; English only (authors state multilingual open) |
| Evaluating Explanation Faithfulness and Efficiency in Transformer-Based Fake News Detection Using SHAP and LIME, EasyChair slide https://easychair.org/smart-slide/slide/hWN7G | Conference slide, weak evidence | BERT/WELFake, 8 criteria faithfulness/robustness/consistency/runtime; SHAP more faithful/stable, LIME 3.4× faster | Single dataset, in-domain; WELFake leakage-prone |
| HEMT-Fake, Frontiers in AI 2025 https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2025.1690616/full | Peer-reviewed | Attention+SHAP+LIME token/sentence/modality, Hindi/Gujarati/Marathi/Telugu/English; 82% explanations human-judged meaningful | Plausibility, not faithfulness; no cross-domain faithfulness degradation |
| Misinformation Detection using LLMs with Explainability, arXiv:2510.18918 https://arxiv.org/html/2510.18918v1 | Preprint/ACAI per prior | RoBERTa/DistilBERT + LIME/SHAP, COVID+GossipCop, claims faithful rationales | Claim not benchmarked rigorously |
| A Compact CNN–BiLSTM… Post Hoc Explanations and Cross-Dataset Evaluation, MDPI 2026 https://www.mdpi.com/2073-431x/15/10/730 | Peer-reviewed (MDPI) | Cross-dataset ISOT→FakeNewsNet degradation, overlap analysis (TruthSeeker 99.94% train overlap), LIME variable fidelity, SHAP/LIME complementary; explicitly warns post-hoc ≠ causality/stability | Explanations illustrative, not faithfulness-under-shortcut experiment |
| Explanation Drift Under Adversarial Perturbation, arXiv:2612.38626 (23 Dec 2026) https://arxiv.org/abs/2612.38626v1 | Preprint, adjacent (extremist content) | Ensemble RF/SVM/XGBoost, synonym perturbation: predictions flip 7% but explanation top-k overlap only 44–47%; stability correlates confidence drop | Not deception/fake-news; small n=85 |
| CAWE-X 2026 (below) | Low-selectivity journal | Includes explanation faithfulness testing alongside calibration/abstention/cross-dataset | TF-IDF n-gram attributions only |

**D verdict:** "SHAP/LIME stability cross-domain" is now directly published (IEEE piece) — do not claim it. Still open: faithfulness (ERASER comprehensiveness/sufficiency, deletion/insertion, ROAR-style) *when model relies on leakage shortcuts*, and whether explanations expose vs rationalise source tokens; faithfulness degradation curve vs calibration degradation under same shift; multilingual/code-mixed faithfulness.

## E. Dataset leakage / shortcuts / evaluation protocols
| Work | Venue/type | Finding/protocol |
|---|---|---|
| Verma, What Does 99% Accuracy Measure? arXiv:2609.25006 https://arxiv.org/abs/2609.25006v1 | Preprint 2026 | ISOT subject-only F1=1.000; removing metadata+Reuters tag (99.2% real)+6,251 duplicates only −1.21 F1 (diffuse editorial style); topic-disjoint AP 0.9995→0.9475, F1→0.8067 largely prior/threshold; DistilBERT degrades more; ISOT→LIAR AUC 0.54–0.57. Recommends metadata-only, small-sample, topic-disjoint diagnostics |
| Alkhazaleh, leakage-audited comparison, Bulletin EEI 2026, DOI 10.11591/eei.v15i6.12782 https://beei.org/index.php/EEI/article/view/12782 | Peer-reviewed journal | WELFake/LIAR/FakeNewsNet/COVID: 5 publisher artifacts in 32.8%, 99.7% label purity; fake exact-duplicates 15× real; after mitigation+source partition 7 architectures inseparable, TF-IDF LR ≈ best neural, LIAR AUC 0.57–0.59; audit tool released |
| Decision-Threshold Misalignment, Applied Sciences 2026 https://www.mdpi.com/2076-3417/16/21/11026 | Peer-reviewed (MDPI) | Leakage-controlled bidirectional transfer, 80 runs; source-term classifier Macro-F1 0.994 ISOT→0.355 pooled after cleaning; worst transfer F1 0.217, calibration error ×2.2–4.4, 82–95% predicted fake vs 20% true; threshold recovery 63% one direction, ~1% reverse |
| Explainable Fake-News Detection Under Distribution Shift, MDPI 2026 https://www.mdpi.com/2813-2203/5/4/61 | Peer-reviewed (MDPI) | 26,685 exact GonzaloA–WELFake overlaps; Reuters-dateline edits flip decoder probabilities; cross-corpus F1 collapse |
| Raman, Cross-Corpus Generalization and Calibration, IJSWIS 2026 DOI 10.4018/IJSWIS.424691 (via search result) | Peer-reviewed journal | LIAR/McIntire/ISOT all-pairs, multi-seed, calibration+interpretability; news→news 0.943, →statement chance ≤0.527; transformer ECE in-domain ~0.011–0.018 → up to 0.49 OOD |
| Roman Urdu RU-FRDC 2026 (F below) | Journal | Leakage-safe dedupe+disjoint splits as selling point — protocol spreading to low-resource |

**E verdict:** ISOT/WELFake leakage diagnosis is saturated in 2026 (≥4 audits). A general protocol is also largely assembled piecemeal: metadata/artifact-only baseline, dedupe before split, source/speaker/topic/event-disjoint, bidirectional transfer, threshold-independent + calibration metrics, prior-matched analysis. Remaining defensible E-work: applying *one pre-registered protocol consistently across deception constructs* (opinion spam ↔ LIAR ↔ FakeNewsNet ↔ Roman Urdu) and measuring ranking/calibration/explanation changes per mitigation step — not discovering leakage.

## F. Emerging
### F1 LLM-generated deception / human vs AI
| Work | Venue | Point |
|---|---|---|
| Have LLMs Reopened Pandora's Box, NAACL 2025 https://aclanthology.org/2025.naacl-long.142.pdf | Peer-reviewed top | Human-LLM co-created fakes; LLMs ~60% fake detection ≈ humans |
| Can Humans Tell? WebSci Companion 2026, DOI 10.1145/3795513.3807431 https://arxiv.org/html/2604.03755 | Peer-reviewed companion | 1,054 participants, 6 LLMs: cannot distinguish human/machine; source ≠ authenticity axes decoupled |
| Gargova & Pérez-Montero, Multilingual Linguistic Analysis Human vs LLM News, InDor@LREC 2026 https://aclanthology.org/2026.indor-1.9.pdf | Workshop peer-reviewed | GPT-5/Gemini2.5/Grok4 EN/ES/BG: LLM disinfo neutral/homogenised vs human emotional intensification; 96% signature classification — psycholinguistic cues *invert* for AI fakes (important for fusion hypothesis) |
| Jaeger et al., Human vs Machine Deception, arXiv 2026 http://arxiv.org/pdf/2604.09960v2.pdf | Preprint | Paired human fake vs LLM rewrite, lexical/readability/emotion ensemble AUC 0.993 in paired controlled setting — likely template leakage, not field performance |
| Kretschmar et al., Liars' Bench, arXiv:2511.16035 (2025, rev 2026) | Preprint | LLM lie detection, 1% FPR threshold calibration on Alpaca control; no method wins everywhere. Adjacent construct (model lies ≠ fake news) |

### F2 Adversarial manipulation
| Work | Venue | Point |
|---|---|---|
| Park et al., AdStyle, WWW 2025 DOI 10.1145/3696410.3714569 | Peer-reviewed top | LLM style-conversion attacks; adversarial style augmentation defence |
| Singh et al., Style Rewriting Breaks Calibration, arXiv:2611.11239 https://arxiv.org/html/2611.11239v1 | Preprint 2026 | Zero-shot LLM detectors confidently wrong under sensational rewrite, below chance; calibration fragility co-located upper layers. Directly relevant: abstention signal itself breaks under attack |
| TREPAT, EMNLP 2025 (via search) | Peer-reviewed top | LLM paraphrase adversarial examples under query limits, BODEGA |
| SPAT-UAD, Discover Computing 2026 https://link.springer.com/article/10.1007/s10791-026-10961-w (also ResearchSquare preprint) | Peer-reviewed/preprint versions | Semantics-preserving adversarial training + uncertainty-aware adaptive threshold, Brier penalty, LIAR/Constraint-COVID/PHEME event-disjoint; ECE 0.054. Calibration+threshold, no psycholinguistic fusion, no risk-coverage abstention as headline |

### F3 Code-mixed / multilingual / low-resource (Urdu/Hindi/Roman)
| Work | Venue | Point |
|---|---|---|
| Noor Ul Ain, Saeed & Akram, Detecting Fake Reviews in Roman Urdu, IJIST 2026 DOI 10.33411/IJIST/1905 https://econpapers.repec.org/article/abqijist1/v_3a8_3ay_3a2026_3ai_3a3_3ap_3a1237-1252.htm | Journal (low-mid selectivity) | **Roman Urdu deception now has a corpus**: RU-FRDC 5,026 fake/real reviews, leakage-safe splits, TF-IDF LR 0.9175 > XLM-R 0.9143. Kills "no Roman Urdu deception data" claim; opens cross-domain EN opinion-spam ↔ Roman Urdu review transfer |
| IndicClaimBuster, IJCNLP-AACL 2025 https://aclanthology.org/2025.ijcnlp-long.133.pdf | Peer-reviewed | 9,153 claims EN/Hindi/Bengali/Hindi-English code-mixed with evidence |
| HoaxMixPlus LT-EDI 2025 (via 2027 journal) | Shared task | 5,105 Hindi-English code-mixed hoax comments |
| M&M-RAG Urdu multimodal, J Intell Inf Syst 2026 DOI 10.1007/s10844-026-01042-x | Peer-reviewed | Native-script Urdu 21,715 pairs, RAG/LVLM zero-shot cross-lingual |
| Multi-domain Urdu ensemble, Sci Rep 2025 DOI 10.1038/s41598-025-91054-4 | Peer-reviewed | Stacked ELECTRA/mBERT/XLM-R 0.914 Urdu |
| Hybrid uncertainty-aware Malayalam, Sci Rep 2026 DOI 10.1038/s41598-026-74619-9 | Peer-reviewed | MC-dropout+ensemble+evidential, ECE 0.0066 in-domain — uncertainty in low-resource exists, but in-domain only |
| Hinglish hallucination probing, arXiv:2609.22138 | Preprint | Code-mixing transfer of truthfulness probes AUROC 0.88–0.99 |

**F3 verdict:** Plain Urdu/Hindi/Roman classification crowded; calibrated abstention + leakage-cleaned cross-lingual/cross-domain (EN→Roman Urdu) still not found.

### F4 Efficient models
| Work | Venue | Point |
|---|---|---|
| FakeZero, TrustCom 2025 / arXiv:2510.25932 https://arxiv.org/html/2510.25932 | Peer-reviewed conf + preprint | Quantised DistilBERT 67.6MB 97.1% macro-F1 pooled 239k (leakage-suspect), TinyBERT-Quant 14.7MB ~40ms browser |
| WISE, WSDM Companion 2026 https://arxiv.org/html/2512.24000v1 | Peer-reviewed companion | 8 lightweight transformers Fakeddit fake-vs-satire incl Brier/ECE; MiniLM best accuracy |
| Lightweight multimodal CMCM/PE-CMA, Appl Sci 2026 DOI 10.3390/app162110797 | MDPI | MobileNetV3+TinyBERT Fakeddit/Weibo ~91–92% |

**F4 verdict:** Efficiency alone solved/crowded; efficiency × calibration-under-shift (does quantisation/distillation worsen ECE/abstention?) not found — viable secondary axis, cheap.

## 4. Component-wise novelty disproof — top candidate
Components: **A** cross-domain (leave-one-dataset/bidirectional transfer) · **B** psycholinguistic/stylometric fusion with transformer · **C** calibration (ECE/Brier, scaling) · **D** selective abstention (risk-coverage/reject option). Wrapper **E** leakage-cleaned.

### 4-component (A+B+C+D[+E]): NOT FOUND
Closest near-misses, each missing exactly one:
- **CAWE-X (Hatem 2026, IJAIML low-selectivity)** https://www.svedbergopen.com/index.php/ijaiml/article/download/2896/1818/6442 — A✓ (LIAR→PolitiFact/GossipCop AUC 0.713/0.667) C✓ (Platt/isotonic, ECE 0.049→0.026) D✓ (Requires Verification, coverage 0.801, selective F1 0.683→0.733, risk-coverage) E✓ leakage control + faithfulness testing. **B✗**: TF-IDF n-gram ensemble (NB/LR/SVM/RF); DistilBERT only a baseline, no psycholinguistic features. Also selective results appear in-domain; cross-dataset selective risk-coverage not clearly reported.
- **H-FuseNet (Abdullah et al. 2026, Mach Learn Knowl Extr, DOI 10.3390/make8070205)** https://www.mdpi.com/2504-4990/8/7/205 — A✓ (WELFake→FakeNewsNet/CoAID/LLM-misinfo 87/84/91%) B✓ (transformer + handcrafted linguistic/stylistic/deception features) C✓ (Brier 0.012, ECE 0.009 — in-domain WELFake) **D✗** (browser.find "abstain": no matches; no risk-coverage). E weak (WELFake leakage not audited; 98.9% in-domain suspect).
- **HDLF (IJETAE 2026, low-selectivity)** http://www.ijetae.com/files/Volume16Issue5/IJETAE_0526_01.pdf — A✓ zero-shot ISOT→FakeNewsNet B✓ RoBERTa+32 LIWC-style cross-attention C✓ calibration claimed **D✗**, E✗ (99.2% ISOT).
- **AQFND (Thakar & Bhatt 2026, J Trends CS Smart Technol, DOI 10.36548/jtcsst.2026.3.021)** — fusion (Qwen2.5+TF-IDF, not psycholinguistic) + entropy/confidence threshold τ=0.65 (≈D) evaluated *on* LIAR/PolitiFact/GossipCop separately (not A transfer), no C metrics found. 2-ish components under alternate terminology "trust-aware".

### 3-component subsets: ALL DONE
A+B+C: H-FuseNet, HDLF. A+C+D: CAWE-X. A+B+D: none clean (AQFND approx if TF-IDF counts as B and multi-dataset as A — it should not). B+C+D: none found with psycholinguistic B (SPAT-UAD is C+adaptive-threshold without B; SRFP multimodal calibration+selective@80% https://link.springer.com/article/10.1007/s44443-026-01256-7 without B/A-transfer).

### 2-component subsets: ALL CROWDED
A+B: X-FRAME 2025, SNAM 2025. A+C: Decision-Threshold 2026, Raman 2026, Singh style-calibration. A+D: Pelrine et al. EMNLP 2023 https://aclanthology.org/2023.emnlp-main.395.pdf (generalization+uncertainty+impossible-example detection, LIAR-New Possibility labels) — earlier than prior report credited. B+C: HDLF/H-FuseNet. B+D: none found (weakest pair — see below). C+D: CAWE-X, R2VC arXiv:2609.11955, Calibrated Selective Fact-Checking arXiv:2607.18240 https://arxiv.org/html/2607.18240 (evidence-chain abstention, AURC).

### Alternate terminology check
"selective classification / reject option / risk-coverage" → CAWE-X + general selective-prediction canon (Geifman & El-Yaniv; Xin et al. ACL 2021 Art of Abstention https://aclanthology.org/2021.acl-long.84.pdf). "confidence-aware" → CAWE-X exactly. "uncertainty-aware" → SPAT-UAD, Malayalam Sci Rep, UncertaiNLP workshop. "trust-aware" → AQFND. "conformal" → Zaghouani framework (proposal), AI-text false-positive control; no empirical conformal fake-news abstention under shift found. Terminology change does not rescue novelty except conformal-under-shift specifically.

### Citation-chain check of five named papers
- **Zaghouani InDor@LREC 2026** DOI 10.63317/23yq8ix5asa6 https://aclanthology.org/2026.indor-1.7.pdf — refs point *back* to Xiao et al. 2022 (temperature scaling/domain shift), Desai & Durrett 2020, Xin et al. 2021 selective prediction, Angelopoulos & Bates conformal. No empirical predecessor combining A+B+C+D cited; framework still unvalidated empirically in searches.
- **CAWE-X** — refs Feng et al. 2023, Hendrickx et al. 2024 (selective classification), Traub et al. 2024 (AURC caution), Pelrine et al. 2023. Chain leads to Pelrine (A+D-ish, GPT-4) — must cite.
- **Decision-Threshold Misalignment 2026** — refs general ML calibration-under-shift + dataset-bias; no B/D. Newer sibling Raman 2026 covers A+C.
- **Orlovskiy et al. UncertaiNLP 2024** DOI 10.18653/v1/2024.uncertainlp-1.10 https://aclanthology.org/2024.uncertainlp-1.10/ — missing-context question generation on LIAR-New, *not* calibrated abstention; chain to Pelrine 2023 + CLAM. Weaker neighbour than prior report implied.
- **Kretschmar Liars' Bench** arXiv:2511.16035 — 1% FPR thresholding from Goldowsky-Dill et al. 2025; construct is LLM lies, no A/B/C/D for fake news. Cite only for FPR-operating-point framing.
- Newer than all: H-FuseNet (Jul 2026), AQFND (Aug 2026), SPAT-UAD, Verma audit, Roman Urdu RU-FRDC — field closing fast in low/mid venues.

### Verdict
Categories: 1=exact work exists · 2=near-duplicate(s) cover all-but-one component, combination incremental, high reviewer risk · 3=components known separately, exact combination novel and defensible · 4=wholly novel.
**Top candidate = Category 2 (borderline 2/3).** Exact A+B+C+D+E not found, but CAWE-X (A+C+D+E+faithfulness) and H-FuseNet/HDLF (A+B+C) between them cover every element; a reviewer will ask "CAWE-X + psycholinguistic features?" Survival requires differentiators CAWE-X/H-FuseNet lack, stated upfront: (i) selective risk-coverage measured *cross-domain* (not in-domain selective + cross AUC separately), (ii) calibration degradation + abstention recovery under leakage-cleaned bidirectional transfer across *constructs* (opinion spam↔claims↔news, optionally EN↔Roman Urdu RU-FRDC), (iii) branch-disagreement (transformer vs psycholinguistic RF) as abstention signal vs margin-only, (iv) conformal coverage checked OOD (Zaghouani's unvalidated proposal), (v) faithfulness-under-shortcut as secondary. Without (i)+(iii) it collapses to Category 1-by-parts. B+D pair and conformal-under-shift are the least occupied cells.

## 5. Component-search log (queries used)
D: "fake news deception detection explanation faithfulness stability cross-domain SHAP LIME"; "explanation faithfulness misinformation classifier comprehensiveness sufficiency deletion test"; "explanation stability paraphrase perturbation fake news SHAP LIME consistency domain shift".
E: "dataset leakage shortcuts fake news detection ISOT LIAR evaluation protocol artifacts"; "leakage audited fake news cross dataset evaluation publisher artifacts duplicates protocol".
F: "LLM generated deception fake news detection human vs AI deceptive language 2024 2025"; "adversarial manipulation fake news detector paraphrase style attack robustness 2024 2025"; "Roman Urdu Hindi code-mixed fake news deception detection low resource"; "Hindi English code-mixed Hinglish fake news detection dataset 2024 2025"; "efficient lightweight fake news detection DistilBERT TinyBERT quantization edge deployment".
Novelty 4/3/2 + alt terms: "cross-domain psycholinguistic fusion calibration selective abstention fake news deception"; "\"selective classification\" fake news detection reject option risk coverage"; "\"confidence-aware\" fake news detection calibrated uncertainty abstention"; "\"uncertainty-aware\" fake news misinformation detection conformal prediction abstain"; "\"risk-coverage\" misinformation fake news Pelrine selective prediction"; "\"psycholinguistic\" features calibration abstention deception detection LIWC"; "\"selective abstention\" psycholinguistic OR stylometric fake news OR deception"; "fake news calibration cross-domain ECE Brier temperature scaling domain shift"; "psycholinguistic stylistic features cross-domain fake news transfer generalization"; "H-FuseNet hybrid misinformation calibration cross-dataset abstention selective"; "\"AQFND\" OR \"Semantic Adaptive Fusion\" trust signals fake news confidence thresholding".
Citation chains: "Zaghouani Grounding Information Disorder NLP LREC 2026 conformal abstention references"; "\"Decision-Threshold Misalignment\" cross-domain fake news calibration 2026"; "Orlovskiy 2024 abstention deception fake news Kretschmar 2026 false positive threshold"; "\"Uncertainty Resolution in Misinformation Detection\" Orlovskiy EACL 2024"; "Kretschmar 2026 misinformation detection false positive rate threshold benchmark"; "Pelrine 2023 LIAR-New misinformation selective prediction abstention".
Closest hits per count: 4→none (CAWE-X/H-FuseNet 3/4 each); 3→H-FuseNet, HDLF, CAWE-X; 2→X-FRAME, Decision-Threshold, Pelrine, CAWE-X/R2VC; B+D→none.
