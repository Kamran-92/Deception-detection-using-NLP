# Research-Gap Mining of the Literature Spreadsheet

**Source:** `~/workspace/deception-detection/Literature_Details.xls` — 47 papers, 2021–2026, plus a datasets-EDA section.
**Method:** Every row's Limitation and Future Work cell was extracted and paraphrased (Appendix A). Limitations were then coded into clusters; a paper can appear in several clusters, so cluster counts sum to more than 47. Counts below are of *stated limitations only* — a gap that appears only as future work is not counted as a limitation, and this distinction matters (see §5). Author names are reproduced as spelled in the sheet, including its inconsistencies, which are flagged in §6.

**Coverage of the sheet itself**

| Period | Papers | With a Limitation cell | With a Future Work cell |
|---|---:|---:|---:|
| 2021 | 8 | 8 | 8 |
| 2022 | 9 | 8 | 4 |
| 2023 | 8 | 7 | 5 |
| 2024 | 9 | 9 | 9 |
| 2025 | 9 | 9 | 9 |
| 2026 | 4 | 4 | 4 |
| **Total** | **47** | **45** | **39** |

Two rows (Fatema Al Mukhaini 2022; Chih-Ming Tsai 2023) have blank Purpose, Result, Limitation and Future Work cells. Six further rows state limitations but leave Future Work blank (Deepjyoti Choudhury 2022; Shubha Mishra 2022; Meenu Gupta 2022; Subhadarshi Panda 2022; Hao Yu 2023; Mohammad Hadi Goldan 2023). Cluster percentages use the 45 papers that state a limitation as the denominator.

---

## 1. Headline findings

1. **The field's own self-diagnosis is dominated by data and transfer, not model architecture.** Dataset scale/quality/bias (17 papers) and cross-domain generalisation failure (13) are the two largest clusters, and they persist unchanged into 2025–2026 (5 of 13 recent papers each).
2. **Bigger models did not close the gap the early papers named.** The 2021–2023 future-work wish list — transformers, ensembles, hybrids, LLMs, retrieval/search, explanations — was largely *attempted* by 2024–2026 papers in this list, yet the same papers still report source-dependent performance, prompt sensitivity, black-box behaviour and accuracy ceilings on LIAR-style short political claims.
3. **Several famous gaps are under-stated as limitations and appear mainly as future work**: external evidence/retrieval (only 4 explicit limitations, but proposed as future work repeatedly from 2023 on), multimodal input (5 explicit), and explainability (9 explicit, still proposed in 2025). Reading only the Limitation column would understate them.
4. **Train/test leakage and artefact learning are almost never named.** Only Hao Yu 2023 mentions potential data leakage (in the context of closed LLMs). Yet the sheet's own results — ~99% on ISOT/FakeNewsNet versus ~50% out-of-sample in Matthew Iceland 2023 — are exactly the signature of source/artefact leakage. This is the single biggest blind spot in the sheet's limitation cells.
5. **The 2026 papers change the subject.** Three of the four 2026 entries study deception *by* LLMs (dialogue deception, lie-detection benchmarks, long-horizon agentic deception) rather than detection of human fake news. Their limitations (synthetic AI-to-AI data, LLM-judge bias, belief-transfer uncertainty, language-only scope) are a new gap family, not a continuation of the fake-news clusters — so the apparent disappearance of short-text and imbalance complaints in 2026 reflects topic drift, not solutions.
6. **The sheet cannot support meta-analysis as it stands.** It has no titles, venues or DOIs; binary and six-class LIAR results are mixed without labelling; several accuracy figures are implausible or mis-scaled; and the EDA section contains copied rows and many blank cells (§6).

---

## 2. Limitation clusters (all 47 papers)

Counts are papers stating the limitation; a paper may be in multiple clusters.

