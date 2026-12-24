# Deception Detection — Papers & Datasets Manifest

Source: Literature_Details.xls — 47 paper rows (2021-2026, no titles given; identified by author+year+dataset+technique), ~55 dataset names in DATASETS EDA section (50 dataset entries after de-duplication).
Rules followed: open-access PDFs only, public datasets only, no paywall/login bypass. Paywalled/gated/blocked items recorded with DOI/access instructions in batch reports below.

## Summary counts
- Papers: 47 identified (all, mostly high confidence; a few year discrepancies noted) · 34 downloaded & verified (%PDF) in ../papers/ (36 MB) · 5 paywalled/closed · 8 open-access but host bot-blocked to curl (403; retry via live browser/manual from DOI links in batch reports) · 0 unidentified
- Datasets: 50 entries · 38 downloaded in ../datasets/ (1.3 GB total incl. readmes) · 12 gated/skipped/not-found/blocked with access instructions
- Duplicates/substitutes noted: Chicago Hotel = Deceptive Opinion Spam = Opinion Spam; George McIntire duplicates Fake-or-Real; Russia-Ukraine via MiDe22 subset; Health Misinformation via CoAID; WEIBO2 via Weibo21.

Batch reports follow in full.

---

===== papers-batch1.md =====

# Papers Batch 1/6 — Download Report

Method: identification by author+year+dataset+technique+reported score via web search (arXiv, CEUR-WS, IOP, Hindawi/Semantic Scholar, DBLP/Crossref). Only legally open-access PDFs downloaded (arXiv, CEUR-WS CC BY, IOP OA, Semantic Scholar OA copy of CC-BY Hindawi article). No paywall bypass. Each downloaded file verified: `%PDF` header + byte size via `head -c4`/`stat`.

| Author | Year | Identified title | DOI / URL | Status | Filename | Confidence |
|---|---|---|---|---|---|---|
| Mark Mifsud (et al.) | 2021 | "To trust a LIAR": Does Machine Learning Really Classify Fine-grained, Fake News Statements? (OHARS 2021, CEUR-WS Vol-3012) | https://ceur-ws.org/Vol-3012/OHARS2021-paper1.pdf | downloaded | Mifsud-2021-To-trust-a-LIAR.pdf (377,954 bytes, %PDF) | High — exact BERT/RoBERTa/ALBERT+FcNN, LIAR, BERT+FcNN 48.0% in paper table |
| Sadat Shahriar (et al.) | 2021 | A Domain-Independent Holistic Approach to Deception Detection (RANLP 2021) | https://arxiv.org/abs/2111.10711 | downloaded | Shahriar-2021-Domain-Independent-Holistic-Deception-Detection.pdf (359,392 bytes, %PDF) | High — BERT/SBERT/Char-CNN ensemble, 93.42% overall accuracy in abstract |
| Mohammad Hadi Goldani (et al.) | 2021 | Detecting Fake News with Capsule Neural Networks (Applied Soft Computing 101, 106991; arXiv preprint 2020) | DOI 10.1016/j.asoc.2020.106991 ; https://arxiv.org/abs/2002.01030 | downloaded (arXiv OA version) | Goldani-2021-Detecting-Fake-News-Capsule-Neural-Networks.pdf (409,598 bytes, %PDF) | High — Capsule NN, ISOT+LIAR, ISOT 99.8% cited |
| Nida Aslam (et al.) | 2021 | Fake Detect: A Deep Learning Ensemble Model for Fake News Detection (Complexity 2021) | DOI 10.1155/2021/5557784 | downloaded (CC-BY; Semantic Scholar OA copy, Hindawi direct link failed with empty reply) | Aslam-2021-Fake-Detect-Deep-Learning-Ensemble.pdf (3,883,762 bytes, %PDF) | High — Bi-LSTM-GRU-dense ensemble, LIAR, 0.898 accuracy in abstract |
| Z Khanam (et al.) | 2021 | Fake News Detection Using Machine Learning Approaches (IOP Conf. Ser. Mater. Sci. Eng. 1099, 012040) | DOI 10.1088/1757-899X/1099/1/012040 | downloaded | Khanam-2021-Fake-News-Detection-Machine-Learning-Approaches.pdf (896,389 bytes, %PDF) | High — LIAR, NB/RF/SVM/KNN/DT/XGBoost, XGBoost 75% |
| Santiago Alonso-Bartolome (& Segura-Bedmar) | 2021 | Multimodal Fake News Detection (arXiv 9 Dec 2021; later Information 2022, 13, 284) | https://arxiv.org/abs/2112.04831 | downloaded | Alonso-Bartolome-2021-Multimodal-Fake-News-Detection.pdf (830,845 bytes, %PDF) | High — Fakeddit fine-grained, CNN/BiLSTM/BERT, BERT text-only ~78% (78.4% in brief) |
| Azka Kishwar (& Adeel Zafar) | 2021 | Predicting Fake News using GloVe and BERT Embeddings (SEEDA-CECNSM 2021, IEEE, pp.1–6) | DOI 10.1109/SEEDA-CECNSM53056.2021.9566243 ; https://doi.org/10.1109/SEEDA-CECNSM53056.2021.9566243 | paywalled | — | High — title/authors/year/venue confirmed via DBLP & Crossref; LIAR+Fake-or-Real, ML (SVM/LR/DT/NB/KNN) + CNN/LSTM with GloVe/BERT matches secondary summaries. Semantic Scholar: openAccessPdf status CLOSED. Note: distinct from authors' later Pakistani-news paper (Expert Systems with Applications / SSRN 2022), which was NOT substituted. |
| Arvin Hansrajh (et al.) | 2021 | Detection of Online Fake News Using Blending Ensemble Learning (Scientific Programming 2021) | DOI 10.1155/2021/3434458 ; OA PDF https://downloads.hindawi.com/journals/sp/2021/3434458.pdf | not-found (download blocked) | — | High — blending LR/SVM/LDA/SGD/Ridge, LIAR 60.8% / ISOT 98.4%. Article is OA CC-BY (Semantic Scholar GOLD/CCBY, OpenAlex is_oa), but Hindawi/Wiley PDF endpoints returned HTTP 403 to curl/wget and DUT repository denied access; no other OA copy found. Retry via browser/manual download from DOI link. |

## Summary counts
- Total: 8
- Identified: 8 (all high confidence); Unidentified: 0
- Downloaded & verified (%PDF): 6
- Paywalled: 1 (Kishwar 2021, IEEE)
- Not-found / OA-but-download-blocked: 1 (Hansrajh 2021, Hindawi 403)

Files saved in `~/workspace/deception-detection/papers/`.


===== papers-batch2.md =====

# Papers Batch 2/6 (items 9–16)

Downloaded only legally open-access PDFs (arXiv / author-posted university copy). No paywalls bypassed. OA status cross-checked via OpenAlex. Verified `%PDF` header + size for every downloaded file.

**Counts: 8 total · 8 identified (3 with year/technique discrepancies in the brief, noted below) · 3 downloaded · 2 open-access but download blocked (Wiley/Hindawi Cloudflare 403 to curl) · 3 paywalled/closed (not downloaded)**

