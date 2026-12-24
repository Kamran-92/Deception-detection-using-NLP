# Gap web-verification: deception / fake-news NLP detection, 2024-2026

Date of check: 2026-12-24. Method: `browser.search` (language_code=en) for each candidate, followed by `browser.open` on the strongest results. All URLs below are copied verbatim from search-result listings. Summaries are paraphrases. Venue quality is flagged where it matters: several 2026 hits are preprints or low-selectivity journals, so "someone published it" is not the same as "the field has settled it."

## Ranked verdict (most to least defensible as a research gap)

| Rank | Candidate | Verdict |
|---|---|---|
| 1 | (4) Calibration / uncertainty / abstention | **Open empirically.** Strong-venue work is mostly position/framework or adjacent (machine-generated-text false-positive control). Little rigorous selective-prediction work on text deception under domain shift. |
| 2 | (5) Explanation faithfulness | **Open in the specific form.** SHAP/LIME papers are crowded, but most report plausibility or visuals, not faithfulness under leakage/domain shift. |
| 3 | (3) Leakage-aware evaluation / artifacts | **Crowded as ISOT diagnosis in 2026, open as a general protocol.** Do not claim "ISOT leaks" as novelty; applying an audit protocol across deception datasets (incl. opinion spam, LIAR speaker effects) is still defensible. |
| 4 | (7) Low-resource / multilingual (Urdu/Hindi) | **Plain Urdu/Hindi classification is crowded; Roman/code-mixed, cross-lingual, leakage-aware, calibrated versions remain open.** |
| 5 | (1) Cross-domain generalization | **Crowded and unsolved.** Many 2025 methods; formal-news vs social-media gap persists. Needs a narrow angle, not "cross-domain" in general. |
| 6 | (6) LLM-generated deception / AI fake news | **Very crowded, resource-heavy.** Veracity-vs-machineness and unseen-generator angles remain, but competition is intense. |
| 7 | (2) Hybrid transformer + psycholinguistic/stylometric + RF/XGBoost | **Essentially solved as an architecture claim.** Repeatedly published 2025-2026; only useful as a component inside a stronger evaluation question. |

---

## 1. Cross-domain deception detection generalization

**Strongest recent papers found**

- **Cross-Domain Fake News Detection based on Dual-Granularity Adversarial Training** (FADED), 2025, COLING 2025. https://preview.aclanthology.org/dashboard/2025.coling-main.631.pdf
  - Paraphrase: entity-to-label associations flip across topic domains in MultiFC, so the authors do adversarial domain adaptation at both document and entity level and rebuild MultiFC into a more domain-discriminative split (New-MultiFC), reporting gains over prior cross-domain methods.
