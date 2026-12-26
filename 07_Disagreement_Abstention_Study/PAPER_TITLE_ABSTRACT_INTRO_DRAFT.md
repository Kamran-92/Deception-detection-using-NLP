# Title, Abstract, Introduction Draft
Pattern studied from Prof. Muzammil Khan's shared JIAP publication
("Creation of Digital High-Pass Filters for Biomedical Imaging Using
Mathematical Functions", Ciulla 2026): title = [What is done] for
[application] using [method]; abstract opens with contribution, enumerates
outputs, states applications, ends with caveat + code. We adopt the clear
title formula and enumeration, but keep problem→gap→method→result structure
because the shared abstract has no gap statement or quantitative results —
a tough reviewer would flag that.

## Recommended title
**Knowing When to Say "I Don't Know": Heterogeneous Model Disagreement for
Selective Abstention in Deception Classification Under Cross-Construct Shift**

Alternatives:
1. When Models Disagree: Selective Abstention for Deception Detection
   Across Unseen Deception Types
2. Heterogeneous Branch Disagreement as an Error Signal for Selective
   Abstention in Cross-Construct Deception Classification
3. Evaluating Heterogeneous Model Disagreement for Error Detection and
   Selective Abstention in Deception Classification Under Cross-Construct
   Shift (original topic title)

## Abstract (draft)
Deception classifiers are usually evaluated on the same type of deception
they were trained on, yet deployed systems face new types: political
statements, fake reviews, and fake news differ in style, intent, and label
meaning. We ask whether disagreement among independent, heterogeneous
models can tell a system when to abstain under such cross-construct shift.
We train three independent branches — a fine-tuned RoBERTa transformer, a
word TF-IDF logistic regression, and a stylometric random forest — on one
construct and test on the others, covering all nine train–test directions
across LIAR, Deceptive Opinion Spam, and Fake-or-Real News, with
leakage-cleaned, text-only data. Disagreement scores (vote share, pairwise
divergence, structured isolation) are compared against confidence-only
selectors at matched coverage, with a homogeneous-ensemble control,
source-only threshold selection, three seeds, and bootstrap confidence
intervals. Cross-construct accuracy falls to near chance in most
directions, showing that in-domain scores overstate deployment readiness.
Disagreement alone does not beat confidence; however, combining
disagreement with confidence improves error detection in six of nine
cells, with gains concentrated where confidence collapses under severe
shift. Source-chosen abstention thresholds transfer poorly, achieving
63–94% coverage against an 80% target. We conclude that heterogeneous
disagreement is a conditional, not universal, abstention signal: most
valuable exactly when the deception type changes. Code and results are
publicly available.

## Introduction outline
1. Hook: a detector trained on fake reviews meets political lies —
   accuracy collapses, but it still answers confidently.
2. Problem: false ≠ lying (belief/intent); labels capture textual
   veracity, so confident wrong answers carry ethical cost → abstention.
3. Gap: 47 reviewed studies (2021–2026), 37 on LIAR, none evaluate
   disagreement-based abstention; prior abstention work is single-model
   or homogeneous; no matched-coverage incremental test on unseen construct.
4. Idea: independent different-type branches see different clues; their
   disagreement may signal error beyond confidence.
5. Contributions (enumerated, professor-style):
   1. Leakage-cleaned 3×3 cross-construct protocol.
   2. Heterogeneous vs homogeneous disagreement comparison.
   3. Matched-coverage disagreement-vs-confidence evaluation with CIs.
   4. Threshold-transfer measurement; conditional-value finding.
6. Roadmap sentence.

## Professor's own pattern (Prof. Muzammil Khan, University of Swat)
Verified own papers: "Predicting and Preventing Crime: A Crime Prediction
Model Using San Francisco Crime Data by Classification Techniques"
(Complexity 2022); "Student's Performance Prediction Model and Affecting
Factors Using Classification Techniques" (Educ. Inf. Technol. 2022);
"Proposing Sentiment Analysis Model Based on BERT and XLNet for Movie
Reviews" (Multimedia Tools Appl. 2024); "News Recommendation
Systems—Accomplishments, Challenges & Future Directions" (IEEE Access 2020).

- Title: long (10–16 words), descriptive not clever; gerund opening
  (Predicting/Proposing/Understanding) or task noun phrase; formula
  [task/model] + using/based on + [technique] + for/in + [domain/data];
  domain always explicit; method acronyms kept, no coined names.
- Abstract: problem-first sentence → propose/develop model → named
  algorithms + dataset → comparative results with headline numbers →
  practical-benefit closing sentence.
- Introduction: textbook definition of field/technique → importance/
  applications → narrow to domain/dataset → gap → "main goal is to
  propose…" No anecdote/question hook.

## Title in professor's formula (recommended for submission to him)
**Evaluating Heterogeneous Model Disagreement for Selective Abstention in
Deception Classification Using Cross-Construct Evaluation Techniques**

Shorter alternative in same formula:
**Selective Abstention in Deception Classification Based on Heterogeneous
Model Disagreement Under Cross-Construct Shift**

## Abstract opening in his pattern
"Deception classification is difficult when the type of deception changes;
a model trained on fake reviews may fail on political statements or fake
news while still answering confidently. This study proposes a selective
abstention approach based on disagreement among heterogeneous models…"
then named branches/datasets, headline results, benefit closing:
"…can help moderation systems send uncertain cases for human verification
instead of making confident wrong decisions."