| # | Author | Year | Title | DOI / URL | Status | Filename | Confidence |
|---|---|---|---|---|---|---|---|
| 9 | S Sweta Reddy (et al.) | 2022 | A Novel Approach to Detect Fake News Using eXtreme Gradient Boosting | https://doi.org/10.1109/ISDFS55398.2022.9800777 | Paywalled/closed (IEEE ISDFS 2022, pp.1–4; OpenAlex: closed, no OA location) — not downloaded | — | High (author+year+XGBoost match; brief's "LR+XGBoost ensemble 98%" not independently verified from abstract) |
| 10 | Lorenzo Jaime Yu Flores (& Yiding Hao) | 2022 | An Adversarial Benchmark for Fake News Detection Models | https://arxiv.org/abs/2201.00912 | **Downloaded** OA arXiv PDF (AAAI 2022 workshop); %PDF, 2,836,423 bytes | Flores-2022-AdversarialBenchmarkFakeNews.pdf | High (exact author, LIAR + Kaggle Fake-News, BERT adversarial label-flip) |
| 11 | Deepjyoti Choudhury (& Tapodhir Acharjee) | 2022 online / 2023 issue | A novel approach to fake news detection in social networks using genetic algorithm applying machine learning classifiers | https://doi.org/10.1007/s11042-022-12788-1 | Paywalled/closed (Springer, Multimedia Tools and Applications 82:9029–9045; OpenAlex: closed) — not downloaded | — | High (exact datasets LIAR/Fake Job Posting/Kaggle Fake News, SVM/NB/RF/LR + GA) |
| 12 | Shubha Mishra (et al.) | 2022 | Analyzing Machine Learning Enabled Fake News Detection Techniques for Diversified Datasets | https://doi.org/10.1155/2022/1575365 ; OA PDF: https://downloads.hindawi.com/journals/wcmc/2022/1575365.pdf | Open access (Hindawi/Wiley, hybrid OA per OpenAlex) but **download blocked**: Cloudflare 403 / empty reply to curl from Hindawi and Wiley pdfdirect — not saved; retry via browser/manual from OA URL above | — | High (Corpus/LIAR/Fake News; SVM/NB/RF/LR/KNN/CNN/LSTM/Bi-LSTM/GAN table matches) |
| 13 | Meenu Gupta (et al.) | **2021** (brief said 2022) | Content Based Offline Fake News Detection using Classification Technique | https://doi.org/10.1109/ICSES52305.2021.9633857 | Paywalled/closed (IEEE ICSES 2021; OpenAlex: closed) and **retracted** (title prefixed "Retracted:" in OpenAlex/Scopus) — not downloaded | — | Medium-high for identity, low for brief's other clues: exact phrase "database of non-fiction tales" is in this paper's abstract, but it uses BoW/TF-IDF/bigram + linear classification, **not** LIAR/CNN/LSTM/Bi-LSTM hybrid-metadata; acc 0.27 matches Wang 2017 LIAR paper, suggesting the source table conflated the two |
| 14 | Subhadarshi Panda (& Sarah Ita Levitan) | 2022 (JDIQ 15(1), published 28 Dec 2022; issue dated 2023) | Deception Detection Within and Across Domains: Identifying and Understanding the Performance Gap | https://doi.org/10.1145/3561413 ; author copy: https://www.cs.hunter.cuny.edu/~slevitan/papers/JDIQ_2022.pdf | **Downloaded** author-posted university PDF (publisher version closed per OpenAlex); %PDF, 1,485,474 bytes. Related OA ACL SRW 2022 proposal: "Improving Cross-domain, Cross-lingual and Multi-modal Deception Detection", DOI 10.18653/v1/2022.acl-srw.30 | Panda-2022-DeceptionDetectionWithinAcrossDomains.pdf | High (5 domains incl. FakeNews/OpenDomain/CrossCultural/DeceptiveOpinion/Liar; LR + BERT/DistilBERT match JDIQ paper, not the SRW proposal) |
| 15 | Xishuang Dong (et al.) | **2020** (brief said 2022) | Two-Path Deep Semisupervised Learning for Timely Fake News Detection | https://doi.org/10.1109/TCSS.2020.3027639 ; OA preprint https://arxiv.org/abs/2002.00763 | **Downloaded** OA arXiv PDF (green OA per OpenAlex); %PDF, 647,942 bytes | Dong-2020-TwoPathDeepSemisupervised.pdf | High for identity (LIAR+PHEME, two-path semi-supervised WordCNN); brief's Bi-RNN/CharCNN/VDCNN/RCNN/TDSL/label-propagation list appears to be baselines/conflations, not this paper's core model, and year is 2020 not 2022 |
| 16 | Mirmorsal Madani (et al.) | 2022 | Fake news detection using deep learning integrating feature extraction, natural language processing, and statistical descriptors | https://doi.org/10.1002/spy2.264 | Open access (Wiley Security and Privacy, hybrid OA / CC-BY per OpenAlex/Semantic Scholar) but **download blocked**: Wiley pdfdirect/epdf 403 to curl — not saved; retry via browser/manual from DOI | — | High (LSTM + classical ML, feature extraction/statistical descriptors; brief's dataset list LIAR/FakeNewsNet/Fake-or-Real/ISOT not independently verified from abstract) |

## Notes
- No titles/DOIs invented; all DOIs above were returned by search results, Crossref/OpenAlex records, or publisher/author pages.
- Downloaded files are in `~/workspace/deception-detection/papers/`.
- Items 12 and 16 are legally OA — failure is a bot-block on automated download, not a paywall. A live-browser download from the OA URLs given should succeed.


===== papers-batch3.md =====

# Papers Batch 3/6 (papers 17–24)

Method: identified by author + year + dataset + technique via browser.search; downloaded only legally open-access PDFs (arXiv / AAAI proceedings CDN / MDPI open access; ACM attempted only because OpenAlex lists it gold OA) with `curl -L -o`; verified `%PDF` magic, byte size, and first-page title/author via `pdftotext`. No paywall bypass attempted.

Counts: **8 identified / 7 downloaded & verified / 1 not downloaded (download-blocked) / 0 unidentified.**

