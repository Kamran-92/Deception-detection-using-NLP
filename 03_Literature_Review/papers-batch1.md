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
