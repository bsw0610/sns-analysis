# Classifier Baseline Evaluation

**Current evaluation date**: 2026-07-30

**Gold dataset**: `data/output/gold_standard_192_normalized.csv` (189 rows + 3 supplemental rows; multi-label)

**Predictions**: `data/output/sentiment_classified_hybrid.csv` (SHA-256 `f273c9306507804a`, v2.0.0, **unchanged**)

**Evaluation script**: `evaluate_v2_hybrid_192.py`, which writes its raw scoring
report to `data/output/baseline_gold192_generated.md`. That report is a generated
artifact excluded from Git; the tables in sections 1 to 5 below are the same
figures, transcribed and translated for this document.

This document holds the authoritative Gold 192 result together with the error
analysis first written for the earlier 189-row evaluation. The two are kept in
one place because the classifier produces **identical predictions for the 189
shared rows** in both corpora, so that analysis still describes the current
result. Sections that report the superseded 189-row figures are labelled as
historical.

---

## 1. Evaluation Conditions

- Gold rows: 192 / matched predictions: **192** (0 missing)
- Deferred rows (`要検討=1`): 0 (the original 11 were already excluded from the 189-row dataset)
- Threshold: `MIN_PRIMARY_SCORE = 1.8` (unchanged from v2)

### Gold-label distribution (192 rows)

The Japanese category names are preserved because they are dataset labels.

| Category | Gold count | Share |
|---|---:|---:|
| 交換・取引 | 54 | 28.1% |
| 中立 | 48 | 25.0% |
| 欲望・執着 | 36 | 18.8% |
| 喜び・満足 | 33 | 17.2% |
| 焦り・競争 | 27 | 14.1% |
| 不満・怒り | 14 | 7.3% |
| 情報共有 | 5 | 2.6% |
| **Total assigned labels** | **217** | |

Labels per post:

- 0 labels (= `中立`): 48 rows
- 1 label: 120 rows
- 2 labels: 23 rows
- 3 labels: 1 row

---

## 2. Criterion 2: Multi-label Evaluation

The prediction set contains every category whose `category_scores` value is at least 1.8. An empty set is treated as `中立`.

### Multi-label results

| Category | Gold | Predicted | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 不満・怒り | 14 | 32 | 10 | 22 | 4 | 0.312 | 0.714 | **0.435** |
| 焦り・競争 | 27 | 7 | 5 | 2 | 22 | 0.714 | 0.185 | **0.294** |
| 交換・取引 | 54 | 46 | 43 | 3 | 11 | 0.935 | 0.796 | **0.860** |
| 欲望・執着 | 36 | 30 | 15 | 15 | 21 | 0.500 | 0.417 | **0.455** |
| 喜び・満足 | 33 | 42 | 23 | 19 | 10 | 0.548 | 0.697 | **0.613** |
| 情報共有 | 5 | 6 | 1 | 5 | 4 | 0.167 | 0.200 | **0.182** |
| 中立 | 48 | 64 | 35 | 29 | 13 | 0.547 | 0.729 | **0.625** |
| **Micro average** | 217 | 227 | 132 | 95 | 85 | 0.581 | 0.608 | **0.595** |
| **Macro average** | | | | | | 0.532 | 0.534 | **0.495** |

**Exact prediction-set match: 103/192 = 0.536**

---

## 3. Criterion 1: Lenient Primary-label Evaluation

A prediction is counted as correct when the single v2 primary label is included in the Gold label set.

### Lenient results

| Category | Gold | Predicted | TP | FP | FN | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 不満・怒り | 14 | 20 | 8 | 12 | 6 | 0.400 | 0.571 | **0.471** |
| 焦り・競争 | 27 | 7 | 5 | 2 | 22 | 0.714 | 0.185 | **0.294** |
| 交換・取引 | 54 | 45 | 43 | 2 | 11 | 0.956 | 0.796 | **0.869** |
| 欲望・執着 | 36 | 23 | 11 | 12 | 25 | 0.478 | 0.306 | **0.373** |
| 喜び・満足 | 33 | 29 | 16 | 13 | 17 | 0.552 | 0.485 | **0.516** |
| 情報共有 | 5 | 4 | 0 | 4 | 5 | 0.000 | 0.000 | **0.000** |
| 中立 | 48 | 64 | 35 | 29 | 13 | 0.547 | 0.729 | **0.625** |
| **Micro average** | 217 | 192 | 118 | 74 | 99 | 0.615 | 0.544 | **0.577** |
| **Macro average** | | | | | | 0.521 | 0.439 | **0.450** |