| # | Paper (identified title) | Status | File / DOI-URL | Size (bytes) | Confidence |
|---|---|---|---|---:|---|
| 17 | Fatema Al Mukhaini et al. (2022), “FALSE: Fake News Automatic and Lightweight Solution”, IAICT 2022; LIAR, BayesNet/Naïve Bayes/Meta Classification via Regression/JRip/J48/RandomForest/RandomTrees | Downloaded, verified %PDF-1.3, first page matches | `papers/AlMukhaini-2022-FALSE-fake-news-lightweight.pdf` ← https://arxiv.org/pdf/2208.07686 (arXiv:2208.07686) | 886,113 | High — exact author, classifiers, LIAR section in search extract |
| 18 | Sandeep Singamsetty et al. (2023), “‘Beware of deception’: Detecting Half-Truth and Debunking it through Controlled Claim Editing”; LIAR-PLUS (+TAPACO in related survey), BERT F1 82%, GPT2/PEGASUS/RoBERTa/Tailor vs T5 editing | Downloaded, verified %PDF-1.5, first page matches | `papers/Singamsetty-2023-beware-of-deception-half-truth.pdf` ← https://arxiv.org/pdf/2308.07973 (arXiv:2308.07973) | 461,755 | High — exact author, LIAR-PLUS, F1 82%, GPT2/PEGASUS scores match brief |
| 19 | Mars Gokturk Buchholz (2023), “Assessing the Effectiveness of GPT-3 in Detecting False Political Statements: A Case Study on the LIAR Dataset”; GPT-3 fine-tuning + zero-shot GPT-3.5-turbo, Curie 0.295 | Downloaded, verified %PDF-1.5, first page matches | `papers/Buchholz-2023-GPT3-LIAR-false-political-statements.pdf` ← https://arxiv.org/pdf/2306.08190 (arXiv:2306.08190) | 164,662 | High — exact author/title, Curie 0.295 in results table |
| 20 | Chenxi Whitehouse et al., “Evaluation of Fake News Detection with Knowledge-Enhanced Language Models”; LIAR + COVID-19, BERT/RoBERTa vs ERNIE/KnowBert/KEPLER/K-ADAPTER. **Year note:** brief says 2023; proceedings are ICWSM 2022 (AAAI), arXiv:2204.00458 v2 revised 13 Feb 2023 — filename keeps brief year 2023 | Downloaded (AAAI proceedings PDF), verified %PDF-1.5, first page matches | `papers/Whitehouse-2023-knowledge-enhanced-fake-news.pdf` ← https://cdn.aaai.org/ojs/19400/19400-28-23413-1-2-20220531.pdf ; DOI 10.1609/icwsm.v16i1.19400 | 382,205 | High — exact author, datasets, all named models |
| 21 | Cheng Xu & M-Tahar Kechadi (2023), “Fuzzy Deep Hybrid Network for Fake News Detection”, SOICT ’23, pp. 118–125; LIAR, TextCNN/CNN-BiLSTM + fuzzy layer (FDHN), acc. 0.465 cited for CNN+LSTM+Fuzzy | **Not downloaded — download-blocked.** OpenAlex lists gold OA (`is_oa:true, oa_status:gold, any_repository_has_fulltext:false`) with ACM pdf_url, but `curl -L` to ACM returned HTTP 403 (HTML stub, deleted) and on retry empty reply; no arXiv/repository copy found. Not treated as paywall-bypassable. | DOI 10.1145/3628797.3628971 ; https://doi.org/10.1145/3628797.3628971 ; OA pdf_url per OpenAlex: https://dl.acm.org/doi/pdf/10.1145/3628797.3628971 — a live-browser download may succeed where curl was bot-blocked. Code: https://github.com/chengxuphd/FDHN | — | High identification — exact title/authors/pages/DOI, FDHN components (TextCNN, BERT, CNNBiLSTM, Fuzzy) confirmed in author repo |
| 22 | Matthew Iceland (2023), “How Good Are SOTA Fake News Detectors?”; ISOT/LIAR/Kaggle/FakeNewsNet/COVID-19, traditional ML vs BERT/RoBERTa/DeBERTa/CT-BERT/ELECTRA/XLNet, out-of-sample generalization | Downloaded, verified %PDF-1.5, first page matches (arXiv:2308.02727v1, 4 Aug 2023) | `papers/Iceland-2023-SOTA-fake-news-detectors.pdf` ← https://arxiv.org/pdf/2308.02727 | 476,156 | High — exact author, five datasets D1–D5 named as in brief |
| 23 | Hao Yu et al. (2023), “Open, Closed, or Small Language Models for Text Classification?”; NER + political party + misinformation, LoRA fine-tuned Llama 2 vs GPT-3.5/GPT-4 vs RoBERTa, cost/generalizability | Downloaded, verified %PDF-1.5, first page matches (arXiv:2308.10092v1, 19 Aug 2023) | `papers/Yu-2023-open-closed-small-language-models.pdf` ← https://arxiv.org/pdf/2308.10092 | 227,543 | High — exact author/title, LoRA-on-Llama-2-for-NER and model trio confirmed |
| 24 | Chih-Ming Tsai (2023), “Stylometric Fake News Detection Based on Natural Language Processing Using Named Entity Recognition: In-Domain and Cross-Domain Analysis”, *Electronics* 12, 3676; LIAR/Fake-or-Real/FakeNewsAMT, NER-SA hybrid NLP+NER | Downloaded (MDPI open access, CC BY), verified %PDF-1.7, first page matches | `papers/Tsai-2023-stylometric-NER-fake-news.pdf` ← https://mdpi-res.com/d_attachment/electronics/electronics-12-03676/article_deploy/electronics-12-03676.pdf?version=1693469600 ; DOI 10.3390/electronics12173676 | 675,341 | High — exact author, three datasets, NER-SA model |

## Notes / discrepancies vs brief
- #20 Whitehouse: actual proceedings year 2022, not 2023 (2023 = arXiv v2). Filename uses brief year for batch traceability; rename to `Whitehouse-2022-…` if the manifest prefers proceedings year.
- #18: TAPACO appears in the author's related survey, not necessarily the arXiv paper itself; identification rests on LIAR-PLUS + BERT F1 82% + GPT2/PEGASUS rewriting comparison, all exact.
- #21 Xu: identified with high confidence; only the file is missing due to ACM bot-blocking curl despite gold-OA listing. Recommended follow-up: one live-browser download attempt from the DOI page; do not substitute the authors' distinct 2024 IEEE Access paper (DOI 10.1109/ACCESS.2024.3418340).
- Other batches' files were appearing in `papers/` concurrently and were not touched; the invalid Xu HTML stub was deleted, so no non-PDF file from this batch remains.


===== papers-batch4.md =====

# Papers batch 4/6 (papers 25–32)

Downloaded legally open-access PDFs only (arXiv / publisher OA / CC licence / Research Square preprint). No paywall bypass. Each file verified `%PDF` header + size.

**Counts: 8 identified, 8 downloaded, 0 paywalled, 0 unidentified.**

