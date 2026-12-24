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
