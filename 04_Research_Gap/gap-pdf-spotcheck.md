# Research-Gap PDF Spot-Check — Downloaded Papers

Checked 2026-12-24. Method: `pdftotext` (available at `/usr/bin/pdftotext`) extracted all 34 PDFs in `~/workspace/deception-detection/papers/`; none was corrupt or unextractable (3,830–46,174 words each). Focus papers (2024–2026 plus hybrid/cross-domain papers) were read at abstract, methods, results/discussion, limitations, future-work and conclusion sections. Page numbers below are PDF pages. Claims are paraphrased; only very short phrases are quoted.

## Missing PDFs (cannot verify — do not cite as read)

Per the manifest and the folder listing, these named papers are **not** in `papers/`:

- **Hansrajh et al. 2021** (blending ensemble) — open access but Hindawi/Wiley download blocked (403).
- **Madani et al. 2022** (deep learning + statistical descriptors) — open access but Wiley download blocked (403).
- **Yoshida & Zhang** (faithful explanation generation, NLPIR 2024 per DBLP) — no open-access PDF found; presumed ACM paywalled.
- **Vu-Minh et al. 2025** (evidence-augmented LLMs) — open access on AISeL but download bot-blocked (403).

Any gap claim resting on these four is unverified from full text until they are fetched manually/via browser.

## Verdicts on the four gap claims

### 1. Cross-domain generalization failure — **VERIFIED, strongly and repeatedly**

- **Panda & Levitan 2022** (5 deception domains: fake news, open-domain, cross-cultural, deceptive opinion spam, LIAR-binary): abstract (p.1) reports a large within- vs across-domain performance gap; §4 (p.10) says performance drops sharply on a new domain; conclusion §9 (p.25) adds that combining all domains for training generally did *worse* than the single best source domain. Zero-shot cross-domain accuracies in their tables are frequently near 0.50.
- **Iceland 2023** (ISOT/LIAR/Kaggle/FakeNewsNet/COVID-19 titles/statements): transformers win in-distribution but traditional ML generalizes better out-of-sample, and no single model dominates (§4.2, p.5; conclusion, pp.7–8). Paraphrase of p.8: even same-domain (politics) out-of-sample evaluation can leave a transformer near random guessing; traditional models also sometimes fall to weak classifiers barely above chance. Limitations (p.8): titles/statements only, binary labels, models under 1B parameters.
- **Hasan et al. 2025** (LIAR only, 9 classical models): this is a *within-dataset* generalization gap, not cross-domain — tree ensembles reach >99% training accuracy but ~25% test accuracy on 6-way LIAR, weighted F1 ceiling ≈0.32 (binary ≈0.64); SMOTE does not help, which they interpret as semantic overlap/shortcut learning rather than class imbalance (pp.2, 9–10, §5–6). Useful supporting evidence, but do not cite it as cross-domain evidence.
- **Liu et al. 2024 (TELLER)** runs explicit cross-domain experiments (Constraint/PolitiFact/GossipCop transfers, Table 3, p.8) precisely because generalizability is an open problem; gains are uneven (one transfer cell is negative).
- **Obunadike et al. 2025** (13 domain datasets, CNN): conclusion (p.8) says domain characteristics strongly affect accuracy/generalizability and domain-specific training data helps within-domain — consistent with, but weaker than, Panda/Iceland (no clean train-on-A/test-on-B matrix reported in the conclusion).
- **Tsai 2023** is a partial counterpoint: NER-SA stylometric model claims cross-domain gains across six FakeNewsAMT domains (leave-one-domain-out, §4.3, p.11), so "all models fail cross-domain" would be an overclaim. Note its cross-domain test is within one dataset's topic domains, not across deception types.
- **Shahriar et al. 2021** (BERT/SBERT/Char-CNN holistic ensemble) claims domain-independent/new-event (COVID-19) performance, but its own error analysis (p.7) finds political-name bias (e.g. elevated false-positive rates for political names) and context-dependence; future work (p.8) explicitly leaves psycholinguistic traits (fear, greed, persuasion) unquantified.

### 2. Leakage — **VERIFIED as a named concern in 2 papers; mostly absent elsewhere**