| # | Identification (confidence) | Status / file | Size (bytes) | OA source |
|---|---|---|---:|---|
| 25 | Mohammad Hadi Goldani, Reza Safabakhsh, Saeedeh Momtazi (2023), "X-CapsNet For Fake News Detection" — CapsNet + DCNN (long) / MLP (short), BERT/RoBERTa representations, Covid-19 + LIAR. **High** | Downloaded `papers/Goldani-2023-X-CapsNet.pdf` | 991,654 | arXiv:2307.12332 — https://arxiv.org/pdf/2307.12332 |
| 26 | Saja A. Al-obaidi, Tuba Çağlıkantar (2024), "Automated Fake News Detection System", Iraqi J. Computer Science and Mathematics 5(4):12–26 — ISOT, FakeNewsNet, Dataset1/2 (= ISOT + LIAR-PLUS Half-True / + Barely-True custom), ML + CNN/LSTM/CNN-LSTM/CNN-GRU/LSTM-AutoEncoder. DOI 10.52866/2788-7421.1200. **High** | Downloaded `papers/Al-obaidi-2024-AutomatedFakeNewsDetection.pdf` | 645,703 | Journal OA ("free and open access") — https://iasj.mohesr.gov.iq/journals/uploads/2024/12/10/4f61ff19fa477c378ea39d19e1e7008e.pdf |
| 27 | A. Kumari Shalini, Sameer Saxena, B. Suresh Kumar, "Automatic detection of fake news using recurrent neural network—Long short-term memory", Journal of Autonomous Intelligence 7(3) — LIAR, RNN-LSTM 99.10% vs SVM/ANN/RF/NB/DT (+DNN/PNN in paper). DOI 10.32629/jai.v7i3.798. **High**. Note: cited as Dec 2023 online / 2024 issue; filename uses 2024 per brief. | Downloaded `papers/Shalini-2024-RNN-LSTM.pdf` | 464,693 | Publisher OA — https://jai.front-sci.com/index.php/jai/article/download/798/787 |
| 28 | Tyler Vergho, Jean-François Godbout, Reihaneh Rabbany, Kellin Pelrine (2024), "Comparing GPT-4 and Open-Source Language Models in Misinformation Mitigation" — LIAR/LIAR-New/CT-FAN-22, GPT-4/GPT-3.5 vs Zephyr/Mistral/Llama-2/OpenOrca-Platypus2. **High** | Downloaded `papers/Vergho-2024-GPT4-OpenSourceMisinformation.pdf` | 159,605 | arXiv:2401.06920 — https://arxiv.org/pdf/2401.06920 |
| 29 | Chih-Yuan Li, Soon Ae Chun, James Geller (2024), "Enhanced Multi-Class Detection of Fake News", FLAIRS-37 Proc. — Shahi et al. multi-class fact-check data (CT-FAN-21 lineage; paper itself cites Shahi et al. 2021, 1,263 articles, does not use the CT-FAN-21 name in text checked), CNN/BERT × trainable/BERT embeddings, class-weight / SMOTE / SMOTE+undersampling, fine-tuned ChatGPT-3.5. DOI 10.32473/flairs.37.1.135581, CC BY-NC 4.0. **High** (dataset-name caveat) | Downloaded `papers/Li-2024-EnhancedMultiClassFakeNews.pdf` (first attempt 403/420 B HTML, discarded; retry with referer returned PDF) | 277,365 | FLAIRS OA — https://journals.flvc.org/FLAIRS/article/download/135581/140013 |
| 30 | Yue Huang, Kai Shu, Philip S. Yu, Lichao Sun, "FakeGPT: Fake News Generation, Explanation and Detection of Large Language Models" (arXiv v1 Oct 2023 as "Harnessing the Power of ChatGPT in Fake News…", v2 6 Apr 2024) — ChatGPT generation, 9 explanation features, reason-aware prompts across LIAR/COVID-19/FakeNewsNet/Chinese Rumor/Celebrity/FakeNewsAMT/Kaggle/Weibo21/Twitter15&16. **High**. Note: brief's guess title was the v1 title; WEIBO21 not "WEIBO2". | Downloaded `papers/Huang-2024-FakeGPT.pdf` | 1,740,488 | arXiv:2310.05046 — https://arxiv.org/pdf/2310.05046 |
| 31 | Hemang Thakar, Brijesh Bhatt (2024), "Fine-Tuning RoBERTa for Truthfulness Classification: A Case Study on the LIAR Dataset" (Research Square preprint, posted 12 Aug 2024) — RoBERTa/MegatronBERT/LSTM vs CNN/hybrid/ELMo-attention literature, RoBERTa 66% LIAR. DOI 10.21203/rs.3.rs-4721974/v1. **High** | Downloaded `papers/Thakar-2024-FineTuningRoBERTaLIAR.pdf` | 478,855 | Research Square OA — https://assets-eu.researchsquare.com/files/rs-4721974/v1_covered_db9ef36d-38d1-49c0-be4b-002fdfd3069c.pdf?c=1724771812 |
| 32 | S Mahmudul Hasan, Shaily Roy, Akib Jawad Nafis, "Generalization Gaps in Political Fake News Detection: An Empirical Study on the LIAR Dataset" — 9 models LR/SVM/GaussianNB/KNN/DT/RF/ExtraTrees/AdaBoost/XGBoost, SMOTE, generalization gap. **High identification, year mismatch**: arXiv:2512.18533 submitted 20 Dec 2025, not 2024 as in brief; filename uses actual 2025. | Downloaded `papers/Hasan-2025-GeneralizationGapsLIAR.pdf` | 434,327 | arXiv:2512.18533 — https://arxiv.org/pdf/2512.18533 |

## Verification
All 8 files start with `%PDF` and sizes above (checked with `head -c4` + `stat`). Li/Huang/Hasan first pages also text-checked with `pdftotext` (titles/authors/datasets/models match).

## Caveats
- #27 year: Dec 2023 online vs 2024 issue citation.
- #29 dataset is not named "CT-FAN-21" in the paper text checked; it uses Shahi et al. (2021) data.
- #30 v2 title is "FakeGPT…"; brief title was v1.
- #32 actual year 2025, not 2024.


===== papers-batch5.md =====

# Papers Batch 5/6 (papers 33–40)

Method: identified by author+year+dataset+technique via browser.search/browser.open. Only legally open-access PDFs downloaded via `curl -L -o`; no paywall bypass. Each saved file verified `%PDF` header + byte size. Counts: **8 identified (1 with year discrepancy), 5 downloaded & verified, 2 OA-but-bot-blocked, 1 paywalled/no OA copy found.**

