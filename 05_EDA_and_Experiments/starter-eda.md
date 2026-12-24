# Deception Detection — Starter EDA (checked 24 Dec 2026)

I checked five of the downloaded datasets directly (inside their zip files, nothing moved or loaded into your Space) so your first experiment starts from verified data, not the manifest alone.

## What I found

| Dataset | Rows | Labels | Median words | Data problems found |
|---|---:|---|---:|---|
| LIAR (train / valid / test) | 10,240 / 1,284 / 1,267 | 6-way: pants-fire → true | 16–17 | 17 duplicate statements in train; 5 statements overlap train↔valid, 4 train↔test |
| Deceptive Opinion Spam | 1,600 | Perfectly balanced: 400 deceptive + 400 truthful, in both positive and negative polarity | 128 | Only 4 duplicate texts; no empty rows |
| SMS Spam | 5,574 | 4,827 ham / 747 spam (13.4% spam) | 12 | 415 duplicate messages |
| Fake or Real News | 6,335 | 3,164 FAKE / 3,171 REAL | 597 | 36 empty texts, 276 duplicate texts, one text is 20,891 words |
| ISOT Fake News | 23,481 fake + 21,417 true | Binary | ~360 | **630 empty fake texts; 6,032 duplicate fake texts** (25.7% of the fake set); see leakage warning below |

## The one warning that matters: ISOT can cheat

In ISOT, the `subject` field separates the classes almost perfectly by construction — fake articles carry subjects like `News`, `politics`, `left-news`, `Government News`, while true articles carry only `politicsNews` and `worldnews`. If `subject` (or source-style artefacts like datelines) ever enters your features, a model can score near-perfectly without learning anything about deception. Combined with 25.7% duplicate fake texts, ISOT accuracy numbers are easy to inflate and hard to defend. Use it, if at all, with `subject` dropped, duplicates removed before splitting, and results reported as a sanity check — never as your headline result.

## A distinction worth fixing before you model

Your Space is about **deception** (intent to mislead), but most of the downloaded datasets measure neighbouring things:

- **Deceptive Opinion Spam** is the only one of the five that is deception by design: writers were instructed to deceive. Balanced, clean, medium-length text. This is your best first experiment.
- **LIAR** measures claim *veracity* (PolitiFact ratings), not intent. A false claim is not automatically a deceptive one. Keep the 6-way labels or collapse carefully and say which you did.
- **Fake or Real News / ISOT** measure fake-news classification, with the duplicate/leakage problems above.
- **SMS Spam** measures spam, not deception. Useful for pipeline practice only.

## Recommended first run

1. **Deceptive Opinion Spam** — TF-IDF + Logistic Regression baseline, stratified split, report accuracy + F1 per class. Balanced data means accuracy is honest here.
2. **LIAR** — same baseline on the provided train/valid/test splits (drop the 9 overlapping statements first), 6-way and collapsed-binary versions side by side.
3. Only then compare a transformer (e.g. BERT/DistilBERT) against those baselines — so any improvement is measured, not assumed.

That gives you a defensible baseline table before touching the other 33 datasets, and it keeps the deception-vs-veracity distinction clean from day one.

*Method note: counts above were computed from the downloaded files themselves on 24 Dec 2026. Duplicate counts use lowercased, whitespace-normalised text. Nothing was uploaded to the Space.*