| # | Cluster | n / 45 | % | Papers (author–year as in sheet) |
|---|---|---:|---:|---|
| 1 | **Dataset scale, quality, bias, inconsistency** — too little real data, biased/incomplete/noisy/inconsistent data, dependence on dataset quality, synthetic-noise from resampling, possible contamination | 17 | 38% | Mark Mifsud 2021; Sadat Shahriar 2021; Mohammad Hadi Goldani 2021; Nida Aslam 2021; Arvin Hansrajh 2021; Meenu Gupta 2022; Subhadarshi Panda 2022; Mirmorsal Madani 2022; Cheng Xu 2023; Hao Yu 2023; Chih-Yuan Li 2024; Yue Huang 2024; An Vu-Minh 2025; Marco Aspromonte 2025; Georgina N 2025; Roshni Rajendra Salve 2025; Anonymous authors 2026 |
| 2 | **Cross-domain / generalisation failure** — poor transfer across domains, sources, time or controlled-to-real settings; multi-source training hurting; performance varying by data source | 13 | 29% | S Sweta Reddy 2022; Deepjyoti Choudhury 2022; Shubha Mishra 2022; Subhadarshi Panda 2022; Hao Yu 2023; Saja A. Al-obaidi 2024; Hemang Thakar 2024; Yury Orlovskiy 2024; Joni Salminen 2025; Georgina N 2025; Roshni Rajendra Salve 2025; Md Messal Monem Miah 2025; Anonymous authors 2026 |
| 3 | **Computational / resource / hardware cost** — training or inference cost, resource constraints, hardware limits | 11 | 24% | Deepjyoti Choudhury 2022; Shubha Mishra 2022; Meenu Gupta 2022; Mars Gokturk Buchholz 2023; Hao Yu 2023; Mohammad Hadi Goldan 2023; Anil Kumari Shalini 2024; Tyler Vergho 2024; Joni Salminen 2025; Georgina N 2025; Md Messal Monem Miah 2025 |
| 4 | **Evaluation methodology** — single-dataset validation, static evaluation, accuracy-only reporting, binary-only framing, untested model range, biased LLM judges, method choices that discard complementary signals | 10 | 22% | Xishuang Dong 2022; Chenxi Whitehouse 2023; Matthew Iceland 2023; Tyler Vergho 2024; Yue Huang 2024; Yury Orlovskiy 2024; An Vu-Minh 2025; Faramarz Farhangian 2025; Anonymous authors 2026; Kieron Kretschmar 2026 |
| 5 | **Performance ceiling / low absolute accuracy** — bigger models not much better, LIAR accuracy stuck around 40–66%, small models too weak for the reasoning required, explanations below expert level | 9 | 20% | Mark Mifsud 2021; Z Khanam 2021; Azka Kishwar 2021; Cheng Xu 2023; Mohammad Hadi Goldan 2023; Tyler Vergho 2024; Hemang Thakar 2024; Hui Liu 2024; KO YOSHIDA 2025 |
| 6 | **Explainability, localisation and semantic understanding** — cannot locate the deceptive span, weak explanation quality/faithfulness, black-box decisions, no real semantic or factual understanding, shallow contextual grasp | 9 | 20% | Sadat Shahriar 2021; Lorenzo Jaime Yu Flores 2022; Singamsetty Sandeep 2023; Chenxi Whitehouse 2023; Hao Yu 2023; Yue Huang 2024; S Mahmudul Hasan 2024; KO YOSHIDA 2025; K. Muthulakshmi 2025 |
| 7 | **Short text / limited context** — short statements hard to classify, truncation information loss, title-only input, input-length limits | 7 | 16% | Sadat Shahriar 2021; Santiago Alonso-Bartolome 2021; Azka Kishwar 2021; Mirmorsal Madani 2022; Cheng Xu 2023; Matthew Iceland 2023; Yue Huang 2024 |
| 8 | **Narrow scope: domain, language, population or task** — political statements only, English only, human deception only, few dialogue tasks, language-only agents | 7 | 16% | S Sweta Reddy 2022; Hemang Thakar 2024; Yury Orlovskiy 2024; Joni Salminen 2025; Md Messal Monem Miah 2025; Anonymous authors 2026; Yang Xu 2026 |
| 9 | **LLM-specific problems** — closed-model cost and opacity, no weight access, prompt sensitivity, hallucination, outdated internal knowledge, dependence on the LLM, only medium open models tested | 7 | 16% | Mars Gokturk Buchholz 2023; Hao Yu 2023; Tyler Vergho 2024; Yue Huang 2024; Hui Liu 2024; Marco Aspromonte 2025; Kieron Kretschmar 2026 |
| 10 | **Adversarial / synthetic / AI-generated deception** — vulnerability to attacks, failure under negation or political reversal, AI-generated content excluded or untested, cue extraction degrading in poor conditions | 6 | 13% | Mark Mifsud 2021; Lorenzo Jaime Yu Flores 2022; Joni Salminen 2025; Md Messal Monem Miah 2025; Faramarz Farhangian 2025; Laslo Dinges 2026 |
| 11 | **Theory of deception is incomplete** — problem possibly ill-posed, psychology of deception not understood, no cue reliably indicates lying, uncertainty about whether model beliefs transfer | 5 | 11% | Mark Mifsud 2021; Sadat Shahriar 2021; S Mahmudul Hasan 2024; Laslo Dinges 2026; Kieron Kretschmar 2026 |
| 12 | **Multimodal absence / single-modality input** — text-only or language-only analysis, no image/video/audio/social signal | 5 | 11% | Matthew Iceland 2023; Yue Huang 2024; Hemang Thakar 2024; S Mahmudul Hasan 2024; Yang Xu 2026 |
| 13 | **Class imbalance and its remedies** — imbalanced labels; SMOTE/undersampling introducing synthetic noise or discarding majority-class information | 4 | 9% | Santiago Alonso-Bartolome 2021; Deepjyoti Choudhury 2022; Mirmorsal Madani 2022; Chih-Yuan Li 2024 |
| 14 | **No external evidence / knowledge / retrieval** — text-only classification with no fact-checking sources, outdated knowledge base, no retrieval to refresh stale knowledge | 4 | 9% | Mars Gokturk Buchholz 2023; Chenxi Whitehouse 2023; Hemang Thakar 2024; S Mahmudul Hasan 2024 |