| # | Identification (confidence) | Status | File / DOI / URL | Size |
|---|---|---|---|---|
| 33 | Yury Orlovskiy et al. 2024, "Uncertainty Resolution in Misinformation Detection", UncertaiNLP 2024, LIAR-New, GPT-4 targeted questions. DOI 10.18653/v1/2024.uncertainlp-1.10 (High) | Downloaded OA (ACL Anthology) https://aclanthology.org/2024.uncertainlp-1.10.pdf | `papers/Orlovskiy-2024-Uncertainty-Resolution-Misinformation.pdf` | 107,695 B, %PDF ✓ |
| 34 | Hui Liu, Wenya Wang, Haoru Li, Haoliang Li 2024, "TELLER: A Trustworthy Framework For Explainable, Generalizable and Controllable Fake News Detection", Findings of ACL 2024, LIAR/Constraint/PolitiFact/GossipCop, FLAN-T5/Llama2/GPT-3.5 (High) | Downloaded OA (ACL Anthology) https://aclanthology.org/2024.findings-acl.919.pdf | `papers/Liu-2024-TELLER-Trustworthy-Fake-News.pdf` | 1,075,931 B, %PDF ✓ |
| 35 | An Vu-Minh et al. 2025, "Benchmarking Evidence-Augmented Large Language Models for Misinformation Fact-Checking: An Information Systems Perspective on Scale and Augmentation", ICIS 2025 Proceedings #19 / ICIS2025-2599, LIAR n=1,267, Gemini/GPT-4 family incl. GPT-4.5, evidence/RAG (High) | OA on AISeL/bepress but **download bot-blocked**: curl to the landing page's own download link https://aisel.aisnet.org/cgi/viewcontent.cgi?article=1142&context=icis2025 returned HTTP 403 (Cloudflare "Just a moment"), incl. one cookie/referer retry. Not paywalled. Landing: https://aisel.aisnet.org/icis2025/cyb_security/cyb_security/19/ — needs live-browser/manual download. | — | — |
| 36 | Marco Aspromonte & Andrea Loreggia 2025, "Beyond Fact-Checking: A Scalable, Domain-Agnostic, and Explainable System for Automated Fake News Detection", ROMCIR 2025 (ECIR workshop), PolitiFact/LIAR/Weibo21, LLMs + search-engine evidence (High) | Downloaded OA (workshop site) https://romcir.disco.unimib.it/wp-content/uploads/sites/151/2025/04/paper6.pdf | `papers/Aspromonte-2025-Beyond-Fact-Checking-Explainable-AFND.pdf` | 646,306 B, %PDF ✓ |
| 37 | Joni Salminen et al. 2025, "Decoding deception in the online marketplace: enhancing fake review detection with psycholinguistics and transformer models", Journal of Marketing Analytics, DOI 10.1057/s41270-025-00393-8, 3,070 human-written fake/genuine reviews, LIWC + LR/SVM/XGB/MLP/BERT/RoBERTa/XLNet (High) | Downloaded OA: publisher page is open full text (© The Author(s) 2025); PDF taken from co-author Bernard J. Jansen's site https://www.bernardjjansen.com/uploads/2/4/1/8/24188166/s41270-025-00393-8.pdf ; publisher: http://link.springer.com/article/10.1057/s41270-025-00393-8 | `papers/Salminen-2025-Decoding-Deception-Fake-Reviews.pdf` | 1,045,697 B, %PDF ✓ |
| 38 | Georgina N. Obunadike (also rendered "Obuandike" on journal site), Emmy Danny Ajik, Faith Oluwatosin Echobu 2025, "Evaluating the Performance of a Fake News Model on A Domain-Specific and Heterogeneous Dataset to Improve Detection", Journal of Techniques 7(2), DOI 10.51173/jt.v7i2.2640, 13 domain datasets incl. Egyptian Football/Syrian War/Dezinfo SK, CNN (High) | Downloaded OA (Iraqi journal repository) https://iasj.mohesr.gov.iq/journals/uploads/2025/07/02/507fb7156ab43f824cd815eadd8e2131.pdf ; landing https://journal.mtu.edu.iq/index.php/MTU/article/view/2640 | `papers/Obunadike-2025-Domain-Specific-Heterogeneous-Fake-News-CNN.pdf` | 1,130,495 B, %PDF ✓ |
| 39 | Ko Yoshida & Jianwei Zhang, "Faithful Fake News Detection Based on Natural Language Explanation Generation", NLPIR 2024 (ACM, ISBN 979-8-4007-1738-3), pp. 69–74 per DBLP (Medium-High; **year discrepancy: task says 2025, DBLP says 2024**; LIAR-PLUS/BERT-Siamese/NILE details could not be verified from an accessible abstract) | **No OA PDF found; presumed ACM paywalled.** No DOI surfaced in search — not invented. DBLP: https://dblp.org/db/conf/nlpir/nlpir2024.html | — | — |
| 40 | Roshni Rajendra Salve 2025, "Fake News Detection: Leveraging Natural Language Processing and Machine Learning for Reliable Information Verification", MS thesis, Rochester Institute of Technology (RIT Dubai), May 2025, LSTM/hybrid models (High; FakeNewsNet+LIAR/BERT-ensemble specifics from task, abstract confirms LSTM + hybrid) | OA in RIT repository ("free and open access") but **download bot-blocked**: curl to https://repository.rit.edu/cgi/viewcontent.cgi?article=13302&context=theses returned HTTP 403 / bot-check HTML (deleted, not saved), incl. one cookie/referer retry. Landing: https://repository.rit.edu/theses/12175/ — needs live-browser/manual download. | — | — |

## Notes
- No paywall bypass attempted; bot-checks on the two bepress (Digital Commons) OA items were not circumvented — parent should fetch #35 and #40 via live browser or manually from the landing pages above, then save as `Vu-Minh-2025-Benchmarking-Evidence-Augmented-LLMs.pdf` and `Salve-2025-Fake-News-Detection-NLP-ML-Thesis.pdf`.
- #39: if a 2025 version exists (e.g. journal extension), it was not found under author+title searches; treat DBLP 2024 record as the identification pending DOI confirmation.


===== papers-batch6.md =====

# Papers Batch 6/6 (41–47)

Downloaded & verified (%PDF + size): **5/7**. Identified but not downloaded: **2/7** (both legally open-access; publisher/repository host returned 403 to automated curl — not paywalled, no bypass attempted). Unidentified: 0. Paywalled: 0.