**Lenient hit rate: 118/192 = 0.615** (95% CI 0.546–0.683)

---

## 4. Recalculation of the Composition and Confidence Intervals in Specification Section 2-3

| Category | Measured share | Specification 2-3 | 95% CI (normal approximation) | Specification 2-3 | Result |
|---|---:|---:|---|---|---|
| 交換・取引 | 28.1% | 28.1% | 21.8 – 34.5% | 21.8 – 34.5% | ✓ |
| 中立 | 25.0% | 25.0% | 18.9 – 31.1% | 18.9 – 31.1% | ✓ |
| 欲望・執着 | 18.8% | 18.8% | 13.2 – 24.3% | 13.2 – 24.3% | ✓ |
| 喜び・満足 | 17.2% | 17.2% | 11.9 – 22.5% | 11.9 – 22.5% | ✓ |
| 焦り・競争 | 14.1% | 14.1% | 9.1 – 19.0% | 9.1 – 19.0% | ✓ |
| 不満・怒り | 7.3% | 7.3% | 3.6 – 11.0% | 3.6 – 11.0% | ✓ |
| 情報共有 | 2.6% | 2.6% | 0.4 – 4.9% | 0.4 – 4.9% | ✓ |

**Result: every value in Section 2-3 was reproduced.**

---

## 5. Difference from the 189-row Evaluation

| Metric | 189 rows | 192 rows | Difference |
|---|---:|---:|---:|
| Lenient micro F1 | 0.576 | 0.577 | +0.001 |
| Lenient macro F1 | 0.451 | 0.450 | -0.001 |
| Multi-label micro F1 | 0.594 | 0.595 | +0.001 |
| Multi-label macro F1 | 0.496 | 0.495 | -0.001 |

All three supplemental rows have only `交換・取引` as their Gold label. **Two of the three are predicted `交換・取引`; the third is predicted `中立`.** The change against the 189-row evaluation is therefore `交換・取引` TP +2 and FN +1, and `中立` FP +1. Every other category is unchanged.

> **Correction, 2026-09-07.** This paragraph previously stated that v2 predicts `交換・取引` for all three rows and that the only change was TP +3. That was asserted rather than measured, and it is wrong. The figures above were read from the preserved Gold and prediction files; the report generator now derives them instead of asserting them, and `test_evaluation_report.py` fails if the old assumption returns.

> **Correction, 2026-09-16.** The commit that carried the correction above reported the singleton totals as moving 116/73/84 to 118/74/85. The true positives and false positives are right; the false negatives are not. Under the lenient criterion every Gold label the single prediction did not cover is a false negative, so the totals are **116/73/98** at 189 rows and **118/74/99** at 192 — 217 Gold label occurrences less 118 true positives is 99. The figures in the tables of this document were always computed that way and did not change. The derivation added with that commit had the same omission, counting a false negative only when the prediction missed the Gold set entirely; it now follows the same rule as the tables, and `test_evaluation_report.py` checks the generated report rather than the helper alone.

Predictions for the existing 189 rows differ by **0 rows** between the old and hybrid corpora. The v2 classifier is deterministic.

---

---

## 6. Category-level Findings

> These findings were measured on the 189 shared rows. Because the classifier
> returns the same predictions for those rows in the old and hybrid corpora,
> the error patterns below also apply to the Gold 192 result. Individual counts
> and F1 values in this section are the 189-row figures; the authoritative
> metrics are in sections 2 and 3.
>
> The example sentences in this section are synthetic. The collected posts are
> not published, so each example was written to receive the same prediction and,
> where one is shown, the same score as the Gold row it stands in for. `gold=` is
> the label of that row.

### 6.1 交換・取引: the only category near operational quality (F1 0.87)

Precision is 0.953 (95% CI [0.845, 0.987]); 41 of 43 predictions are correct. The relatively strong weighting of `exchange_header` at 3.0 and `structured_pair` at 2.2 contributes to this result.

There are still 10 false negatives. The Gold data includes direct examples of the `\b交換\b` issue identified in the audit:

```text
gold=[交換・取引]  pred=中立(score 0.00)
「@<user> 手持ちの星柄と交換していただけたら助かります」
```

`と交換して` does not satisfy `\b`, and it does not match `交換して(?:ください|下さい)`, so the post receives score 0 and falls into `中立`.

```text
gold=[交換・取引]  pred=中立(score 0.00)
「余ったシートを定価で買い取っていただけませんか」
```

