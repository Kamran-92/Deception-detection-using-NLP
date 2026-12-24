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