### Reading the clusters

- **Clusters 1 + 2 + 8 are one underlying complaint in three phrasings** (data are small/biased/narrow → models do not transfer). Together they touch 26 distinct papers — a majority of the sheet. Any thesis gap statement built from this literature should treat "generalisation under dataset shift" as the central open problem, because the literature itself keeps re-deriving it: Panda 2022 shows multi-source training can *reduce* performance; Iceland 2023 shows deep models falling to roughly chance out-of-sample while simpler models degrade more gracefully; Al-obaidi 2024 and Georgina N 2025 show the same architecture swinging from >99% to ~53–68% depending only on the data source.
- **Cluster 5 (ceiling) is LIAR-specific.** Almost every "low accuracy" complaint is a LIAR complaint, while the same papers report 93–99% on ISOT/FakeNewsNet/Kaggle-style corpora. The sheet never separates "the task is hard" from "the labels are noisy / the claim is under-specified without evidence" — Mifsud 2021's "ill-posed" remark and Hasan 2024's "cannot understand factual correctness from text alone" are the only cells that gesture at the second explanation.
- **Cluster 3 (cost) never goes away but changes owner**: genetic algorithms and BiLSTMs in 2022, GPT-3/closed LLMs in 2023, RNN-LSTM and GPT-4 in 2024, transformers/multimodal LLMs/hardware in 2025. Cost is a permanent constraint that migrates to whichever model class is current, so it is weak as a standalone research gap unless paired with an efficiency method (as Farhangian 2025 attempts with representation pruning as future work).
- **Cluster 13 (imbalance) is surprisingly small** given the EDA section labels most datasets imbalanced. Only four papers name it as a limitation, and Li 2024 is the only one to note that the standard remedies (SMOTE, undersampling) create their own problems. There is room here for a careful treatment, but the literature in this sheet does not treat imbalance as a first-order gap.
- **Cluster 14 is the most under-counted relative to its importance.** Only four papers state "no external evidence" as a limitation, yet retrieval/evidence/knowledge integration is proposed as future work by Buchholz 2023, Whitehouse 2023, Huang 2024, Thakar 2024, Hasan 2024, Orlovskiy 2024, Liu 2024, Vu-Minh 2025 and Aspromonte 2025 (who builds it). The gap is real in the authors' minds; they just file it under Future Work.

---

## 3. How the gaps move over time

| Cluster | 2021 (8) | 2022 (9) | 2023 (8) | 2024 (9) | 2025 (9) | 2026 (4) |
|---|---:|---:|---:|---:|---:|---:|
| Dataset scale/quality/bias | 5 | 3 | 2 | 2 | 4 | 1 |
| Generalisation | 0 | 4 | 1 | 3 | 4 | 1 |
| Cost | 0 | 3 | 3 | 2 | 3 | 0 |
| Evaluation methodology | 0 | 1 | 2 | 3 | 2 | 2 |
| Performance ceiling | 3 | 0 | 2 | 3 | 1 | 0 |
| Explainability/semantics | 1 | 1 | 3 | 1 | 2 | 0 |
| Short text | 3 | 1 | 2 | 1 | 0 | 0 |
| Narrow scope | 0 | 1 | 0 | 2 | 2 | 2 |
| LLM-specific | 0 | 0 | 2 | 3 | 1 | 1 |
| Adversarial/AI-generated | 1 | 1 | 0 | 0 | 3 | 1 |
| Theory incomplete | 2 | 0 | 0 | 1 | 0 | 2 |
| Multimodal absence | 0 | 0 | 1 | 3 | 0 | 1 |
| Class imbalance | 1 | 2 | 0 | 1 | 0 | 0 |
| No external evidence | 0 | 0 | 2 | 2 | 0 | 0 |

Patterns worth citing:

- **2021 is a dataset-and-short-text year** (5 of 8 papers blame data; 3 blame short statements). Nobody yet complains about generalisation in those words — that vocabulary arrives in 2022 (Reddy, Choudhury, Mishra, Panda) once cross-domain experiments exist.
- **LLM-specific complaints begin exactly when LLMs enter the sheet** (Buchholz and Hao Yu, 2023) and peak in 2024. They do not replace the older clusters; they stack on top of them.
- **Adversarial/AI-generated deception resurfaces in 2025** (Salminen, Miah, Farhangian) after a two-year silence — now framed as "AI-generated content was excluded/untested" rather than Flores 2022's negation/reversal attacks. The threat model changed; the unpreparedness did not.
- **Short-text and imbalance complaints vanish after 2024**, but nothing in the 2025–2026 rows shows them being solved — the 2025 papers still use LIAR and still report modest accuracy, and the 2026 papers mostly study a different problem (LLM deception). Absence from the Limitation column here is drift, not closure.
- **Evaluation methodology is the steadiest riser** (0 → 1 → 2 → 3 → 2 → 2, i.e. half of all 2026 papers). The field is increasingly aware that its measurements — single dataset, accuracy only, static splits, LLM judges — are part of the problem.

