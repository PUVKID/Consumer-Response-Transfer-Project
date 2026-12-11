<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../4%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md">한국어</a> &nbsp; · &nbsp; <a href="round4.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&amp;view=doc&amp;file=en%2Fdocs%2Fround4.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Round 4 · Purchase-intention permutation controls

[한국어](../../4차/docs/차수설명.md)

<a id="reading-level-1"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 3](round3.md#reading-level-1) · [Next: 5](round5.md#reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We tested whether round-1 prediction patterns also appear after permuting outcomes. | There are 57×4×5=1,140 fits, nine aggregate comparisons and 171 permutation RMSE differences. |

**Meaning.** Interpretation depends on exchangeability and fixed folds; this is not a multiplicity-adjusted confirmatory causal or country-difference test.

<a id="reading-level-2"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 3](round3.md#reading-level-2) · [Next: 5](round5.md#reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | Nineteen outcome permutations were applied to each of the three round-1 datasets, giving 57 permuted datasets. |
| **Inputs and processing** | Predictors and fold assignments remain fixed while outcomes are permuted; four methods are refitted across five folds. |
| **Output** | There are 57×4×5=1,140 fits, nine aggregate comparisons and 171 permutation RMSE differences. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<a id="reading-level-3"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 3](round3.md#reading-level-3) · [Next: 5](round5.md#reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | With 19 permutations, the smallest exploratory rank-based tail probability is 1/20=.05. |
| **Input contract** | Predictors and fold assignments remain fixed while outcomes are permuted; four methods are refitted across five folds. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **[permutation_control.py](../../4차/permutation_control.py)** | `save` L13–14, `main` L16–67 | Byte-identical |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.


<details>
<summary><strong>Complete fixed-design fields</strong></summary>

| File | Field | Exact value |
| :---: | :--- | :--- |
| **결과/固定設定.json** | purpose | "target-shuffle sanity check of prior exploratory benchmark, not hypothesis confirmation" |
| **결과/固定設定.json** | permutations | 19 |
| **결과/固定設定.json** | permutation_seed | 20261204 |
| **결과/固定設定.json** | fold_seed | 20261203 |
| **결과/固定設定.json** | models | "unchanged four models from 1차/analyze.py; no tuning or best-seed selection" |
| **결과/固定設定.json** | statistic | "OOF RMSE(mean baseline) minus OOF RMSE(model); larger is better" |
| **결과/固定設定.json** | limits | "unrestricted row permutations assume exchangeability, fixed folds, only 19 permutations (minimum tail rank .05), no multiplicity correction; not a causal or confirmatory test" |
| **결과/固定設定.json** | stop_rule | "exactly 19 permutations per experiment, regardless of outcome" |
| **결과/固定設定.json** | base_source_sha256 | "a228d8a3d650a7129ea137ea068ffeb8189c63d3a602feecb68a855769307b30" |

</details>

<a id="reading-level-4"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 3](round3.md#reading-level-4) · [Next: 5](round5.md#reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | This adds permutation controls to round 1, without pooling new responses from the round-2/3 source reviews. |
| **Evidence** | There are 57×4×5=1,140 fits, nine aggregate comparisons and 171 permutation RMSE differences. |
| **Failure / limit** | Interpretation depends on exchangeability and fixed folds; this is not a multiplicity-adjusted confirmatory causal or country-difference test. |


<a id="reading-level-5"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 3](round3.md#reading-level-5) · [Next: 5](round5.md#reading-level-5)

| Technical decision | Evidence / boundary |
| :--- | :--- |
| **Data unit** | Nineteen outcome permutations were applied to each of the three round-1 datasets, giving 57 permuted datasets. |
| **Exact settings** | With 19 permutations, the smallest exploratory rank-based tail probability is 1/20=.05. |
| **Inference** | Interpretation depends on exchangeability and fixed folds; this is not a multiplicity-adjusted confirmatory causal or country-difference test. |

### Original aggregate artifacts

| Artifact | Bytes | SHA-256 |
| :--- | ---: | :--- |
| **[결과/固定設定.json](../../4차/결과/固定設定.json)** | 731 | `993a322a0e34481a6726b827bdb5fc07555cd00488fd1345320434c0d9b97089` |
| **[결과/評価.json](../../4차/결과/評価.json)** | 8076 | `409505a35419bed0c0750d4baf979f4844ab22d121f03a4702f01ee5b4cc7569` |
| **[결과/재계산검증.json](../../4차/결과/재계산검증.json)** | 9432 | `bee36ffe2aaff71701db53c9804a77dfc17708524574ac5da560ea17daaf8405` |

Aggregate files above are byte-identical to the selected local originals. Read full precision in the linked files; rounded explanatory numbers do not replace them.

Publication checks cover source equality, arithmetic and documentation, not a new scientific run.


<details>
<summary><strong>Complete fixed-design fields</strong></summary>

| File | Field | Exact value |
| :---: | :--- | :--- |
| **결과/固定設定.json** | purpose | "target-shuffle sanity check of prior exploratory benchmark, not hypothesis confirmation" |
| **결과/固定設定.json** | permutations | 19 |
| **결과/固定設定.json** | permutation_seed | 20261204 |
| **결과/固定設定.json** | fold_seed | 20261203 |
| **결과/固定設定.json** | models | "unchanged four models from 1차/analyze.py; no tuning or best-seed selection" |
| **결과/固定設定.json** | statistic | "OOF RMSE(mean baseline) minus OOF RMSE(model); larger is better" |
| **결과/固定設定.json** | limits | "unrestricted row permutations assume exchangeability, fixed folds, only 19 permutations (minimum tail rank .05), no multiplicity correction; not a causal or confirmatory test" |
| **결과/固定設定.json** | stop_rule | "exactly 19 permutations per experiment, regardless of outcome" |
| **결과/固定設定.json** | base_source_sha256 | "a228d8a3d650a7129ea137ea068ffeb8189c63d3a602feecb68a855769307b30" |

</details>
