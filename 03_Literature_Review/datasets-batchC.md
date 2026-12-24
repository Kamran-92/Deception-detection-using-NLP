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