---

## 4. Early future work (2021–2023): addressed by later papers in the list?

Verdicts are based only on what the later rows in this sheet report — "addressed" means a 2024–2026 paper in the list actually does the thing, not that the problem is solved in the wider literature.

| Future-work item (early papers) | Later papers in list that take it up | Verdict |
|---|---|---|
| Better/larger/more real datasets; broader dataset coverage (Mifsud 2021; Aslam 2021; Kishwar 2021; Hansrajh 2021; Reddy 2022; Flores 2022; Sandeep 2023) | Combined/custom corpora (Al-obaidi 2024), 13-dataset comparison (Georgina N 2025), new GAME dataset (Dinges 2026), LIARS' BENCH (Kretschmar 2026), synthetic long-horizon benchmark (Yang Xu 2026) | **Partially addressed.** Breadth and new benchmarks arrived; dataset quality/bias is still the #1 limitation in 2025, so "better data" as such is not delivered. |
| More advanced models / architectures / ensembles (Mifsud 2021; Khanam 2021; Alonso-Bartolome 2021; Kishwar 2021; Hansrajh 2021; Flores 2022; Iceland 2023) | Hybrid CNN-LSTM/GRU (Al-obaidi 2024), RoBERTa/MegatronBERT (Thakar 2024), TELLER framework (Liu 2024), dynamic representation selection (Farhangian 2025), LLM ensembles/search hybrids (Aspromonte 2025) | **Addressed as activity, not as outcome.** The models were built; LIAR-style accuracy and transfer remain limited in the same rows. |
| Handle long text; handle short and long together (Shahriar 2021; Goldan 2023 hybrid design) | Long-context small LLMs (Aspromonte 2025); multimodal long inputs (Miah 2025) | **Partially.** Input-length limits are still a stated limitation in Huang 2024; no later row claims the length problem closed. |
| Locate the exact deceptive part; explain predictions (Shahriar 2021; Whitehouse 2023) | Reason-aware prompting (Huang 2024), explain-then-score (Vergho 2024), explanation-generating model (Yoshida 2025), explainability as a design goal (Aspromonte 2025) | **Partially.** Explanations are now generated, but Yoshida 2025 reports them below expert quality and Thakar 2024 / Vu-Minh 2025 still list interpretability/explanations as future work. Faithfulness is essentially unmeasured except Yoshida's sensitivity analysis. |
| Reduce bias; study the psychology of deception (Shahriar 2021) | Psycholinguistic features (Salminen 2025), facial/vocal cue analysis (Dinges 2026), deception taxonomy/belief work (Kretschmar 2026) | **Partially.** Psychology entered as features; bias reappears as LLM-judge bias in Anonymous 2026. No row reports bias reduced. |
| Integrate metadata / speaker and social context (Goldani 2021; Madani 2022 feature extraction) | Missing-context question generation (Orlovskiy 2024); speaker history and social context still future work (Hasan 2024; Huang 2024) | **Mostly not addressed.** Context is handled by asking the user (Orlovskiy) rather than modelling metadata/social signals; the rest remains on wish lists. |
| Adversarial robustness (Mifsud 2021 vulnerability; Flores 2022 stronger attacks, robust detectors) | ChatGPT-generated fake news studied as a threat (Huang 2024); robustness to LLM-generated misinformation still untested (Farhangian 2025) | **Not addressed.** The attack surface grew (LLM generation) faster than defences; 2025 papers explicitly exclude or fail to test AI-generated deception. |
| Add propagation information; use transformers (Dong 2022) | Transformers/LLMs are the default in nearly every 2024–2026 row; propagation/social structure appears in no later row's technique cell | **Split verdict.** Transformers: fully addressed. Propagation: not evidenced anywhere later in the sheet. |
| Handwritten vs AI-generated text; linguistics collaboration (Madani 2022) | Psycholinguistics (Salminen 2025); AI-generated deception detection proposed as future work (Miah 2025), excluded (Salminen 2025), untested (Farhangian 2025) | **Partially / mostly open.** The linguistics half arrived; the AI-generated half is the clearest still-open item inherited from 2022. |
| Retrieval-augmented generation; few-shot learning (Buchholz 2023) | Search-engine + LLM integration (Aspromonte 2025); evidence given to models (Vu-Minh 2025); web retrieval and external tools still future work (Orlovskiy 2024; Liu 2024); few-shot conditions (Miah 2025) | **Partially addressed.** Retrieval/search hybrids exist by 2025, but Aspromonte reports information inconsistencies and LLM dependence, and two 2024 papers still list retrieval as future work. |
| Dynamic knowledge updating; better evaluation; robust models (Whitehouse 2023) | Out-of-sample and AI-generated test sets (Iceland 2023 itself), generalisation-gap metrics (Hasan 2024), benchmark with Recall@1%FPR (Kretschmar 2026) | **Partially.** Evaluation improved on paper; static, single-dataset, accuracy-only evaluation is still being complained about in 2025–2026. |
| Alternative fuzzy methods (Xu 2023) | Fuzzy logic / fuzzy+deep hybrid listed among many models (Muthulakshmi 2025), with no fuzzy-specific result reported | **Not evidenced.** Mentioned, not demonstrated. |
| Continual learning; real-time deployment (Iceland 2023; Shalini 2024 aim) | Real-time/continuous learning and scalable deployment still future work (Muthulakshmi 2025; Salve 2025) | **Not addressed** within the list. |
| Reinforcement learning for half-truth rewriting (Sandeep 2023) | RL fine-tuning transfer still a future-work question (Anonymous 2026) | **Not addressed** within the list. |
| Cheaper, transparent alternatives to closed LLMs (Hao Yu 2023, stated as limitation) | Open-model comparisons (Vergho 2024; Aspromonte 2025) | **Partially.** Open models are benchmarked but still lag GPT-4-class systems on complex tasks and cost remains a 2025 limitation. |