`買取|買い取り` does not match `買い取って`.

### 6.2 焦り・競争: the largest weakness (recall 0.185)

Only **5 of 27** Gold rows are recovered (95% CI [0.082, 0.367]). The other 22 receive these primary labels:

| v2 label | Count |
|---|---:|
| 不満・怒り | 9 |
| 中立 | 5 |
| 喜び・満足 | 5 |
| 欲望・執着 | 2 |
| 情報共有 | 1 |

`焦り・競争` is the third-largest Gold category at 14.3%, while v2 assigns it to 3,255 of the 109,037 posts (3.0%) in the corpus this section was measured on. On the current 110,918-post hybrid corpus the figure is 3,272 (2.9%). The audit estimated that multi-label counting would increase this category by 1.74×; in the Gold dataset, the effective gap is 4.8×.

Recall remains 0.185 under multi-label evaluation. This confirms that the cause is missing rules, not only the threshold.

False-negative examples:

```text
gold=[焦り・競争]  pred=中立(0.00)
「まだ開店前なのに、お店の前に人が並び始めました」
   -> 「並び始めました」 does not match `並んで|並ぶ`

gold=[不満・怒り, 焦り・競争]  pred=中立(0.00)
「きょうも棚は空っぽ、一枚も無い。別のお店も回ってみる」

gold=[焦り・競争]  pred=中立(0.00)
「ずっと品薄だから、柄を選ばず手に取る人が増えていそう」
   -> 「品薄」 is not in the dictionary
```

### 6.3 情報共有: zero true positives under the lenient criterion

The five Gold rows and four predictions do not overlap under the lenient criterion: P=R=F1=0.000. The multi-label criterion recovers one row.

| Gold | v2 prediction | Example (synthetic) |
|---|---|---|
| 情報共有 | 中立(0.00) | 駅前の雑貨店が、今週だけ文具コーナーを広げているそうです |
| 情報共有 | 中立(0.00) | ②駅ビルの文具売り場 立体シールが少しだけありました |
| 情報共有 | 中立(0.45) | ＼シールの**新作情報**が公開✨／ 来月は12種類が加わるそうです |
| 情報共有+喜び満足 | 喜び・満足(2.35) | かわいい柄が揃ってた✨ **入荷** ロフト ハンズ |
| 情報共有 | 中立(1.50) | きょうはどこも売っていませんでした。見回りの報告でした |

All four primary `情報共有` predictions are false positives and are labeled as `喜び・満足` or `欲望・執着` in Gold:

```text
gold=[喜び・満足]  pred=情報共有  「通販で再入荷していたので、勢いで注文しちゃった！」
gold=[喜び・満足]  pred=情報共有  「再入荷の日は寝坊したけど、一枚だけ残っていて嬉しい」
gold=[欲望・執着]  pred=情報共有  「県内でシールの目撃情報はありませんか？」
```

Expressions such as `再入荷` and `目撃情報` trigger the category based on word presence rather than the speaker's intent. A post about successfully buying a restocked product is a joy post, not necessarily inventory information.

> The category has only n=5 and a 95% CI of [0.036, 0.624]. Its performance is therefore **indeterminate in this evaluation**. A dedicated additional sample is required.

### 6.4 中立: 28 of 63 predictions are incorrect (44.4%)

| Direction | Count |
|---|---:|
| v2=`中立`, Gold is active (**false neutral**) | **28** |
| v2 is active, Gold=`中立` (false positive) | 13 |

The 28 false-neutral rows have these Gold labels, counted with overlap: `欲望・執着` 8, `交換・取引` 7, `焦り・競争` 5, `情報共有` 4, `喜び・満足` 4, and `不満・怒り` 3.

Of these rows, **18 have score 0.00**, meaning that no rule fires. The remaining 10 have a score between 0 and 1.8 and do not reach the threshold.

> Audit Section 1 estimated a 64% error rate from a 50-row neutral sample. The Gold data measures **44.4%**. The audit estimate was too high, although more than four in ten v2 neutral predictions are still incorrect. A rough estimate of the effective neutral share is 41.4% × 0.556 ≈ **23%**.

Examples of score-0.00 false-neutral posts:

```text
gold=[欲望・執着]  「お花モチーフの新しい柄も出して〜」
gold=[欲望・執着]  「文具メーカーとのコラボで新柄が出ないかな」
gold=[欲望・執着]  「@<user> 次の抽選こそご縁がありますように」
gold=[喜び・満足]  「ついに一枚、手に入れてしまった…」
gold=[喜び・満足]  「スマホケースに気泡を入れずに貼ることに成功」
gold=[不満+焦り]   「いまの売り場は辛すぎる、見かけたら奇跡」
```

