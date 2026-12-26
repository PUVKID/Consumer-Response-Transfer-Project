# Round 6 · Small-sample calibration and held-out evaluation

<!-- portfolio-doc-nav:start -->

[Project overview](../README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&view=doc&file=en%2Fdocs%2Fround6.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

[한국어](../../6%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md)

<!-- portfolio-doc-nav:end -->

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 5](round5.md#user-content-reading-level-1) · [Next: 7](round7.md#user-content-reading-level-1) · [한국어 · 같은 수준](../../6%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We used small samples from each location to estimate mean offsets, then compared predictions on held-out data. | We estimated one offset for each of 12 location–model pairs. Evaluating each pair before and after calibration gave 24 held-out result rows. We kept the global models and data split fixed and resampled the calibration and evaluation sets separately within each location and condition. A positive RMSE difference (before minus after calibration) indicates lower error after calibration. All 12 conditional 95% intervals included zero. |

**Meaning.** This does not test new participants or uncertainty from global-model refitting. It is exploratory calibration after round 5.

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 5](round5.md#user-content-reading-level-2) · [Next: 7](round7.md#user-content-reading-level-2) · [한국어 · 같은 수준](../../6%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | Each location contributes 582 rows split into 116 calibration and 466 evaluation rows: 348 calibration and 1,398 evaluation rows overall. |
| **Inputs and processing** | Location-specific mean-error offsets are added to four fixed round-5 models; no new global models are fitted. |
| **Output** | We estimated one offset for each of 12 location–model pairs. Evaluating each pair before and after calibration gave 24 held-out result rows. We kept the global models and data split fixed and resampled the calibration and evaluation sets separately within each location and condition. A positive RMSE difference (before minus after calibration) indicates lower error after calibration. All 12 conditional 95% intervals included zero. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 5](round5.md#user-content-reading-level-3) · [Next: 7](round7.md#user-content-reading-level-3) · [한국어 · 같은 수준](../../6%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | The calibration and evaluation sets are disjoint. We resampled each set separately by stratum, keeping the global models and split fixed, to estimate conditional intervals for the RMSE difference. |
| **Input contract** | Location-specific mean-error offsets are added to four fixed round-5 models; no new global models are fitted. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **[calibrate.py](../../6차/calibrate.py)** | `save` L10–11, `main` L12–50 | Public portability adaptation |
| **[verify_calibration.py](../../6차/verify_calibration.py)** | `main` L4–27 | Byte-identical |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

### Exact source settings

| Module | Line | Constructor / seed |
| :---: | :--- | :--- |
| **calibrate.py** | L9 | SEED=20261206 |

<details>
<summary><strong>Complete fixed-design fields</strong></summary>

| File | Field | Exact value |
| :---: | :--- | :--- |
| **결과/固定設定.json** | seed | 20261206 |
| **결과/固定設定.json** | base_models | "unchanged 5차 models; no model retraining or selection" |
| **결과/固定設定.json** | base_training_rows | 51022 |
| **결과/固定設定.json** | base_training_countries | 60 |
| **결과/固定設定.json** | sample | "5차 existing condition-matched subset, 582 rows per country" |
| **결과/固定設定.json** | split | "within country and condition: SHA256 rank of seed:country:row_index; round(0.20*n) calibration, remainder evaluation" |
| **결과/固定設定.json** | adaptation | "one offset per model and country = calibration mean(observed - frozen_prediction); no clipping" |
| **결과/固定設定.json** | bootstrap.draws | 2000 |
| **결과/固定設定.json** | bootstrap.strata | "country × condition; calibration and test independently resampled" |
| **결과/固定設定.json** | bootstrap.includes | "calibration offset and test-sample uncertainty" |
| **결과/固定設定.json** | bootstrap.excludes | "global model refitting, new split or new country draws" |
| **결과/固定設定.json** | scope | "exploratory follow-up designed after seeing 5차 results; not a newly blinded external test; no causal or country-market representativeness claim" |
| **결과/固定設定.json** | stop_rule | "one fixed split and 12 mean offsets; no optimize-until-positive loop" |

</details>

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 5](round5.md#user-content-reading-level-4) · [Next: 7](round7.md#user-content-reading-level-4) · [한국어 · 같은 수준](../../6%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | This adds calibration to round-5 transfer predictions by assigning separate roles to the existing sample. |
| **Evidence** | We estimated one offset for each of 12 location–model pairs. Evaluating each pair before and after calibration gave 24 held-out result rows. We kept the global models and data split fixed and resampled the calibration and evaluation sets separately within each location and condition. A positive RMSE difference (before minus after calibration) indicates lower error after calibration. All 12 conditional 95% intervals included zero. |
| **Failure / limit** | This exploratory calibration follows round 5. The intervals are conditional on the selected split and frozen global models, with no adjustment for multiple comparisons. All 12 intervals include zero and do not establish either improvement or equivalence. |

<div id="reading-level-5"></div>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 5](round5.md#user-content-reading-level-5) · [Next: 7](round7.md#user-content-reading-level-5) · [한국어 · 같은 수준](../../6%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-5)

| Technical decision | Evidence / boundary |
| :--- | :--- |
| **Data unit** | Each location contributes 582 rows split into 116 calibration and 466 evaluation rows: 348 calibration and 1,398 evaluation rows overall. |
| **Exact settings** | The calibration and evaluation sets are disjoint. We resampled each set separately by stratum, keeping the global models and split fixed, to estimate conditional intervals for the RMSE difference. |
| **Inference** | This exploratory calibration follows round 5. The intervals are conditional on the selected split and frozen global models, with no adjustment for multiple comparisons. All 12 intervals include zero and do not establish either improvement or equivalence. |

### Original aggregate artifacts

| Artifact | Bytes | SHA-256 |
| :--- | ---: | :--- |
| **[결과/固定設定.json](../../6차/결과/固定設定.json)** | 1010 | `ffb4bef3f1f5d3c51eb76e3e36cc08336372bb2859d7d9b1ae830f4d2073f601` |
| **[결과/差分不確実性.json](../../6차/결과/差分不確実性.json)** | 4811 | `631a10ee0fbc57faae61ca8d42c37cbfae220d00555d5c1b0da9e53e2fd1075d` |
| **[결과/補正値.json](../../6차/결과/補正値.json)** | 2090 | `d14b80dffefeb7680590d4697e336c72f10adaad600baf3ab1426f8a7f7a59f7` |
| **[결과/評価.json](../../6차/결과/評価.json)** | 6998 | `e4b3cb48b42d9a4f6f15ff3225de223319188f39ebfc5a11a4861f6b7bc5481b` |
| **[결과/재계산검증.json](../../6차/결과/재계산검증.json)** | 653 | `de5f1b28d6e8e9b21c1457a9a40f84a72448b9be02a286751dcb677809d148a7` |

Aggregate files above are byte-identical to the selected local originals. Read full precision in the linked files; rounded explanatory numbers do not replace them.

Publication checks cover source equality, arithmetic and documentation, not a new scientific run.

### Exact source settings

| Module | Line | Constructor / seed |
| :---: | :--- | :--- |
| **calibrate.py** | L9 | SEED=20261206 |

<details>
<summary><strong>Complete fixed-design fields</strong></summary>

| File | Field | Exact value |
| :---: | :--- | :--- |
| **결과/固定設定.json** | seed | 20261206 |
| **결과/固定設定.json** | base_models | "unchanged 5차 models; no model retraining or selection" |
| **결과/固定設定.json** | base_training_rows | 51022 |
| **결과/固定設定.json** | base_training_countries | 60 |
| **결과/固定設定.json** | sample | "5차 existing condition-matched subset, 582 rows per country" |
| **결과/固定設定.json** | split | "within country and condition: SHA256 rank of seed:country:row_index; round(0.20*n) calibration, remainder evaluation" |
| **결과/固定設定.json** | adaptation | "one offset per model and country = calibration mean(observed - frozen_prediction); no clipping" |
| **결과/固定設定.json** | bootstrap.draws | 2000 |
| **결과/固定設定.json** | bootstrap.strata | "country × condition; calibration and test independently resampled" |
| **결과/固定設定.json** | bootstrap.includes | "calibration offset and test-sample uncertainty" |
| **결과/固定設定.json** | bootstrap.excludes | "global model refitting, new split or new country draws" |
| **결과/固定設定.json** | scope | "exploratory follow-up designed after seeing 5차 results; not a newly blinded external test; no causal or country-market representativeness claim" |
| **결과/固定設定.json** | stop_rule | "one fixed split and 12 mean offsets; no optimize-until-positive loop" |

</details>

### Recorded evaluation metrics

**Lower MAE/RMSE/Brier is better.** Rows are protocol- and denominator-specific; rounded values below retain original full precision in the linked JSON. Especially in round 8, conditional_users and conditional_stress are different estimands.

| Model | Location / dataset | Sample | Protocol / variant | n | MAE | RMSE | Brier |
| :---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| **Mean** | 한국 | held-out test | frozen | 466 | 3.34940286 | 3.45492905 | — |
| **Mean** | 한국 | held-out test | mean_offset | 466 | 2.91327512 | 3.41286259 | — |
| **Ridge** | 한국 | held-out test | frozen | 466 | 3.08712839 | 3.29196592 | — |
| **Ridge** | 한국 | held-out test | mean_offset | 466 | 2.75325849 | 3.31774555 | — |
| **RandomForest** | 한국 | held-out test | frozen | 466 | 3.11724178 | 3.3231189 | — |
| **RandomForest** | 한국 | held-out test | mean_offset | 466 | 2.79255877 | 3.34573988 | — |
| **MLP** | 한국 | held-out test | frozen | 466 | 3.090346 | 3.29637455 | — |
| **MLP** | 한국 | held-out test | mean_offset | 466 | 2.77117477 | 3.32581826 | — |
| **Mean** | 중국 | held-out test | frozen | 466 | 3.09874068 | 3.23262048 | — |
| **Mean** | 중국 | held-out test | mean_offset | 466 | 2.81200977 | 3.13107315 | — |
| **Ridge** | 중국 | held-out test | frozen | 466 | 3.0984528 | 3.27187326 | — |
| **Ridge** | 중국 | held-out test | mean_offset | 466 | 2.75476484 | 3.10418591 | — |
| **RandomForest** | 중국 | held-out test | frozen | 466 | 3.10356349 | 3.29315489 | — |
| **RandomForest** | 중국 | held-out test | mean_offset | 466 | 2.77480103 | 3.13527681 | — |
| **MLP** | 중국 | held-out test | frozen | 466 | 3.08187736 | 3.26016279 | — |
| **MLP** | 중국 | held-out test | mean_offset | 466 | 2.76249243 | 3.11376674 | — |
| **Mean** | 일본 | held-out test | frozen | 466 | 3.38586943 | 3.49904314 | — |
| **Mean** | 일본 | held-out test | mean_offset | 466 | 3.36813675 | 3.48976904 | — |
| **Ridge** | 일본 | held-out test | frozen | 466 | 3.25809284 | 3.45939461 | — |
| **Ridge** | 일본 | held-out test | mean_offset | 466 | 3.29192026 | 3.46716476 | — |
| **RandomForest** | 일본 | held-out test | frozen | 466 | 3.27214918 | 3.47507679 | — |
| **RandomForest** | 일본 | held-out test | mean_offset | 466 | 3.31896152 | 3.48579707 | — |
| **MLP** | 일본 | held-out test | frozen | 466 | 3.25664427 | 3.46781688 | — |
| **MLP** | 일본 | held-out test | mean_offset | 466 | 3.30877691 | 3.47667426 | — |