**Summary of §4:** Of the early wish list, only "use transformers" and "build more advanced/ensemble models" were fully taken up, and neither closed the underlying accuracy/transfer problem. Retrieval, explanations, psychology-informed features and new benchmarks were partially taken up. Adversarial/AI-generated robustness, propagation/social context, continual learning, real-time deployment and RL approaches show no completed follow-through inside this list.

---

## 5. Still open in 2025–2026 papers

Thirteen papers (9 from 2025, 4 from 2026) state limitations. Cluster counts within this recent subset:

| Cluster | 2025–2026 n / 13 | Who states it |
|---|---:|---|
| Dataset scale/quality/bias | 5 | Vu-Minh 2025; Aspromonte 2025; Georgina N 2025; Salve 2025; Anonymous 2026 |
| Generalisation / controlled-to-real transfer | 5 | Salminen 2025; Georgina N 2025; Salve 2025; Miah 2025; Anonymous 2026 |
| Evaluation methodology | 4 | Vu-Minh 2025 (accuracy only); Farhangian 2025 (single representation); Anonymous 2026 (LLM-judge bias, synthetic dialogues); Kretschmar 2026 (only medium open models) |
| Narrow scope (language/domain/population/task) | 4 | Salminen 2025 (English only); Miah 2025 (human deception only); Anonymous 2026 (few tasks); Yang Xu 2026 (language only, no tools/actions) |
| Adversarial / AI-generated deception untested or excluded | 4 | Salminen 2025; Miah 2025; Farhangian 2025; Dinges 2026 (cue extraction fragile in poor conditions) |
| Computational / hardware cost | 3 | Salminen 2025; Georgina N 2025; Miah 2025 |
| LLM dependence / limited model range | 2 | Aspromonte 2025; Kretschmar 2026 |
| Explainability / contextual understanding | 2 | Yoshida 2025 (explanations below expert quality); Muthulakshmi 2025 (shallow contextual understanding) |
| Theory of deception incomplete | 2 | Dinges 2026 (no reliable single cue); Kretschmar 2026 (belief-transfer uncertainty) |
| Performance ceiling | 1 | Yoshida 2025 (below expert-explanation model) |
| Multimodal absence | 1 | Yang Xu 2026 (no tool use or external actions) |
| Short text; class imbalance; no external evidence | 0 stated | — but see below |

**Still-open list (the defensible gap statement from this sheet):**

1. **Generalisation across datasets, domains, languages and time** — the joint #1 complaint in 2025, unchanged since Panda 2022. Models remain source-dependent (Georgina N 2025; Salve 2025) and controlled-setting results do not transfer to the real world (Miah 2025; Anonymous 2026).
2. **Dataset quality, bias, noise and representativeness** — still #1 jointly; includes synthetic-data validity (Anonymous 2026) and inconsistency of retrieved information (Aspromonte 2025).
3. **AI-generated / adversarial deception** — excluded, untested or fragile in four recent papers; this is the fastest-growing open item and the one where the threat (LLM generation, Huang 2024) is documented inside the same sheet.
4. **Evaluation validity** — accuracy-only reporting, single-dataset claims, LLM judges that are themselves biased, benchmarks limited to medium open models, synthetic AI-to-AI dialogues standing in for human deception.
5. **Language and domain narrowness** — English-only reviews (Salminen 2025), human-only deception (Miah 2025), few dialogue tasks (Anonymous 2026); multilingual expansion is future work, not done work.
6. **Explainability quality and faithfulness** — generated explanations remain below expert standard (Yoshida 2025) and better explanations are still future work (Vu-Minh 2025); no recent paper validates that explanations are faithful rather than plausible, beyond Yoshida's sensitivity check.
7. **External evidence integration** — zero *stated* limitations in 2025–2026, but retrieval/evidence work is still being proposed or refined (Vu-Minh 2025 smarter search; Aspromonte 2025 conflict resolution; Muthulakshmi 2025 multimedia verification). Treat as open-but-filed-under-future-work.
8. **Multimodal and agentic scope** — multimodal expansion (Aspromonte 2025), multimedia verification (Muthulakshmi 2025), better multimodal reasoning (Miah 2025) and tool-augmented auditing (Yang Xu 2026) are all future work; the one 2026 framework is language-only.
9. **Cost of the current model class** — transformers, multimodal LLMs and hardware limits in three 2025 papers; efficiency (Farhangian 2025 pruning) is proposed, not shown.
10. **Foundational theory** — no reliable deception cue (Dinges 2026), uncertain belief transfer in LLM lie detection (Kretschmar 2026), and the older "ill-posed / psychology incomplete" concern (Mifsud 2021; Shahriar 2021) is never retired.

