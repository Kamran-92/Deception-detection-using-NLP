# Gap Direction — How Others Used This Topic, and Where We Move

Date: 2026-12-26. Based on: Rohit's 47-paper literature sheet (2021–2026), this repo's
`04_Research_Gap/` investigations (2026-12-24), and a fresh web search on 2026-12-26.
Absence in these searches is evidence, not proof of absence. Re-search before submission.

**Topic (fixed):** Evaluating Heterogeneous Model Disagreement for Error Detection and
Selective Abstention in Deception Classification Under Cross-Construct Shift.

---

## 1. How people have used this topic — 5 patterns

### Pattern A: Bigger classifier, same dataset, accuracy only (saturated — do not repeat)
Most of the 47 papers: BERT/RoBERTa/CNN/LSTM/GPT on LIAR (37/47 use LIAR) or ISOT,
reporting accuracy/F1 in-domain. Ensembles and hybrids (BERT+RF, CNN-LSTM, fuzzy hybrids)
are also done repeatedly. This is **not** a gap.

### Pattern B: Fuse transformer + psycholinguistic features (done — architecture is not novelty)
- Salminen et al. (2025): LIWC features and transformers for fake reviews, run separately;
  hybrid integration named as future work.
- X-FRAME (2025), H-FuseNet (2026), IJETAE HDLF (2026): RoBERTa + LIWC-style features
  fused (concatenation / cross-attention) into **one** classifier. Cross-dataset tests and
  calibration sometimes included. But branches are fused before classification, so
  **branch disagreement is never measured** and there is **no abstention**.

### Pattern C: Single-model uncertainty / abstention in misinformation (done)
- Pelrine et al. (EMNLP 2023): GPT-4 uncertainty, refusing impossible examples, LIAR-New.
  Disagreement with RoBERTa analysed post-hoc, never used as the abstention selector.
- Qazi et al. (Sci Rep 2026): LLM selective accuracy / abstention-friendly accuracy on claims.
- Zaghouani (InDor@LREC 2026): position paper proposing conformal abstention +
  disagreement modelling + calibration — **framework only, no empirical validation**.

### Pattern D: Ensemble disagreement abstention in fake news (closest — partially done)
- CAWE-X (IJAIML 2026, low-assurance venue, "illustrative" results): 4 TF-IDF learners
  (NB, LR, SVM, RF), calibrated, abstains when confidence is low **or learners split 2–2**.
  LIAR + FakeNewsNet, risk–coverage in-domain, cross-dataset AUC only.
  Missing: transformer branch, psycholinguistic branch, selective results on the *unseen*
  construct, and a confidence-only selector compared at **matched coverage** — so the
  *incremental* value of disagreement is never isolated.

### Pattern E: Adjacent fields prove the mechanism, not our setting
- Cross-model disagreement improves uncertainty/selective prediction for LLMs
  (ICLR 2026, cross-family LLM disagreement; AUROC and risk–coverage gains).
- Disagreement/trust scores can beat confidence as a *replacement* score
  (Jiang et al. 2018; Schirmer et al. 2023), but in NLP OOD selective prediction
  nothing consistently beat MaxProb (Varshney et al. 2022). So the answer for us
  might be "no" — that null is publishable if measured cleanly.
- Cross-corpus calibration collapse is now measured: Raman et al. (2026) show ECE rising
  from ~0.01–0.02 in-domain to 0.23–0.49 under transfer (LIAR/McIntire/ISOT).
  "Nobody checks calibration under shift" is therefore **false** and must not be claimed.
- Cross-domain deception gap is established (Panda & Levitan; UniDecor): models trained
  on one deception corpus generalise poorly to others.

## 2. What nobody in these searches did — the gap

No paper found combines **all** of these at once:

| Ingredient | Done separately? | In our exact combination? |
|---|---|---|
| Independent heterogeneous branches (transformer vs psycholinguistic/stylometric, **not fused**) | Fusion yes; independent branches for disagreement no | **Gap** |
| Disagreement measured per example (label mismatch, \|p1−p2\|, JS divergence) | CAWE-X (homogeneous TF-IDF only) | **Gap** |
| Abstention selector = disagreement, compared vs confidence-only at **matched coverage** | No matched-coverage incremental test found | **Gap** |
| Selective risk–coverage measured on an **unseen construct** (reviews ↔ claims ↔ fake news) | CAWE-X selective results in-domain only | **Gap** |
| Homogeneous-ensemble control (same architecture, different seeds) | Not in deception abstention work found | **Gap** |
| Leakage-cleaned protocol (dedupe, drop ISOT `subject`/source artefacts, split-overlap removal) | Rare; ISOT leakage usually ignored | **Gap** |
| Threshold chosen on source only → threshold-transfer failure measured on target | Proposed (Zaghouani), not measured here | **Gap** |
| Weak-branch confound controlled (disagreement may just flag the weak branch's errors) | Raised by Salminen/Ali & Hanan results, not controlled | **Gap** |
| Selective prediction on **deceptive reviews** specifically | No peer-reviewed empirical paper found | **Gap** |

## 3. The gap statement we will move into

> On leakage-cleaned cross-construct transfer (deceptive reviews ↔ political claims ↔
> fake-news articles), does disagreement between independently trained heterogeneous
> branches (transformer vs psycholinguistic/stylometric, plus TF-IDF views) improve
> error identification (AUROC/AUPRC for incorrect predictions) and selective
> risk–coverage **beyond** (a) confidence alone and (b) confidence + homogeneous-ensemble
> disagreement, at matched coverage — and does a source-chosen abstention threshold
> transfer to the unseen construct?

This is a **measurement contribution**, not a new architecture. That framing is what
makes it defensible.

## 4. How we will run the experiment (locked design)

1. **Constructs:** Deceptive Opinion Spam (deception by design) ↔ LIAR (claim veracity)
   ↔ Fake-or-Real News (article veracity). ISOT only leakage-cleaned, as sanity check.
2. **Branches (independent, no fusion):** RoBERTa/DistilBERT; psycholinguistic/stylometric
   features + RF/LR; TF-IDF LR; calibrated TF-IDF SVM.
3. **Homogeneous control:** 2–3 transformers, different seeds, same ensemble size logic.
4. **Scores:** disagreement (label mismatch, |p1−p2|, JS divergence, vote share) vs
   confidence (1−MSP, entropy, margin) vs combined logistic stack trained on
   **source validation only**.
5. **Protocol:** train on one construct, test on the others (all directions) +
   in-domain; dedupe and remove split overlaps before splitting; text only, no metadata.
6. **Metrics:** accuracy/macro-F1; error-detection AUROC/AUPRC; AURC and selective risk
   at 50/70/80/90/95% coverage (**matched coverage** across selectors); ECE/Brier;
   achieved vs target coverage/risk for source-chosen thresholds; bootstrap 95% CIs,
   multi-seed.
7. **Confound checks:** condition on which branch is right (weak-branch analysis);
   length-stratified results; LIAR label-mapping sensitivity (drop ambiguous middle).

## 5. Claims we may / may not make

- ✅ "None of the 47 reviewed studies evaluated disagreement-based abstention."
- ✅ "No paper found in our searches tests the incremental value of heterogeneous-branch
  disagreement over confidence, at matched coverage, on an unseen deception construct."
- ❌ "First to use abstention / calibration / hybrid models for deception detection."
- ❌ "Disagreement beats confidence" — until our own matched-coverage results show it.

## 6. Kill criteria (pre-registered)

- Combined selector ≤ confidence-only within CI on ≥2 transfer directions, **or**
- Homogeneous disagreement matches heterogeneous disagreement
→ heterogeneity claim is dead; pivot to reporting the null + calibration/threshold-transfer
analysis. A clean null still answers the research question.

## 7. Key sources

- Pelrine et al., EMNLP 2023, DOI 10.18653/v1/2023.emnlp-main.395
- CAWE-X, IJAIML 2026, DOI 10.51483/IJAIML.2896 (low assurance — treat numbers as illustrative)
- Raman et al., IJSWIS 2026, DOI 10.4018/IJSWIS.424691 (cross-corpus calibration collapse)
- Zaghouani, InDor@LREC 2026, aclanthology.org/2026.indor-1.7 (framework, no experiments)
- Salminen et al., J. Marketing Analytics 2025, DOI 10.1057/s41270-025-00393-8
- Cross-model disagreement for UQ, ICLR 2026 (OpenReview)
- Panda & Levitan, cross-domain deception performance gap; UniDecor, arXiv:2306.02827
- Full prior investigation: `04_Research_Gap/branch-disagreement-novelty.md` (18-paper table)

## 8. Update 2026-12-26 — Google Scholar + this week/month check

Searched directly on Google Scholar (2026-12-26, "Since 2026" filter, relevance + sort-by-date;
Scholar shows year only, so December publication could not be confirmed for its top items)
and on the web/arXiv for December 2026. This is **beyond** Rohit's 47-paper CSV.

### Google Scholar results
- `heterogeneous model disagreement selective abstention deception classification`:
  ~692 results since 2026 (~7,580 unfiltered). Top items are adjacent, not on-topic:
  DAUNT (ensemble disagreement, fraud), Heterogeneity-aware selective prediction
  (Jiao et al. 2026), Learning to Defer (LLM safety). None is deception classification.
- `"selective abstention" deception detection`: ~125 since 2026; top results are general
  selective-prediction theory/LLM abstention, not deception detection.
- `"model disagreement" "error detection" deception OR fake news`: only **3 results since
  2025** (~13 unfiltered), none on-topic (closest: disagreement for AI-generated code errors).
- `branch disagreement psycholinguistic transformer deception`: ~48 since 2026. Closest:
  DeBERTa + psycholinguistic features for impression-management responding; multimodal
  ensemble fake-news (Sci Rep 2026); MMFFM fake-review fusion retaining disagreement cases;
  multi-view nutrition misinformation (psycholinguistic + transformer, majority voting,
  not disagreement abstention).

Conclusion from Scholar: **no clearly on-topic paper combining heterogeneous/branch
disagreement with selective abstention specifically for deception classification**
appeared in top results. The gap in §3 stands, as far as these searches can show.

### New this week/month (adjacent upgrades that change our design)
- **SPAR (arXiv:2612.39637, 23 Dec 2026):** heterogeneous peers decide accept/abstain for a
  focal VLM; *structured* peer agreement (focal isolation vs peer ambiguity) beats scalar
  mean disagreement on AURC, including under model-family + dataset shift.
  → Design upgrade: record disagreement structure (which branch is isolated), not only a
  single scalar score.
- **Knowing When to Ask (arXiv:2612.31608, announced 22 Dec 2026):** multi-LLM disagreement
  beat verbalized confidence at matched coverage (0.87 vs 0.80 at 80%), but the advantage
  did **not** survive held-out threshold selection.
  → Design lock: thresholds from source validation only; report threshold transfer honestly.
- **Disagreeing for All the Wrong Reasons (arXiv:2611.37730, Nov 2026):** in simulations,
  disagreement alone captured 13–65 points fewer errors than entropy at a 10% review budget.
  → Design lock: entropy/MSP are strong baselines; disagreement must earn its place
  incrementally (combined vs confidence-only), exactly as in §3–§4.
- **Cross-Model Disagreement as a Label-Free Correctness Signal (arXiv:2603.25450, 2026):**
  verifier-model surprise flags confident LLM errors (MMLU AUROC 0.75 vs entropy 0.59).
  Adjacent mechanism evidence; not deception, not cross-construct.

None of these closes our gap; all three December/November items make the experiment
design stricter. Re-run this Scholar check before submission — the field is moving weekly.