- **Liu et al. 2024 (TELLER), Appendix B.2 (p.18)**: dedicated data-leakage/contamination analysis — defines leakage as LLM pretraining/finetuning data containing test splits, checks dataset cards, runs a sharded rank comparison test on Llama2-7B (all p > 0.05), and concedes such tests have confounders and that GPT-series leakage was not analysed. This is pretraining contamination, not split leakage.
- **Farhangian et al. 2025 (DRES), Limitations §7 (p.9)**: acknowledges possible training-data contamination/memorization for LLaMA3/Mistral representations because the benchmarks predate those models.
- No other focus paper uses the term "leakage" (full-text search across all 34). In particular, the high-accuracy 2024 papers do not discuss it: **Shalini et al. 2024** reports 99.10% RNN-LSTM accuracy on LIAR (conclusion §5) with no leakage/duplicate discussion, and **Al-obaidi & Çağlıkantar 2024** reports 98–99%+ accuracies on ISOT/LIAR-derived sets (results §4.5, conclusion §5, p.15) likewise without a leakage analysis. Combined with the starter EDA (ISOT `subject` field near-perfectly separates classes; 25.7% duplicate fake texts; LIAR train/test statement overlap), split/feature leakage is a defensible gap — but cite the EDA + these omissions, not a claim that the papers themselves admit split leakage.

### 3. Explanation faithfulness — **VERIFIED as an acknowledged problem; no paper in the set solves/measures it for its own detector**

- **Liu et al. 2024 (TELLER), §2.2 (p.3)**: paraphrase — chain-of-thought explanations from generative LLMs may be unreliable because of hallucination and misalignment; feature-importance explanations remain opaque. Their answer is rule-based (DNF) decisions, not a faithfulness metric.
- **Huang et al. 2024 (FakeGPT)**: derives nine explanation features from ChatGPT explanations and uses reason-aware prompts, but Limitations (p.9) concede only ChatGPT was evaluated, evaluation was ~5,200 samples, and because LLMs are black-box it is hard to establish *why* reason-aware prompts help. No faithfulness test of the explanations themselves.
- **Miah et al. 2025**: post-hoc reasoning generation often matched direct label prediction and *lowered* performance on RLTD across models (§5.2, p.7); conclusion (p.9) says reasoning did not consistently improve accuracy. Limitations (p.10): English only, human deception only, limited controlled datasets, ethics/privacy concerns.
- **Aspromonte & Loreggia 2025**: explanations are evidence-linked LLM justifications assessed on examples; they acknowledge retrieved-evidence inconsistencies are left to the LLM to resolve, with deeper analysis deferred to future work (§3, p.3; conclusions §7, p.8). No faithfulness metric.
- **Xu et al. 2026 (LH-Deception), Appendix A.6 (p.25)**: black-box auditing cannot detect unfaithful reasoning (honest internal CoT, deceptively altered answer); white-box faithfulness auditing is future work. (About LLM agents, not a text classifier.)
- Yoshida's faithful-explanation paper would be the most on-point source but is **missing** (see above) — do not cite its findings from the title alone.

### 4. Calibration / uncertainty absence — **VERIFIED as an absence, with two partial exceptions**

Full-text search of all 34 PDFs: "calibrat*" appears only in Kretschmar et al. 2026 and Xu et al. 2026, neither as detector probability calibration (no ECE/Brier/reliability analysis anywhere in the set).