The rules omit indirect desire expressions such as `出して〜`, `出ないかな`, and `ますように`, as well as alternative expressions of achievement such as `手に入れてしまった` and `成功`.

---

---

## 7. Validating and Correcting Claims from the Audit

### 7.1 Correction: restoring the documented priority does not improve accuracy

Audit Section 2 marked the missing priority behavior from Guide Section 6 as P0. Testing the change against Gold shows that **it does not improve accuracy**.

Of the 189 rows, 31 exceed the threshold for at least two categories, and 15 would change under the documented priority:

| Outcome | Count |
|---|---:|
| Priority makes the row correct (v2 incorrect → documented priority correct) | 3 |
| Priority makes the row incorrect (v2 correct → documented priority incorrect) | 4 |
| Correct under both | 1 |
| Incorrect under both | 7 |

The net effect is −1 row. Priority reversals mainly promote `不満・怒り`, but only 14 Gold rows have that label and the category is already overpredicted, with 12–22 false positives.

The issue remains a mismatch between documentation and implementation, but it should be reduced from P0 to P2 as an accuracy fix. The changed subset is only n=15, so this conclusion is also uncertain.

### 7.2 Correction: the confidence label is informative

Audit Section 4.3 questioned assigning medium confidence to neutral posts with no evidence. In the Gold data, confidence is monotonic with accuracy:

| Confidence | Rows | Lenient accuracy |
|---|---:|---:|
| High | 44 | **0.886** |
| Medium | 119 | 0.597 |
| Low | 26 | **0.231** |

The design remains unintuitive for score-zero neutral rows, but confidence is useful as a selection signal. Restricting use to high-confidence rows gives 0.886 accuracy. The audit claim is withdrawn.

### 7.3 Confirmation: v2 is not significantly better than v1

| Classifier | Lenient hits | 95% CI |
|---|---:|---|
| v2 (current) | 116/189 = **0.614** | [0.543, 0.680] |
| v1 (legacy) | 111/189 = **0.587** | [0.516, 0.655] |

The difference is +2.7 percentage points. An exact McNemar/binomial test with 26 v2-only correct rows and 21 v1-only correct rows gives **p = 0.560**.

There is no evidence that the v2 rewrite improved accuracy. This supports the audit finding that 31.2% of labels changed without validation.

### 7.4 Confirmation: missing dictionary coverage is the main error source

Among the 73 single-label errors:

| Missing pattern | Matching errors among 73 |
|---|---:|
| desire and negation forms (`〜たい`, `ますように`, `ないかな`, `ほしい`) | 19 |
| exchange (`\b` does not fire) | 8 |
| inflection (past tense, `すぎ`, stem changes) | 6 |
| missing terms (`品薄`, `抽選`, `流通`, `目撃情報`) | 5 |

A row can match more than one pattern, so the counts do not sum to 73.

---

---

## 8. Revised Improvement Priorities

The priorities below incorporate the measured Gold results. **The classifier code was not modified.**

| Priority | Target | Evidence |
|---|---|---|
| **P0** | Redesign the `焦り・競争` rules | Recall 0.185. The third-largest Gold category (27/192 = 14.1%; 14.3% of the 189 rows) is almost entirely missed; multi-label output does not help. |
| **P0** | Add indirect desire forms (`〜出して`, `出ないかな`, `ますように`, `〜たい`, `ほしい`) | Present in 19 of 73 errors and the largest source of false-neutral rows. |
| **P0** | Fix `\b交換\b` in `classify_sns_rule_based.py:129` | Present in 8 of 73 errors; score-zero misses appear in Gold. |
| **P1** | Classify `情報共有` by speaker intent rather than word presence | All four primary predictions are wrong; `再入荷` and `目撃情報` attract joy and desire posts. |
| **P1** | Reduce overprediction of `不満・怒り` | Precision 0.400, or 0.312 under multi-label evaluation; 12–22 false positives. |
| **P1** | Generalize inflection handling | Six of 73 errors plus many false-neutral rows. |
| **P1** | Add missing terms (`品薄`, `抽選`, `流通`, `買い取って`, `並び始め`) | Five of 73 errors. |
| **P2** | Move to multi-label output | Micro F1 +0.018 and macro F1 +0.045. The benefit is limited, but 12.7% of Gold rows are multi-label. |
| **P2** | Implement the Guide Section 6 priority | Net −1 correct row; useful only for documentation consistency. |
| **Do not change** | Confidence labels | Measured accuracy is monotonic: high 0.886, medium 0.597, low 0.231. |