Items that *drop out* of recent limitation cells — short text, class imbalance — should not be claimed as solved on this evidence; the recent papers either reuse the same short-claim datasets without commenting or study LLM deception instead.

---

## 6. Errors and problems noticed in the sheet

### Provenance and completeness
- **No titles, venues, DOIs or links for any of the 47 papers.** Rows are identifiable only by first-author name and year, so none of the extracted limitations can be verified against the source from the sheet alone. This is the most consequential defect for research use.
- **Author cells are unreliable**: first author only, with artefacts such as "Z Khanam1", "Yury Orlovskiy1", a trailing comma in "Hemang Thakar,", an incomplete "Georgina N", "Anonymous authors", and the same likely author spelled "Mohammad Hadi Goldani" (2021) and "Mohammad Hadi Goldan" (2023).
- **Blank cells**: Fatema Al Mukhaini 2022 and Chih-Ming Tsai 2023 lack Purpose/Result/Limitation/Future Work entirely; six more rows lack Future Work. Several result cells contain no numbers at all (e.g. Muthulakshmi 2025 lists a dozen models but reports only a model name as the result).
- **Truncated cell starts** recur (missing first letters, e.g. future-work cells beginning mid-word in Al-obaidi 2024, Georgina N 2025, Yoshida 2025, Vu-Minh 2025), suggesting copy/paste damage. Header typo: "Evaluation Matric(s)". One result cell writes "IOST" for ISOT (Goldani 2021).

### Incomparable or implausible results (no protocol recorded)
- The sheet almost never records whether LIAR was treated as **binary or six-class**, nor the split. Hence LIAR "accuracy" ranges from 26% (Whitehouse 2023, BERT-base) to 99.1% (Shalini 2024) and 98% (Reddy 2022) with no way to tell task definition from leakage from error. Other outliers against the sheet's own LIAR distribution: Aslam 2021 at 89.8%, Dong 2022 Word-CNN at 85.0%, Khanam 2021 XGBoost at 75%, Liu 2024 at 82.5% binary vs 38.1% six-class (the one row that makes the distinction visible), Vergho 2024 GPT-4 at 68.4, Aspromonte 2025 LLaMA-3 at 0.89 on LIAR with search in the loop (the sheet records nothing that would rule out retrieved evidence containing the verdict).
- **Farhangian 2025 metrics are mis-scaled**: baseline "2.42%" and "3.68%", BERT "3.07%" read as proportions (0.242 etc.) mislabelled as percentages, or as macro-F1 decimals; either way they cannot be compared with neighbouring rows.
- **Orlovskiy 2024's ~91%** is achieved with user-supplied missing context (oracle 99.16%); the sheet does not flag that this is human-in-the-loop and not comparable with autonomous detectors.
- **Hao Yu 2023** lists its dataset as "NER" — a task, not a dataset — and the paper is about text classification generally, not deception specifically; its inclusion inflates the LLM-cost cluster with non-deception evidence.
- Several "Result Comparison" cells merely repeat the model list or name a winner without the losing numbers, so claimed improvements cannot be checked.

### Datasets-EDA section
- **Copied/misassigned rows**: PHEME is given 44,898 items with title/text/subject/date fields and fake/real counts — that is ISOT's schema and size, while the ISOT row itself says size "varies". Fakeddit is given ~6,335 items, identical to the Fake-or-Real row below it; Fakeddit is a far larger corpus, so one row has been copied from the other.
- **Most rows for 2025–2026 datasets are blank** beyond name/source/language (size, features, class distribution, balance all empty), including LIARS' BENCH, the GAME dataset, Weibo21 and the synthetic benchmark — precisely the newest datasets a reader would need characterised.
- **Language column is filled by assumption**: image datasets (EmotioNet, AffectNet) and dialogue scenarios (House Showing, Charity, Deal or No Deal) are labelled "English"; CT-FAN-22 is labelled Chinese while the Vergho 2024 row reports English/German results on it.
- **Balance column mixes vocabularies** ("Imbalanced", "No", "yes", "Depends on version") so it cannot be filtered or counted. LIAR's feature cell conflates labels with features ("6 main labels / multiple metadata fields"). Generic rows ("Fake News Dataset (generic/Kaggle variants)", "George McIntire dataset") are not identifiable datasets.
- The EDA section therefore cannot currently support claims about which datasets are imbalanced, multilingual or large — it should be rebuilt from the dataset sources before being cited.

