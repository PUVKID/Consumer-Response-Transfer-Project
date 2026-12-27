# Round 10 · Published advertising gender-role aggregates

<!-- portfolio-doc-nav:start -->

[Project overview](../README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&view=doc&file=en%2Fdocs%2Fround10.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

[한국어](../../10%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md)

<!-- portfolio-doc-nav:end -->

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 9](round9.md#user-content-reading-level-1) · [Next: 11](round11.md#user-content-reading-level-1) · [Read this level in Korean](../../10%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We transcribed and recalculated published Korea–China–Japan TV-advertising aggregates. | No models were fitted. Outputs are verified aggregates and arithmetic checks. |

**Meaning.** Rights to raw videos or individual coding records were not obtained; they are neither redistributed nor described as respondent-level training data.

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 9](round9.md#user-content-reading-level-2) · [Next: 11](round11.md#user-content-reading-level-2) · [Read this level in Korean](../../10%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | The 2014 aggregates contain 36 rows and 72 original integers.<br>Ad totals are Korea 127, China 137, Japan 150; ads with protagonists are Korea 104, China 70, Japan 117. |
| **Inputs and processing** | The public aggregate CSV and verification script check original integers, denominators and transcription consistency. |
| **Output** | No models were fitted. Outputs are verified aggregates and arithmetic checks. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 9](round9.md#user-content-reading-level-3) · [Next: 11](round11.md#user-content-reading-level-3) · [Read this level in Korean](../../10%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | The same ads recur across indicators; 36 aggregate rows do not represent 36 independent advertisements. |
| **Input contract** | The public aggregate CSV and verification script check original integers, denominators and transcription consistency. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **[verify_aggregates.py](../../10차/verify_aggregates.py)** | Top-level program; do not import for inspection. | Public portability adaptation |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 9](round9.md#user-content-reading-level-4) · [Next: 11](round11.md#user-content-reading-level-4) · [Read this level in Korean](../../10%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | After the round-9 suitability review, only accessible published aggregates are audited here. |
| **Evidence** | No models were fitted. Outputs are verified aggregates and arithmetic checks. |
| **Failure / limit** | Rights to raw videos or individual coding records were not obtained; they are neither redistributed nor described as respondent-level training data. |

<div id="reading-level-5"></div>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 9](round9.md#user-content-reading-level-5) · [Next: 11](round11.md#user-content-reading-level-5) · [Read this level in Korean](../../10%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-5)

| Technical decision | Evidence / boundary |
| :--- | :--- |
| **Data unit** | The 2014 aggregates contain 36 rows and 72 original integers.<br>Ad totals are Korea 127, China 137, Japan 150; ads with protagonists are Korea 104, China 70, Japan 117. |
| **Exact settings** | The same ads recur across indicators; 36 aggregate rows do not represent 36 independent advertisements. |
| **Inference** | Rights to raw videos or individual coding records were not obtained; they are neither redistributed nor described as respondent-level training data. |

### Original aggregate artifacts

| Artifact | Bytes | SHA-256 |
| :--- | ---: | :--- |
| **[집계추출_재계산검증.json](../../10차/집계추출_재계산검증.json)** | 1051 | `8e13df857b3bbf64b464670aad4406491941291b4eab16e70b26e490d7ab78b8` |
| **[한중일_광고성역할_공개집계.csv](../../10차/한중일_광고성역할_공개집계.csv)** | 5596 | `0f7d51940c2a270e4179e0f6657463fbd26a6428575f4fe05877999edb0c9912` |

Aggregate files above are byte-identical to the selected local originals. Read full precision in the linked files; rounded explanatory numbers do not replace them.

Publication checks cover source equality, arithmetic and documentation, not a new scientific run.
