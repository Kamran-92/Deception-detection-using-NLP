# Disagreement & Selective Abstention Study

**Chosen topic (2026-12-26):** Evaluating Heterogeneous Model Disagreement for Error Detection and Selective Abstention in Deception Classification Under Cross-Construct Shift

This folder turns the earlier gap/novelty work in `04_Research_Gap/` into an executable study. It does not replace that work — read `04_Research_Gap/branch-disagreement-novelty.md` first for the narrowed, defensible claim and kill criteria.

## Narrowed research question

On leakage-cleaned cross-construct transfer (deceptive reviews ↔ political claims ↔ fake news), does heterogeneous branch disagreement improve error identification and selective risk–coverage **beyond** (a) transformer confidence alone and (b) confidence + homogeneous-ensemble disagreement, at matched coverage?

## Design decisions inherited from this repo

- Primary constructs for the first run: **Deceptive Opinion Spam, LIAR, Fake-or-Real News** (per `05_EDA_and_Experiments/starter-eda.md`).
- **ISOT is a leakage trap** (25.7% duplicate fake texts; `subject` near-perfectly separates classes). Use only leakage-cleaned (dedupe before splitting, drop `subject`/source artefacts) as a sanity check, never as the headline result. This supersedes the ISOT-as-main-construct option in `RESEARCH_PLAN.md`.
- Core heterogeneous branches: transformer (RoBERTa/DistilBERT) + psycholinguistic/stylometric model, kept **independent** (no fusion before classification) so disagreement can be measured. TF-IDF LR and calibrated SVM are additional heterogeneous views.
- Homogeneous control is mandatory: same-architecture different-seed disagreement.
- Selectors compared at **matched coverage**: confidence-only vs disagreement-only vs combined.
- Thresholds/calibration fit on source validation only. No target labels.
- **Kill criteria (pre-registered):** combined selector ≤ confidence-only within CI on ≥2 transfer directions, or homogeneous disagreement matches heterogeneous → heterogeneity claim is dead; report the null + calibration analysis or pivot.

## Contents

- `RESEARCH_PLAN.md` — full plan: RQs, hypotheses, models, scores, metrics, ablations, timeline.
- `PAPER_OUTLINE.md` — paper structure, tables/figures checklist.
- `code/src/metrics.py` — disagreement scores, confidence baselines, risk–coverage/AURC, selective risk, source-only threshold transfer (tested on toy data).
- `code/requirements.txt`
- `data/` — literature (47 papers) and dataset-EDA tables extracted from the Literature_Details spreadsheet.

## Next step

Pilot: TF-IDF LR + calibrated SVM + stylometric RF trained on LIAR, tested in-domain and on Deceptive Opinion Spam. Check whether disagreement ranks errors better than confidence. Then add the transformer branch.