- **Kretschmar et al. 2026 (Liars' Bench)**: calibrates each detector's *decision threshold* to ≤1% false-positive rate on benign Alpaca controls (§5.1, p.7) — threshold/FPR control, not calibrated probabilities. Limitations (Appendix B, p.17): their lying definition measures belief in neutral contexts, so a detector could flag genuine mistakes.
- **Orlovskiy et al. 2024** is the uncertainty exception: GPT-4 may abstain ("uncertain") and category-based questions to the user improved uncertainty resolution (~36% over baseline) and macro-F1 on LIAR-New (§5, p.4; conclusion §6, p.4). But this is abstention + information-seeking, not calibrated confidence scores, and it depends on a user answering questions.
- **Vergho et al. 2024** shows why uncalibrated LLM scores are risky: GPT-3.5 performance varies wildly with prompt wording/version (abstract/introduction, p.1; results Table 1), so conclusions can reflect prompt idiosyncrasies rather than model ability; study is zero-shot only (future work, p.5). No calibration analysis.
- **Abdulhai et al. 2026**, Limitations A.1 (p.17): deception annotation is subjective/noisy (20 annotators), metrics may miss manipulative framing/strategic ambiguity. No calibration.

So "detectors in this literature report accuracy/F1 without calibrated probabilities or uncertainty estimates (except abstention/threshold-FPR work)" is supportable from the downloaded set.

## Does any paper already do transformer + Random Forest/XGBoost + psycholinguistic/stylometric features with cross-domain evaluation?

**No — not in the 34 downloaded PDFs.** The closest three each miss at least one ingredient:

1. **Salminen et al. 2025** (closest on features): LIWC psycholinguistics, XGBoost, and BERT/RoBERTa/XLNet all appear — but as **separate** models, not a fused hybrid. LIWC → logistic regression (best 67.5% accuracy, p.9; authors say LIWC alone is insufficient and its significant markers partly contradict prior studies, discussion pp.11–13); TF-IDF → SVM/XGBoost/MLP (63–65%); transformers separately (81–83%). Evaluation is within one self-collected review dataset (5-fold CV; per-category F1 breakdown), **not cross-domain**. Limitations/future work (p.14) explicitly propose integrating psycholinguistic features with transformer/hybrid/ensemble models as future research — direct support that the fused version is an open gap. Other stated limitations: English only, human-written fakes only, transformer compute cost.
2. **Farhangian et al. 2025 (DRES)** (closest on architecture): dynamic selection over 14 representations (incl. BERT/RoBERTa/XLNet/LLaMA3/Mistral) × 10 classifiers (incl. Random Forest, XGBoost) with stacked/dynamic ensemble selection (§4, pp.5–6). But psycholinguistic/stylometric features appear only in related work, not as model inputs; evaluation is 5-fold CV **within** each of LIAR/COVID/GM, not train-on-one-domain/test-on-another. Limitations §7 (p.9): English only, no LLM-generated misinformation test, single representation selected per instance (multi-representation fusion = future work), contamination caveat.
3. **Tsai 2023 / Shahriar et al. 2021** (closest on cross-domain + style): Tsai does stylometric/NER cross-domain evaluation but with a mathematical NER-SA model vs SVM/NB/CNN/LSTM baselines — no transformer+tree fusion. Shahriar ensembles BERT/SBERT/Char-CNN across domains but has no RF/XGBoost and explicitly leaves psycholinguistic quantification to future work (p.8).

Caveat: Madani et al. 2022 (deep learning + statistical descriptors) and Hansrajh et al. 2021 (blending ensemble) are exactly the kind of papers that could weaken this novelty claim, and both PDFs are missing. The claim should be phrased as "none of the 34 downloaded papers…" until those two are read.

## Other 2024–2026 spot-checks (brief)

- **Thakar & Bhatt 2024**: fine-tuned RoBERTa on LIAR, claims state-of-the-art vs traditional ML (conclusion §6); single-dataset, no cross-domain, leakage, calibration or faithfulness analysis found.
- **Li et al. 2024**: multi-class fake news with class-weight/SMOTE handling; frames imbalance as the limitation; no cross-domain/calibration analysis found.
- **Al-obaidi 2024 / Shalini 2024**: very high in-distribution accuracies (98–99%+) with generic conclusions; treat as examples of the in-distribution reporting pattern Iceland/Panda warn about, not as reliable performance evidence (see leakage note above).
- **2026 LLM-deception papers** (Abdulhai, Kretschmar, Xu) study detecting/reducing deception *by* LLMs, not hybrid text classification; useful for faithfulness/uncertainty framing only.

## Bottom line for gap analysis

- Safe to claim (verified in full text): cross-domain failure (Panda, Iceland); explanation faithfulness acknowledged but unmeasured (TELLER, FakeGPT, Miah); calibration essentially absent except abstention (Orlovskiy) and FPR-thresholding (Kretschmar); leakage discussed only as LLM pretraining contamination (TELLER, DRES), while split/feature leakage is an omission corroborated by the starter EDA.
- Safe with scoping: no downloaded paper fuses transformer + RF/XGBoost + psycholinguistic/stylometric features under cross-domain evaluation; Salminen 2025 itself names that integration as future work.
- Not yet safe: any claim about Hansrajh, Madani, Yoshida or Vu-Minh content — PDFs missing, fetch before citing.