---

## Appendix A. Every paper: limitation and future work (paraphrased)

Blank = blank in the sheet.

### 2021
| Paper | Limitation (paraphrased) | Future work (paraphrased) |
|---|---|---|
| Mark Mifsud 2021 | Models are biased, vulnerable to attacks, and suffer dataset problems; larger models are not much better; the problem may be ill-posed | Improve the dataset; build better models |
| Sadat Shahriar 2021 | Limited text length; cannot pinpoint where the deception is; bias remains; understanding of deception is incomplete | Handle long text; detect the exact deceptive part; reduce bias; study the psychology of deception |
| Mohammad Hadi Goldani 2021 | Too little real data | Integrate advanced metadata |
| Nida Aslam 2021 | Limited dataset | Obtain real data for training |
| Z Khanam 2021 | Low accuracy | Add more features to raise accuracy |
| Santiago Alonso-Bartolome 2021 | Dataset imbalance; information lost through truncation | Improve fine-grained accuracy; explore advanced architectures |
| Azka Kishwar 2021 | Short LIAR statements are hard to classify; LIAR accuracy only ~50–60% | More advanced deep-learning models; more datasets |
| Arvin Hansrajh 2021 | Data inconsistency harms predictions; the model depends heavily on dataset quality | Use larger datasets; try other model combinations |

### 2022
| Paper | Limitation | Future work |
|---|---|---|
| S Sweta Reddy 2022 | Only LIAR used, mostly political statements; generalisation to other domains not discussed | Improve detection on broader datasets |
| Lorenzo Jaime Yu Flores 2022 | Models do not truly understand semantics; they fail under negation and political reversal | More datasets; deeper architectures; stronger adversarial attacks; more robust detectors |
| Deepjyoti Choudhury 2022 | Computational complexity; real-world network compatibility; dataset imbalance | *(blank)* |
| Shubha Mishra 2022 | Computational complexity; cross-domain problems | *(blank)* |
| Meenu Gupta 2022 | Data bottleneck for implementing more sophisticated algorithms | *(blank)* |
| Subhadarshi Panda 2022 | Models do not generalise across domains; multi-source training reduces performance; existing datasets are small or domain-specific | *(blank)* |
| Xishuang Dong 2022 | Needs validation on more datasets | Add propagation information; use transformer techniques |
| Mirmorsal Madani 2022 | Depends on dataset quality; current datasets are incomplete, sometimes imbalanced or short-text based | Extract more features; analyse handwritten vs AI-generated text; collaborate with linguistics experts |
| Fatema Al Mukhaini 2022 | *(blank)* | *(blank)* |

### 2023
| Paper | Limitation | Future work |
|---|---|---|
| Singamsetty Sandeep 2023 | The NLI model used to shorten justifications is not fully accurate | Reinforcement learning; new datasets |
| Mars Gokturk Buchholz 2023 | Outdated information in the model; resource constraints | Retrieval-augmented generation; few-shot learning |
| Chenxi Whitehouse 2023 | Outdated knowledge base; weak explainability; static evaluation | Dynamic knowledge updating; better evaluation methods; robust models |
| Cheng Xu 2023 | Large models such as BERT did not beat TextCNN, attributed to the small dataset and brevity of statements | Explore alternative fuzzy algorithms (fuzzy clustering, fuzzy neural networks) |
| Matthew Iceland 2023 | Only titles/short statements used; no multimodal analysis; binary classification only | Ensemble traditional models; continual learning |
| Hao Yu 2023 | Closed models: high cost, black-box opacity, potential data leakage, environmental impact. Small models over-specialise and lose generalisability. General LLMs hallucinate and are prompt-sensitive | *(blank)* |
| Chih-Ming Tsai 2023 | *(blank)* | *(blank)* |
| Mohammad Hadi Goldan 2023 | High computational requirement; low LIAR accuracy | *(blank)* |