- **A Macro- and Micro-Hierarchical Transfer Learning Framework for Cross-Domain Fake News Detection** (MMHT), 2025, ACM Web Conference (WWW '25), arXiv version. https://arxiv.org/abs/2502.14403v2
  - Paraphrase: disentangles veracity-relevant from veracity-irrelevant content features in the source domain and transfers engagement structure via users shared across domains; reported to beat prior baselines on real-world datasets.
- **An exploration of features to improve the generalisability of fake news detection models**, 2025, accepted at Expert Systems with Applications (per arXiv comment). https://arxiv.org/abs/2502.20299v1
  - Paraphrase: training on publisher-labelled NELA 2020-21 and testing on manually labelled Facebook URLs, token models (TF-IDF/BERT) and an LLM transferred worse than stylistic features plus new social-monetisation features (ads, external links, social elements).
- **Decoding Disinformation: A Feature-Driven Explainable AI Approach to Multi-Domain Fake News Detection** (X-FRAME), 2025, Applied Sciences (MDPI). https://www.mdpi.com/2076-3417/15/17/9498
  - Paraphrase: XLM-RoBERTa fused with psycholinguistic/source/social features over eight pooled datasets (286,260 items) reached about 86% overall, but roughly 97% on formal news versus 72% on social-media content — i.e. pooling hides a large modality gap. Note: pooled training with a stratified split is weaker evidence of unseen-domain transfer than leave-one-dataset-out.

**What is solved / crowded:** adversarial domain adaptation, feature disentanglement, engagement transfer, and "stylistic features transfer better than tokens" are all published in 2025, including at COLING/WWW.

**What remains open:** transfer from formal articles to short social claims (and vice versa) is still poor; entity/topic shortcut behaviour; whether gains survive leakage-cleaned, leave-one-dataset-out evaluation with calibration reported. A generic "improve cross-domain generalization" proposal would be crowded; a narrow, leakage-aware transfer study (e.g. deception in reviews -> fake news, or formal -> social with abstention) is more defensible.

**Flag:** crowded, not solved.

## 2. Hybrid transformer + psycholinguistic/stylometric features + Random Forest/XGBoost

**Strongest recent papers found**

- **Decoding Disinformation... (X-FRAME)**, 2025, Applied Sciences. https://www.mdpi.com/2076-3417/15/17/9498
  - Paraphrase: transformer embeddings plus theory-driven framing/source/social features beat text-only and features-only baselines on a large pooled corpus, with LIME/permutation explanations.
- **Multi-domain text classification via linguistic and semantic feature integration**, 2025, Social Network Analysis and Mining (Springer). https://link.springer.com/article/10.1007/s13278-025-01551-7
  - Paraphrase: handcrafted linguistic features (LFTK) fused with BERT (or Doc2Vec) embeddings, classified with models including logistic regression and XGBoost, across fake-news, hate-speech (incl. Roman Urdu) and education datasets; BERT+linguistic fusion was consistently at or near the top (e.g. about 0.81 accuracy on FakeNewsNet).
- **A Hybrid Deep Learning Framework for Fake News Detection Using Transformer-Based Language Models and Linguistic Feature Engineering**, 2026, IJETAE (low-selectivity venue; treat numbers cautiously). http://www.ijetae.com/files/Volume16Issue5/IJETAE_0526_01.pdf
  - Paraphrase: RoBERTa cross-attended with 32 psycholinguistic features (lexical, syntactic, readability, LIWC-style affective, stylometric) reports about 99% on ISOT and about 90% zero-shot on a FakeNewsNet subset, with ablations per feature family. The ISOT number is exactly the kind of result candidate 3 undermines.
- Adjacent confirmation: **Click it or Leave it: Detecting and Spoiling Clickbait...**, arXiv 2026. https://arxiv.org/html/2602.18171v1
  - Paraphrase: transformer/LLM embeddings plus 15 explicit linguistic features into XGBoost beat fine-tuned RoBERTa and feature-only baselines on clickbait.

**What is solved / crowded:** the recipe itself. Transformer embedding + handcrafted psycholinguistic/stylometric vector + tree/linear head, with ablations and SHAP/LIME, is now a standard template across fake news, clickbait, AI-text and hate-speech papers.

**What remains open:** not the architecture, but whether the handcrafted features add anything once leakage is removed and evaluation is cross-dataset, calibrated, and faithfulness-tested. That is candidates 3-5, with the hybrid as a testbed.

**Flag: essentially solved/crowded as a standalone novelty claim. Do not pitch this as the contribution.**

## 3. Leakage-aware evaluation / dataset artifacts (ISOT, LIAR)

**Strongest recent papers found**

- **Diagnosing Source Confounds in Fake-News Benchmarks: Sufficiency, Mechanism, and Causation in the ISOT Case**, 2026, SSRN preprint (not peer-reviewed). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6904799
  - Paraphrase: a single wire-service token rule reproduces about 99.2% ISOT accuracy with no training; RoBERTa stays near-perfect after attribution-marker removal, transfers below majority baselines to LIAR and a COVID corpus, and token-injection flips out-of-distribution predictions — evidence the benchmark measures source recognition more than veracity.
- **A leakage-audited comparison of neural architectures for fake news detection: a cross-dataset evaluation**, 2026, Bulletin of Electrical Engineering and Informatics. https://beei.org/index.php/EEI/article/download/12782/5163
  - Paraphrase: across WELFake/LIAR/FakeNewsNet/COVID corpora, publisher artifacts inside article text (datelines, image credits) predict the label with very high purity, fake items duplicate far more often, and after mitigation seven architectures are statistically hard to separate, with TF-IDF logistic regression close to the best neural model and LIAR AUC only about 0.57-0.59.
- **Decision-Threshold Misalignment in Cross-Domain Fake News Detection: An Evaluation of Transformer Encoders**, 2026, Applied Sciences (MDPI). https://www.mdpi.com/2076-3417/16/21/11026
  - Paraphrase: after removing source-identifying terms and duplicates, cross-domain macro-F1 collapses in the worst direction while discrimination stays above chance; calibration error multiplies and models over-predict "fake," and threshold correction recovers much of the loss in one direction but almost none in the reverse.

**What is solved / crowded:** "ISOT is leaky / Reuters confound / subject-field and duplicate leakage" is now multiply documented, including in 2026 audits that go beyond the user's own EDA findings. Claiming discovery of ISOT artifacts would not survive review.

**What remains open:** a reusable, pre-registered audit protocol applied consistently across many deception corpora beyond ISOT — e.g. LIAR speaker/history leakage, FakeNewsNet publisher effects, Deceptive Opinion Spam hotel/domain splits, Fakeddit community effects — and measuring how model rankings, calibration and explanations change after each mitigation. Also open: leakage in newer Urdu/Hindi and LLM-generated corpora (candidates 6-7), where near-98% scores are reported without such audits.

**Flag:** crowded for ISOT alone; open as a cross-corpus measurement protocol.

## 4. Calibration / uncertainty / abstention in deception detection

**Strongest recent papers found**

- **Grounding Information Disorder in NLP: A Theoretical and Operational Framework**, 2026, Workshop on Information Disorder (InDor) @ LREC 2026. https://aclanthology.org/2026.indor-1.7.pdf
  - Paraphrase: a position/framework paper proposing epistemic-status, intentionality and harm dimensions, with conformal prediction for principled abstention, calibration analysis, disagreement modelling, harm-weighted metrics and human-uplift evaluation — explicitly without empirical validation, which it lists as future work.
- **CAWE-X: A Confidence-Aware Explainable Weighted Ensemble Framework for Misleading Online Content Detection with Calibrated Uncertainty**, 2026, International Journal of Artificial Intelligence and Machine Learning (low-selectivity venue). https://www.svedbergopen.com/index.php/ijaiml/article/download/2896/1818/6442
  - Paraphrase: calibrated TF-IDF ensemble (naive Bayes, logistic regression, linear SVM, random forest) on LIAR/FakeNewsNet with a "requires verification" abstention label; calibration roughly halved ECE and selective prediction raised macro-F1 at about 80% coverage, with cross-dataset degradation still present.
- Adjacent: **Reliably Bounding False Positives: A Zero-Shot Machine-Generated Text Detection Framework via Multiscaled Conformal Prediction**, ACL 2025 (secondary summary). https://en.papernotes.org/ACL2025/aigc_detection/reliably_bounding_false_positives_a_zero-shot_machine-generated_text_detection_f/
  - Paraphrase: conformal methods used to bound false-positive rate for AI-text detectors, with length-grouped quantiles — strong method, but for authorship detection, not veracity/deception classification.

**What is solved / crowded:** calibration methods themselves (temperature/Platt/isotonic, conformal prediction, selective prediction) are mature in general NLP, and at least one 2026 paper applies the full package to LIAR/FakeNewsNet, albeit in a weak venue.

**What remains open:** rigorous empirical work on deception/fake-news classifiers specifically: calibration and risk-coverage under cross-domain and leakage-cleaned shift (where candidate 3 shows calibration error multiplying), class-conditional and subgroup calibration, conformal abstention with coverage guarantees checked out-of-distribution, and whether abstention actually helps a fact-checker (human uplift) rather than just raising selective F1. The LREC 2026 framework explicitly leaves this empirical validation undone.

**Flag:** not solved; the most defensible gap of the seven, especially combined with candidate 3's evaluation protocol.

## 5. Explanation faithfulness for fake-news/deception classifiers

**Strongest recent papers found**

- **Misinformation Detection using Large Language Models with Explainability**, 2025, ACAI 2025 / arXiv. https://arxiv.org/abs/2510.18918v1
  - Paraphrase: fine-tuned RoBERTa/DistilBERT with LIME token rationales and SHAP global attributions on COVID fake news and GossipCop, claiming faithful local/global justifications at lower compute for DistilBERT. The abstract-level evidence is performance plus explanation presence, not a rigorous faithfulness benchmark.
- **Explainable multilingual and multimodal fake-news detection: toward robust and trustworthy AI for combating misinformation** (HEMT-Fake), 2025, Frontiers in Artificial Intelligence. https://pmc.ncbi.nlm.nih.gov/articles/PMC12727966/
  - Paraphrase: attention + SHAP + LIME at token/sentence/modality level; about 82% of explanations judged meaningful by humans. Human meaningfulness is plausibility, not faithfulness to the model's actual computation.
- **Detecting Misinformation on Social Media Using Transformer-Based Language Models and Explainable Artificial Intelligence**, 2025, Journal of Innovations in Social and Applied Sciences. https://jisasci.com/view_paper.php?id=12
  - Paraphrase: six-class LIAR transformer with a token-deletion faithfulness test (drop in predicted-class score after removing top-attributed tokens) and an explicit separation between explaining the classifier and verifying facts; largely a protocol/framework contribution.
- Adjacent: **Attribution Methods in NLP: Navigating a Fragmented Landscape**, ACL 2025 (secondary summary). https://en.papernotes.org/ACL2025/llm_nlp/attribution_methods_in_nlp_navigating_a_fragmented_landscape/
  - Paraphrase: unified comparison of attribution families across faithfulness (comprehensiveness/sufficiency), plausibility, robustness, cost and consistency, including fact-checking among tasks; SHAP slightly ahead on faithfulness but far costlier than gradient methods.

**What is solved / crowded:** "add SHAP/LIME and show word highlights" is saturated. General attribution evaluation (deletion, comprehensiveness/sufficiency) is established outside fake news.

**What remains open:** faithfulness specifically when the model is exploiting leakage/shortcuts — do explanations expose source tokens and publisher style, or rationalise them as content cues? Also: faithfulness vs plausibility divergence across domains/languages, stability of rationales under paraphrase, and whether faithful explanations change fact-checker decisions. A study that first induces/measures shortcut reliance (candidate 3) and then tests which explainers reveal it would be genuinely differentiated.

**Flag:** crowded at the SHAP/LIME-demo level; open at the faithfulness-under-shortcut level.

## 6. LLM-generated deception / AI-generated fake news detection

**Strongest recent papers found**

- **Adapting Fake News Detection to the Era of Large Language Models**, 2024, Findings of NAACL 2024. https://aclanthology.org/2024.findings-naacl.95.pdf
  - Paraphrase: with human/machine × real/fake subclasses, detectors trained only on human-written news still catch machine-generated fakes, but training mostly on machine fakes destroys human-fake detection; detectors are biased against machine text, so training should use a lower machine-generated ratio than expected at test time.
- **MMFakeBench: A Mixed-Source Multimodal Misinformation Detection Benchmark for LVLMs**, 2025, ICLR 2025. https://openreview.net/pdf/832023fb982dafc707dd5695440b0f2e05267d7b.pdf
  - Paraphrase: 11,000 text-image pairs across textual, visual and cross-modal forgery types (including GPT-generated rumours); existing detectors and 15 large vision-language models struggle zero-shot, and a tool-using agent baseline improves accuracy/generalisation.
- **Have LLMs Reopened the Pandora's Box of AI-Generated Fake News?**, 2024/2025, arXiv. https://arxiv.science/abs/2410.19250
  - Paraphrase: in a human-LLM co-creation competition (252 stories), LLMs beat humans at recognising real news but only matched them (about 60%) at recognising fake news, with mixed effects from images.
- **A Survey on LLM-Generated Text Detection: Necessity, Methods, and Future Directions**, 2025, Computational Linguistics (secondary summary). https://research.elamur.ai/free/en/papers/wu-2025-survey-llm-generated-text-detection/
  - Paraphrase: survey of watermarking, statistical, learned and human-assisted detectors, stressing failure under editing, generator/language shift, and mixed human-AI documents.

**What is solved / crowded:** benchmarks, surveys and detector families for AI-generated text/fake news are abundant at top venues (NAACL, ICLR, ACL, NeurIPS datasets track). "Detect LLM fake news with a transformer" is not a gap.

**What remains open:** separating veracity from machineness in mixed human-AI newsrooms; unseen-generator and paraphrase/editing robustness; human-AI co-authored deception; false-positive control with guarantees (links to candidate 4); low-resource-language LLM fakes (links to candidate 7). All are active, well-funded areas — feasible only with a narrow slice and existing datasets.

**Flag:** very crowded; not solved, but high competition and compute/data demands.

## 7. Low-resource / multilingual deception detection (Urdu/Hindi especially)

**Strongest recent papers found**

- **Benchmarking Hook and Bait Urdu news dataset for domain-agnostic and multilingual fake news detection using large language models**, 2025, Scientific Reports. https://pubmed.ncbi.nlm.nih.gov/40319160/
  - Paraphrase: 78,409-item Urdu corpus with LoRA-tuned LLaMA 2 reporting about 0.978 accuracy monolingually and 0.984 when combined with English ISOT. High scores on a new corpus plus ISOT should be read through candidate 3's leakage lens.
- **Verifying Urdu news authenticity using deep learning with concatenated BERT and GloVe embedding**, 2026, Scientific Reports. https://www.nature.com/articles/s41598-026-36771-0_reference.pdf
  - Paraphrase: 14,178 Urdu items; XLM-RoBERTa with concatenated embeddings reports F1 about 0.956, again in-distribution.
- **Multimodal misinformation detection across diverse languages using RAG and LLMs**, 2026, Journal of Intelligent Information Systems. https://link.springer.com/article/10.1007/s10844-026-01042-x
  - Paraphrase: introduces a native-script Urdu multimodal dataset (21,715 image-text pairs) and a retrieval-augmented vision-language framework evaluated zero-shot across Urdu, Chinese and English.
- **Explainable multilingual and multimodal fake-news detection... (HEMT-Fake)**, 2025, Frontiers in Artificial Intelligence. https://pmc.ncbi.nlm.nih.gov/articles/PMC12727966/
  - Paraphrase: 74,000 articles in Hindi, Gujarati, Marathi, Telugu and English with images; hybrid transformer reports macro-F1 gains over XLM-R/mBERT, larger in low-resource languages, plus paraphrase/AI-fake robustness tests.
- **IndicClaimBuster: A Multilingual Claim Verification Dataset**, 2025, IJCNLP-AACL 2025. https://aclanthology.org/2025.ijcnlp-long.133.pdf
  - Paraphrase: about 9,153 claims with evidence in English, Hindi, Bengali and Hindi-English code-mixed text; MuRIL/IndicBERTv2 lead for Indian languages, XLM-R for code-mix, in an evidence-retrieval + veracity pipeline.
- **Bhaasha, Bhaasa, Zaban: A Survey for Low-Resourced Languages in South Asia**, 2025, Findings of EMNLP 2025. https://pub-fad10fba280c45dba0823fd585acc08c.r2.dev/pdf/doi-10.18653-v1-2025.findings-emnlp.73.pdf?v=1789079570
  - Paraphrase: South Asian languages including Hindi/Urdu remain under-resourced in benchmarks and standardised evaluation despite large speaker populations, with code-mixing a persistent gap.

**What is solved / crowded:** "first/large Urdu (or Hindi) fake-news dataset + fine-tuned transformer/LLM + 95-98% accuracy" is now a repeated 2025-2026 pattern, including in Scientific Reports. Plain monolingual classification is crowded and its scores are suspect without leakage audits.

**What remains open:** Roman Urdu / Roman Hindi and code-mixed social text (as opposed to native-script news), cross-lingual transfer measured leakage-cleaned and leave-one-source-out, claim verification with evidence rather than headline classification, and calibration/abstention plus explanation faithfulness in these languages — i.e. candidates 4-5 transplanted to Urdu/Hindi, where the strong-venue empirical record is thin.

**Flag:** crowded in plain form; open in Roman/code-mixed + trustworthy-evaluation form.

---

## Bottom line for choosing a topic

- Do not build the contribution on candidate 2 (hybrid recipe), plain candidate 7 (Urdu/Hindi classifier), or "ISOT leaks" (candidate 3 narrow form) — all are demonstrably published, repeatedly, in 2024-2026.
- The defensible core is **trustworthy evaluation under shift**: leakage-aware protocol (3, general form) + calibration/abstention (4) + explanation faithfulness under shortcuts (5), tested cross-domain (1) and, if language scope is wanted, on Roman/code-mixed Urdu-Hindi (7 narrow form). Candidate 6 is best used as a test condition (LLM-generated fakes) inside that protocol rather than as the headline topic.
- Caveat: this is a web search of indexed literature, not a systematic review; absence above means "not found in these searches," and several 2026 items are preprints/low-selectivity venues whose claims should be verified before citing as settled.