| # | Identification (confidence) | Status | File / DOI-URL | Size |
|---|---|---|---|---|
| 41 | Miah, Anika, Shi & Huang (2025) *Hidden in Plain Sight: Evaluation of the Deception Detection Capabilities of LLMs in Multimodal Settings*, ACL 2025. RLTD (Real-life Trial) + MU3D + OpSpam; RoBERTa/BiLSTM/CNN/PECL baselines; LLaMA 3.1/Gemma 2/GPT-4o/LLaVA-NEXT-Video/Qwen2VL. **High** | Downloaded OA (arXiv:2506.09424, https://arxiv.org/pdf/2506.09424) | `papers/Miah-2025-Hidden-in-Plain-Sight.pdf` | 3,586,348 B, %PDF ✓ |
| 42 | K. Muthulakshmi, Manikumar & Bharathi (2025) *Real Time Verification of Fake News using Machine Learning Algorithms and Natural Language*, IJIRSET 14(4):8772–8777. "NewsGuard" system named in conclusion; LR/SVM/RF/NB/DT/CNN/LSTM/GPT/fuzzy logic, TF-IDF, POS tagging; dataset unnamed. **High** (all technique markers incl. NewsGuard/TF-IDF/POS/fuzzy verified in full text) | **Not downloaded — OA but host blocked**: journal is open-access; PhilArchive copy https://philarchive.org/archive/KMURTV returned HTTP 403 to curl (also .pdf variant). DOI: 10.15680/IJIRSET.2025.1404418 | — | — |
| 43 | Farhangian, Ensina, Cavalcanti & Cruz (2025) *DRES: Fake news detection by dynamic representation and ensemble selection*, EMNLP 2025, pp.20023–20041. LIAR/COVID/George McIntire (GM), text-only dynamic representation+ensemble selection, ML+DL representations. **High** | Downloaded OA (ACL Anthology https://aclanthology.org/2025.emnlp-main.1013.pdf; DOI 10.18653/v1/2025.emnlp-main.1013; arXiv:2509.16893) | `papers/Farhangian-2025-DRES.pdf` | 5,000,469 B, %PDF ✓ |
| 44 | Dinges, Fiedler, Al-Hamadi, Bershadskyy & Weimann (2026) *Buyer–Seller-Deception-Game Dataset: A new comprehensive dataset for facial expression based deception detection in economic contexts*, Intelligent Systems with Applications 29:200636. Buyer-Seller-Deception-Game + high-stakes Real-life Trial; OpenFace AU / CNN AU predictors (MobileNetV3/TL-SWIN etc. per brief), gaze/head-pose/prosody (6DRepNet/L2CS/OpenSMILE per brief), RF/SVM/MLP/GBT. **High** | **Not downloaded — OA (gold, CC BY 4.0 per Crossref/OpenAlex/DOAJ) but host blocked**: ScienceDirect PDF endpoint for PII S2667305326000116 returned HTTP 403 to curl; Elsevier API 406 without key. DOI: 10.1016/j.iswa.2026.200636 (https://doi.org/10.1016/j.iswa.2026.200636); DOAJ: https://doaj.org/article/ad769085c82d46ec90ba3171a7aaf78e | — | — |
| 45 | Abdulhai, Cheng, Shrivastava, Jaques, Gal & Levine — *Evaluating & Reducing Deceptive Dialogue From Language Models with Multi-turn RL*. House Showing / Nutrition / Charity / Deal or No Deal; GPT-3.5-turbo, GPT-4o-mini, Llama-3.1, Gemma-2, Mistral. **High**. Note: not anonymous on arXiv (submitted 16 Oct 2025, arXiv:2510.14318); 2026 = ICLR 2026 workshop listing. Filename uses first author + brief year. | Downloaded OA (https://arxiv.org/pdf/2510.14318) | `papers/Abdulhai-2026-Evaluating-Reducing-Deceptive-Dialogue.pdf` | 1,443,320 B, %PDF ✓ |
| 46 | Kretschmar, Laurito, Maiya & Marks — *Liars' Bench: Evaluating Lie Detectors for Language Models*. LIARS' BENCH, 72,863 examples, 7 datasets; LLM-as-Judge / self-evaluation / unrelated-question classifier (UQC) / linear probes. **High** (arXiv:2511.16035, v1 Nov 2025, v2 8 Jan 2026) | Downloaded OA (https://arxiv.org/pdf/2511.16035) | `papers/Kretschmar-2026-Liars-Bench.pdf` | 1,870,164 B, %PDF ✓ |
| 47 | Xu, Zhang, Yeh, Dhamala, Dia, Gupta & Li (2026) *LH-Deception: Simulating and Understanding LLM Deceptive Behaviors in Long-Horizon Interactions*, ICLR 2026. Synthetic long-horizon multi-task simulation, Interpersonal Deception Theory types, independent LLM deception auditor, Claude Sonnet-4 least deceptive (0.214). **High** (arXiv:2510.03999) | Downloaded OA (ICLR proceedings PDF) | `papers/Xu-2026-LH-Deception.pdf` | 1,052,610 B, %PDF ✓ |

## Notes
- Only legally open-access PDFs were fetched (arXiv, ACL Anthology, ICLR proceedings). No paywall bypass.
- #42 and #44 are open-access in principle; retry via a normal browser download from the DOI/PhilArchive links above should succeed — automated curl was blocked (403), which is a bot block, not a paywall.
- Brief-year vs arXiv-year discrepancies (#45, #46, #47) are noted above; filenames follow the brief's year for batch consistency.


===== datasets-batchA.md =====

# Datasets Batch A/3 — deception-detection

Downloaded: 16 | Gated/blocked: 1 | Not found: 1 | Skipped >500MB: 0 whole datasets (Fakeddit images/comments skipped, text downloaded) | Total downloaded size: 869,582,828 bytes (869.6 MB / 0.810 GiB)

Only publicly available sources used (author/UCI/Figshare-mirror/GitHub/HuggingFace/Dropbox-mirror/Drive-public). No login/paywall bypass. Each dataset folder has README.md with source/license/files. File types/sizes verified with `file`, zip/tar listings, and line counts where applicable.

| Dataset | Slug | Status | Size (bytes) | Size (MB) | Source | License |
|---|---|---|---:|---:|---|---|
| LIAR | `liar` | downloaded | 1,013,571 | 1.01 | https://www.cs.ucsb.edu/~william/data/liar_dataset.zip | Research only (original sources retain copyright) |
| SMS Spam Collection | `sms-spam-collection` | downloaded | 203,415 | 0.20 | https://archive.ics.uci.edu/dataset/228/sms+spam+collection (zip: https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip) | CC BY 4.0 (UCI) |
| Enron-Spam | `enron-spam` | downloaded | 15,642,124 | 15.64 | Original: https://www2.aueb.gr/users/ion/data/enron-spam/ ; public GitHub mirror used: https://github.com/MWiechmann/enron_spam_data | GPL-3.0 (mirror repo); original research use |
| Zenodo COVID Fake News (Banik 2020) | `zenodo-covid-fake-news` | gated | 0 | 0.00 | https://zenodo.org/records/4282522 (DOI 10.5281/zenodo.4282522) | CC BY (per OpenAIRE/Zenodo record) |
| Rashkin-Politifact (Truth of Varying Shades) | `rashkin-politifact` | downloaded | 670,629 | 0.67 | Author page https://homes.cs.washington.edu/~hrashkin/factcheck.html (original Google Drive links now 404); cleaned public mirror used: https://github.com/UTCID/SentimentOfFakeNewsData DataInputs/TVS-P.xlsx | Not stated / research use |
| FakeNewsNet (incl. GossipCop + PolitiFact) | `fakenewsnet` | downloaded | 44,081,906 | 44.08 | https://github.com/KaiDMML/FakeNewsNet (dataset/*.csv) | Not stated / research; complete social data not redistributable per Twitter/publisher rights |
| PHEME | `pheme` | downloaded | 226,075,784 | 226.08 | Figshare https://figshare.com/articles/dataset/PHEME_dataset_for_Rumour_Detection_and_Veracity_Classification/6392078 and /4010619 ; Figshare ndownloader returned 403/202 bot-block, so public Dropbox mirror cited in literature used: https://www.dropbox.com/s/j8x105s60ow997f/all-rnr-annotated-threads.zip?dl=0 | CC BY 4.0 |
| ISOT Fake News | `isot-fake-news` | downloaded | 43,329,604 | 43.33 | https://onlineacademiccommunity.uvic.ca/isot/2022/11/27/fake-news-detection-datasets/ (News-_dataset.zip) | Unknown / research use |
| Fakeddit | `fakeddit` | downloaded | 276,891,762 | 276.89 | https://github.com/entitize/Fakeddit -> Google Drive folder https://drive.google.com/drive/folders/1jU7qgDqU1je9Y0PMKJ_f31yXRo5uWGFm (all_samples) | Research use; Reddit content terms apply |
| Fake-or-Real News | `fake-or-real-news` | downloaded | 11,878,108 | 11.88 | https://github.com/joolsa/fake_real_news_dataset (fake_or_real_news.csv.zip) | Not stated |
| Kaggle Fake News | `kaggle-fake-news` | downloaded | 123,773,131 | 123.77 | Kaggle competition https://www.kaggle.com/c/fake-news/data (login-gated); public GitHub mirror used: https://github.com/sameer-at-git/Fake-news-Classification-using-Naive-Bayes-and-Logistic-Regression (kaggle_fake_train/test.csv) | Kaggle competition terms; mirror license not stated |
| Fake Job Posting (EMSCAD) | `fake-job-posting` | downloaded | 50,043,721 | 50.04 | EMSCAD / Kaggle https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction ; public GitHub mirror used: https://raw.githubusercontent.com/abbylmm/fake_job_posting/main/data/fake_job_postings.csv | Not stated / research use |
| Database of Non-fiction Tales | `database-of-non-fiction-tales` | notfound | 0 | 0.00 | No authoritative public source found in search (phrase appears in secondary papers without dataset link) | Unknown |
| Open-domain Deception | `open-domain-deception` | downloaded | 183,908 | 0.18 | https://web.eecs.umich.edu/~mihalcea/downloads.html#OpenDeception (openDeception.2015.tar.gz) | GPL (Mihalcea downloads page) |
| Cross-cultural Deception | `cross-cultural-deception` | downloaded | 346,793 | 0.35 | https://web.eecs.umich.edu/~mihalcea/downloads.html#CrossCulturalDeception (crossCulturalDeception.2014.tar.gz) | GPL (Mihalcea downloads page); UniDecor notes no usage restrictions mentioned |
| Deceptive Opinion Spam (Chicago hotel) | `deceptive-opinion-spam` | downloaded | 1,172,634 | 1.17 | https://myleott.com/op_spam_v1.4.zip (Ott et al.) | CC BY-NC-SA 3.0 |
| LIAR-PLUS | `liar-plus` | downloaded | 8,707,285 | 8.71 | https://github.com/Tariq60/LIAR-PLUS (dataset/tsv/{train2,val2,test2}.tsv) | Research only (see upstream-README.md) |
| TAPACO (TaPaCo) | `tapaco` | downloaded | 65,568,453 | 65.57 | Zenodo https://doi.org/10.5281/zenodo.3707949 (tapaco_v1.0.zip 32,213,126 B - NOT huge; Zenodo 403-blocked this IP); HuggingFace public mirror used: https://huggingface.co/datasets/community-datasets/tapaco all_languages parquet | CC BY 2.0 |

## Blocked / not found — access instructions

- **Zenodo COVID Fake News**: public CC BY record, but Zenodo 403-blocked this network IP ('unusual traffic'). From an unblocked browser/IP open https://zenodo.org/records/4282522 and download `COVID Fake News Data.csv` (1.1 MB) into `datasets/zenodo-covid-fake-news/`.
- **Database of Non-fiction Tales**: no authoritative public download found; needs exact citation/DOI from literature list before acquiring — not substituted.
- **Fakeddit images/comments**: skipped (>500MB; images ~113.6 GB). Text/metadata TSVs downloaded. Image file: https://drive.google.com/file/d/1cjY6HsHaSZuLVHywIxD5xQqng33J5S2b/view ; comments folder: https://drive.google.com/drive/folders/150sL4SNi5zFK8nmllv5prWbn0LyvLzvo
- **TAPACO**: original Zenodo zip is 32.2 MB (not huge); Zenodo blocked, so HF all_languages parquet (65.6 MB) downloaded instead.
- **PHEME**: Figshare downloader bot-blocked (403/202); Dropbox mirror zip (226 MB) downloaded instead.
- **Rashkin-Politifact**: author Drive links dead (404); UTCID cleaned TVS-P.xlsx mirror downloaded instead.
- **FakeNewsNet**: minimal CSVs only; full social/article data requires Twitter API + crawl scripts per repo (rights restrictions).


===== datasets-batchB.md =====

# Datasets Batch B/3

Downloaded: 15/18 entries; Skipped: 3 (2 gated CT-FAN, 1 Kaggle-login Egyptian Football). All <500MB, public, no login/paywall bypass. Archives unextracted, pickles not loaded (execution-risk).

| Name | Slug | Status | Size | Source | License |
|---|---|---|---|---|---|
| COVID-19 Fake News (Constraint) | covid19-fake-news | downloaded | 2.51 MB | GitHub public mirror diptamath/covid_fake_news data/ (official: parthpatwa/CONSTRAINT-AAAI2021, CodaLab 26655) | MIT (mirror repo); dataset research use, cite Patwa et al. 2020 |
| LIAR-New | liar-new | downloaded | 4.94 MB | HuggingFace ComplexDataLab/liar-new-snapshot-20231031a2-openai (Pelrine et al. 2023, Zenodo/GitHub ComplexData-MILA/MitigateMisinfo) | Not stated on HF card; MIT for MitigateMisinfo code; research use |
| CT-FAN-22 | ct-fan-22 | skipped-gated | - | Zenodo 10.5281/zenodo.6508748 | Restricted research-only, Data Sharing Agreement via Google Form on record |
| CT-FAN-21 | ct-fan-21 | skipped-gated | - | Zenodo records/4714517 | Restricted research-only, signed agreement to fakenewstask@gmail.com |
| Chinese Rumor Dataset | chinese-rumor | downloaded | 57.94 MB | GitHub thunlp/Chinese_Rumor_Dataset (author, Tsinghua) | No license stated; research use |
| Celebrity Dataset | celebrity | downloaded | 1.04 MB | Author site web.eecs.umich.edu/~mihalcea/downloads/fakeNewsDatasets.zip (Perez-Rosas et al. 2018) | GPL per HF polsci/celebrity-fake-news card; cite COLING 2018 |
| FakeNewsAMT | fakenewsamt | downloaded | 1.04 MB | Author site web.eecs.umich.edu/~mihalcea/downloads/fakeNewsDatasets.zip | GPL per HF card for companion set; cite COLING 2018 |
| WEIBO2 / Weibo21 | weibo21 | downloaded (Weibo21; no distinct WEIBO2 found) | 3.39 MB | GitHub kennqiang/MDFEND-Weibo21 data/ (Nan et al. CIKM 2021; 9,128, 9 domains) | No license stated; note some papers say email author for complete multimodal version - this is text pkl splits |
| Twitter15 | twitter15 | downloaded | 12.06 MB | GitHub gszswork/Twitter15_16_dataset (Ma et al. 2017 rumdetect2017) | No license stated; Twitter ToS - IDs/source tweets only |
| Twitter16 | twitter16 | downloaded | 12.06 MB | GitHub gszswork/Twitter15_16_dataset | No license stated; Twitter ToS |
| Constraint (COVID Hindi/English) | constraint-covid-hindi-english | downloaded | 40.58 MB | English: diptamath mirror; Hindi: GitHub mohit19014/Hindi-Hostility-Detection-CONSTRAINT-2021 (official, Bhardwaj et al.) | Hindi: research-only per repo README; English MIT mirror |
| Egyptian Football News | egyptian-football-news | skipped-kaggle-login | - | Kaggle Fake News football, Shawky El-Gendy (~42k tweets) | Kaggle terms, login required; no public mirror found |
| Syrian War Fake News (FA-KES) | syrian-war-fa-kes | downloaded | 1.62 MB | Zenodo records/2607278 FA-KES-Dataset.csv (Abu Salem et al. 2019) | CC BY (per OpenAIRE/Zenodo) |
| Indian Fake News (IFND) | indian-fake-news-ifnd | downloaded | 11.67 MB | GitHub sonalgarg174/Dataset IFND.csv (author Garg/Sharma 2021) | Research only per author README |
| Dezinfo SK | dezinfo-sk | downloaded-via-public-mirror | 10.10 MB | PyPI FakeNewsClassifier 0.0.22 sdist (author Matej Koren; Kaggle original matejkore/dezinfo-sk-fake-news-dataset login-gated) | Apache-2.0 (author GitHub xkoren10/BP-2022-23); dataset in package |
| Russia-Ukraine War Fake News | russia-ukraine-war | downloaded-substitute | 2.49 MB | GitHub metunlp/MiDe22 (multi-event incl. Russia-Ukraine war, EN+TR tweets, 2020-22); no canonical labelled RU-UA fake-news set found (RUWA unlabelled, no public link found) | MIT |
| French Fake News Detector | french-fake-news-detector | downloaded | 7.39 MB | HuggingFace FrancophonIA/FrenchFakeNewsDetector | Not stated on HF card |
| Health Misinformation (CoAID) | health-misinformation-coaid | downloaded-substitute | 4.15 MB | GitHub cuilimeng/CoAID (COVID-19 Healthcare Misinformation, Cui & Lee 2020) - generic name, canonical choice | No license stated; research use |

## Notes / access instructions for skipped
- CT-FAN-22: Zenodo 6508748 restricted; submit Data Sharing Agreement via Google Form on record.
- CT-FAN-21: Zenodo 4714517 restricted; sign agreement, email fakenewstask@gmail.com.
- Egyptian Football: Kaggle login, search 'Fake News football' Shawky El-Gendy; no HF/GitHub/author mirror found.
- Ambiguous names resolved as: WEIBO2->Weibo21 (no distinct WEIBO2), Russia-Ukraine->MiDe22 subset, Health Misinformation->CoAID. Flagged as substitutes in table.
- Celebrity/FakeNewsAMT and Twitter15/16 share one archive each (contains both). COVID/Constraint English overlap by design (duplicate listing).


===== datasets-batchC.md =====

# Datasets Batch C/3 — 2026-12-24

Public/no-login only; gated datasets recorded with access instructions, not bypassed. Limit: skip >500MB.
Folders: `~/workspace/deception-detection/datasets/<slug>/` each with README.md (source/license/size/access).

**Counts (14 entries): downloaded 7 · gated/not-public 5 · skipped 2 · notfound 0**

| Name (slug) | Status | Size | Source | License / access |
|---|---|---|---|---|
| Filipino Fake News (`filipino-fake-news`) | downloaded | 1,313,458 B zip (full.csv 3.6MB, 3,206 samples) | huggingface.co/datasets/jcblaise/fake_news_filipino (gated=false) | HF license unknown; GitHub GPL-3.0 |
| Chicago Hotel Reviews (`chicago-hotel-reviews`) | downloaded (partial: 2011 positive subset) | 818,564 B (gzip/tar despite .zip name, op_spam_v3, 800 reviews) | aclanthology.org/attachments/P11-1032.Datasets.zip; original myleott.com/op_spam 404 | CC BY-NC-SA 3.0; full v1.4 =1,600 reviews unavailable from dead site |
| Spanish Fake News Corpus (`spanish-fake-news-corpus`) | downloaded | 2,036,369 B (971 items, train/dev/test xlsx) | github.com/jpposadas/FakeNewsCorpusSpanish | CC-BY-4.0 |
| US 2016 Presidential Election fake news (`us-2016-presidential-election-fake-news`) | downloaded (BuzzFeedNews interpretation; name is ambiguous) | 59,945 B (1,627 posts, Sep 2016) | github.com/BuzzFeedNews/2016-10-facebook-fact-check | none stated; BS-Detector & ISOT Kaggle versions are login-gated, not downloaded |
| Real-life Trial Dataset (`real-life-trial-dataset`) | downloaded | 248,760,721 B zip, 121 clips (61 lie/60 truth), sha256 dfa2476e…a9921dc verified | web.eecs.umich.edu/~mihalcea/downloads/ (Michigan, NOT Miami) | no explicit license; research use, cite Pérez-Rosas et al. ICMI 2015 |
| Miami University Deception Detection Database / MU3D (`miami-university-deception-detection-database`) | gated | 320 videos (not downloaded) | sc.lib.miamioh.edu handle 2374.MIA/6067 | sign usage agreement, email E. Paige Lloyd emilypaigelloyd@gmail.com; academic only, no redistribution |
| Opinion Spam Dataset (`opinion-spam-dataset`) | skipped — duplicate | — | = Deceptive Opinion Spam Corpus = Chicago Hotel Reviews above | CC BY-NC-SA 3.0; downloaded once under chicago-hotel-reviews |
| George McIntire fake news (`george-mcintire-fake-news`) | downloaded | 8,732,485 B zip (CSV 23MB uncompressed) | github.com/GeorgeMcIntire/fake_real_news_dataset | none stated; article copyright with publishers. Duplicates other batch's fake-or-real-news if present |
| Buyer-Seller-Deception-Game (`buyer-seller-deception-game`) | gated / not yet public | 500 videos, planned ~1000 (not downloaded) | ovgu-nit.github.io/deception/databases/GAME/; doi:10.1016/j.iswa.2026.200636 | release planned, free for academic use; contact dmitri.bershadskyy@ovgu.de |
| EmotioNet (`emotionet`) | gated (+ >500MB) | ~975k–1M images (not downloaded) | cbcsl.ece.ohio-state.edu/dbform_emotionet.html | access form/approval, institutional research only, no for-profit/redistribution |
| AffectNet (`affectnet`) | gated (+ >500MB) | >1M images, full ~122GB (not downloaded) | mohammadmahoor.com/pages/databases/affectnetplus/ + request form | signed license agreement, PI-eligible; original superseded by AffectNet+; unofficial mirrors not used |
| House Showing / Charity / Deal or No Deal dialogue (`house-showing-charity-deal-or-no-deal`) | skipped (>500MB) | repo 396MB compressed, 2.02GB uncompressed, 9,417 files (verified via GitHub API) | github.com/abdulhaim/deceptive_dialogue (arXiv:2510.14318) | no license stated; obtain via git clone / sparse-checkout |
| LIARS' BENCH (`liars-bench`) | gated | 72,863 examples originally; HF card now 101,420 (not downloaded) | huggingface.co/datasets/Cadenza-Labs/liars-bench (gated=auto) | CC BY 4.0 but HF login + accept conditions (canary/do-not-train) required |
| Synthetic long-horizon deception benchmark, Yang Xu 2026 / LH-Deception (`lh-deception-yang-xu-2026`) | downloaded — correction: it IS released | 2,472,620 B zip (code+configs+paper; synthetic task streams, not static labels) | github.com/deeplearning-wisc/LongHorizonDeception; arXiv:2510.03999, ICLR 2026 | Apache-2.0 |

## Notes
- All downloaded archives verified with `unzip -l`/`tar tzf`/`file` and sha256 recorded in each folder README.
- Chicago/Opinion Spam are the same corpus; Real-life Trial (Michigan) and MU3D (Miami University) are different datasets despite the brief's parenthetical.
- Total downloaded in this batch: ~264MB (dominated by Real-life Trial 249MB).