---

## 9. Measurement Limitations

1. **n=192.** The overall hit-rate 95% CI is approximately ±0.07 (118/192, 0.546–0.683); category-level intervals are wider.
2. **`情報共有` n=5 and `不満・怒り` n=14.** These categories require stratified additional samples.
3. **Eleven deferred rows were excluded.** Seven were noted as advertising and two as off-topic. This suggests that advertising remains in the 109,037-post corpus (7/200 ≈ 3.5%). Excluding these rows may make the measured accuracy higher than practical deployment accuracy.
4. The Gold dataset reflects one annotator, the repository owner, who labelled all 192 rows by hand. Inter-annotator agreement was not measured.
5. Gold 192 is not a simple random sample of the 110,918-post hybrid corpus. It
   is the 189-row sample drawn from the older 109,037-post corpus plus three
   supplemental rows. The same annotator labelled those three, but no record
   remains of when or under which procedure.

---

## 10. Historical: the 189-row Baseline (2026-07-28)

> **Historical status:** the section below records the evaluation of
> 2026-07-28 against `data/output/gold_standard_labeled_189of200.csv`, scored
> with the predictions in `data/output/sentiment_classified_2511-2604.csv`.
> Its scoring script, `evaluate_v2_against_gold.py`, has been superseded by
> `evaluate_v2_hybrid_192.py` and removed from the repository. Interpretive
> wording such as "near operational quality" records the view at that stage;
> the current presentation does not claim a fixed operational F1 threshold.

### 10.1 Conditions

| Item | Value |
|---|---|
| Sampling frame | 109,037 rows in `sentiment_classified_2511-2604.csv` |
| Sampling method | Simple random sample: `random.Random(20260728).sample(frame, 200)` |
| Exclusions before sampling | All IDs in `random_sample_100_202511_202604.csv`; 83 were present in the frame |
| Sample size | 200 |
| **Deferred: `要検討=1`** | **11 rows, excluded from evaluation** |
| **Evaluated rows** | **189**, matched predictions 189/189, 0 missing |
| Threshold | `MIN_PRIMARY_SCORE = 1.8` (unchanged from v2) |

All Gold-data consistency checks passed:

- label values are `0` or `1`; only the 11 deferred rows contain empty labels
- the `中立` column equals “all six active categories are 0” for all 189 rows
- no duplicate `post_id`

### Gold-label distribution (189 rows)

The Japanese category names are preserved because they are dataset labels.

| Category | Gold count | Share |
|---|---:|---:|
| 交換・取引 | 51 | 27.0% |
| 中立 | 48 | 25.4% |
| 欲望・執着 | 36 | 19.0% |
| 喜び・満足 | 33 | 17.5% |
| 焦り・競争 | 27 | 14.3% |
| 不満・怒り | 14 | 7.4% |
| 情報共有 | 5 | 2.6% |
| **Total assigned labels** | **214** | |

Labels per post: 48 rows with 0 labels (= `中立`), 117 with 1, 23 with 2, and 1 with 3. **Multi-label rows account for 12.7%** (24/189).

> **Caution:** only five Gold rows have the `情報共有` label. The confidence interval is extremely wide, so this evaluation cannot support a definitive conclusion about that category.

---

### 10.2 Baseline metrics as reported at the time

| Metric | Value |
|---|---:|
| **Lenient micro F1** | **0.576** |
| **Multi-label micro F1** | **0.594** |
| Lenient macro F1 | 0.451 |
| Multi-label macro F1 | 0.496 |
| Lenient hit rate | 0.614 [0.543, 0.680] |
| Exact prediction-set match | 0.534 [0.463, 0.604] |

The large gap between macro and micro F1 (0.451 vs 0.576) indicates highly uneven performance. The classifier is close to usable only for `交換・取引`.

| Category | Lenient F1 | Status |
|---|---:|---|
| 交換・取引 | 0.872 | Near operational quality |
| 中立 | 0.631 | Overpredicted; more than 40% incorrect |
| 喜び・満足 | 0.516 | Needs improvement |
| 不満・怒り | 0.471 | Overpredicted; precision 0.400 |
| 欲望・執着 | 0.373 | Needs improvement |
| 焦り・競争 | 0.294 | **Barely functional**; recall 0.185 |
| 情報共有 | 0.000 | **Indeterminate**; n=5, requires more samples |