### 2024
| Paper | Limitation | Future work |
|---|---|---|
| Saja A. Al-obaidi 2024 | Performance varies significantly with the data source | Refine weaker models toward versatile models that stay accurate regardless of dataset characteristics |
| Anil Kumari Shalini 2024 | RNN/LSTM deep models need substantial computational resources | Implement real-time flagging of misinformation |
| Tyler Vergho 2024 | Open models still lag GPT-4 on complex, context-heavy tasks; GPT-3.5 is very prompt-sensitive; GPT-4 is expensive with no weight access; no few-shot examples or task fine-tuning were provided | Explore newer models; advanced prompting and tuning |
| Chih-Yuan Li 2024 | SMOTE and undersampling can add synthetic noise or discard important majority-class information | Hybrid models combining CNN pattern recognition with BERT contextual analysis |
| Yue Huang 2024 | Only ChatGPT evaluated; dataset limited to 5,200 samples; LLM black box obscures why reason-aware prompts help; input-length limits; mainly text-only | Evaluate other LLMs; larger datasets; external knowledge bases; multimodal input; user/social context; better explainability |
| Hemang Thakar 2024 | Accuracy capped at 66%; relies mainly on text and LIAR labels; LIAR's political focus reduces generalisation | Improve interpretability; domain adaptation and transfer learning; integrate external knowledge |
| S Mahmudul Hasan 2024 | Text-only; no external evidence or fact-checking sources; models cannot truly judge factual correctness | Knowledge graphs; evidence retrieval; speaker-history analysis; multimodal detection |
| Yury Orlovskiy 2024 | Experiments centred on LIAR-New; results may differ on other misinformation types or cross-domain content | Web-retrieval integration; broader testing |
| Hui Liu 2024 | Small models lack the capacity for difficult reasoning tasks | Integrate external tools |

### 2025
| Paper | Limitation | Future work |
|---|---|---|
| An Vu-Minh 2025 | Limited dataset; only accuracy measured | Detect more types of fake news; smarter searching AI; better explanations |
| Marco Aspromonte 2025 | Dependence on the LLM; content-type sensitivity; information inconsistencies | Multimodal expansion; reliability refinement; conflict resolution |
| Joni Salminen 2025 | English-language reviews only, restricting generalisability; AI-generated content excluded; transformers are computationally expensive | Non-English datasets and cultural/linguistic variation; track AI-generated content; longitudinal studies |
| Georgina N 2025 | Generalisability gap; dataset quality and noise; hardware constraints | Study how dataset quality relates to performance across more domains; combine heterogeneous datasets with domain-specific features |
| KO YOSHIDA 2025 | Generated explanations are not yet as good as human experts'; gains from explanations are modest; accuracy below the expert-explanation model | Improve explanation quality toward expert level; create datasets for evaluating explanation correctness and quality |
| Roshni Rajendra Salve 2025 | Performance depends heavily on labelled-data quality and diversity; models trained on one dataset may fail on new or real-time data | More robust hybrid models; model refinement; scalable deployment for social-media filtering |
| Md Messal Monem Miah 2025 | Human deception only; controlled settings may not generalise to the real world; high computational cost | Multilingual datasets; detect AI-generated deception; better multimodal reasoning; improve real-world generalisation |
| K. Muthulakshmi 2025 | Traditional ML lacks the deeper contextual understanding sophisticated fake news requires | Real-time analysis with continuous learning from updated data; multimedia (image/video) verification |
| Faramarz Farhangian 2025 | Not tested against LLM-generated synthetic misinformation; selecting one representation per instance may miss complementary signals | Reduce cost by pruning unused representations; test robustness against adversarial LLM-generated fake news |

### 2026
| Paper | Limitation | Future work |
|---|---|---|
| Laslo Dinges 2026 | No single facial or vocal cue reliably identifies lying; cues are probabilistic and also occur in honest behaviour; tools such as OpenFace degrade under poor lighting | Expand the dataset; replicate with professionals (e.g. sales experts) for external validity |
| Anonymous authors 2026 | Conversations are AI-to-AI, not real human dialogue; real deception may differ and be harder; limited task coverage; the LLM judge can itself be biased | Test on real human–AI conversations; test whether RL fine-tuning on one task transfers to other tasks |
| Kieron Kretschmar 2026 | Uncertainty about belief transfer; only medium-sized open-weight models tested | Better detectors for hard cases; improved AI-lying taxonomy; extend the benchmark to frontier models |
| Yang Xu 2026 | Restricted to natural language only — no tool use or external actions | Extend to tool-augmented agentic systems; develop white-box auditing |

---

## Appendix B. Coding notes

- A limitation was coded into every cluster it explicitly mentions; future-work-only items were not counted as limitations (hence external-evidence and multimodal counts are lower than their prominence in future-work cells — see §2).
- "Performance ceiling" was coded only where the sheet itself frames accuracy/capacity as the limitation, not merely where a result number is low.
- Gupta 2022's "data bottleneck for implementing more sophisticated algorithms" was coded as both dataset and cost/complexity; it is the most ambiguous cell in the sheet.
- Aspromonte 2025's "information inconsistencies" was coded under dataset quality; it could equally sit under external-evidence reliability.
- Dinges 2026's lighting fragility was coded under adversarial/robustness; it is an environmental-robustness rather than attack concern.
- Percentages and counts describe this 47-paper convenience list, not the field; the list is LIAR-heavy (LIAR or LIAR variants appear in the majority of rows) and English-heavy, which itself shapes which limitations get stated.
