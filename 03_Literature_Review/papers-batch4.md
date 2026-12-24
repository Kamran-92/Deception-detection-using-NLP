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
