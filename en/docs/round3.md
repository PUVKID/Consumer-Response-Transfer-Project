# Round 3 · Brand and advertising data feasibility

<!-- portfolio-doc-nav:start -->

[Project overview](../README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&view=doc&file=en%2Fdocs%2Fround3.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

[한국어](../../3%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md)

<!-- portfolio-doc-nav:end -->

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 2](round2.md#user-content-reading-level-1) · [Next: 4](round4.md#user-content-reading-level-1) · [Read this level in Korean](../../3%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We searched for public data suitable for comparing brand bias and advertising responses. | No new models were fitted.<br>A candidate listing is not treated as successful acquisition of usable data. |

**Meaning.** Response language is not used as nationality, and no analysis result is invented for inaccessible data.

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 2](round2.md#user-content-reading-level-2) · [Next: 4](round4.md#user-content-reading-level-2) · [Read this level in Korean](../../3%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | Official metadata and access conditions were examined.<br>No harmonized three-location response dataset was selected. |
| **Inputs and processing** | Language, response location and sampling unit were separated; licensing, denied access and missing country fields were checked. |
| **Output** | No new models were fitted.<br>A candidate listing is not treated as successful acquisition of usable data. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 2](round2.md#user-content-reading-level-3) · [Next: 4](round4.md#user-content-reading-level-3) · [Read this level in Korean](../../3%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | Candidate-specific status is recorded in the official-metadata verification JSON.<br>HTTP 403 is not counted as successful acquisition. |
| **Input contract** | Language, response location and sampling unit were separated; licensing, denied access and missing country fields were checked. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **—** | No model-training code in this source-feasibility round. | — |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 2](round2.md#user-content-reading-level-4) · [Next: 4](round4.md#user-content-reading-level-4) · [Read this level in Korean](../../3%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | The scope moves from official survey reports in round 2 to brand and advertising data candidates. |
| **Evidence** | No new models were fitted.<br>A candidate listing is not treated as successful acquisition of usable data. |
| **Failure / limit** | Response language is not used as nationality, and no analysis result is invented for inaccessible data. |

<div id="reading-level-5"></div>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 2](round2.md#user-content-reading-level-5) · [Next: 4](round4.md#user-content-reading-level-5) · [Read this level in Korean](../../3%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-5)

| Technical decision | Evidence / boundary |
| :--- | :--- |
| **Data unit** | Official metadata and access conditions were examined.<br>No harmonized three-location response dataset was selected. |
| **Exact settings** | Candidate-specific status is recorded in the official-metadata verification JSON.<br>HTTP 403 is not counted as successful acquisition. |
| **Inference** | Response language is not used as nationality, and no analysis result is invented for inaccessible data. |

### Original aggregate artifacts

| Artifact | Bytes | SHA-256 |
| :--- | ---: | :--- |
| **[추가후보_공식메타데이터검증.json](../../3차/추가후보_공식메타데이터검증.json)** | 811 | `8b88e75059788dfe296e510a778fab8711f60774da3ff5c2b972ba537d476ad8` |

Aggregate files above are byte-identical to the selected local originals. Read full precision in the linked files; rounded explanatory numbers do not replace them.

Publication checks cover source equality, arithmetic and documentation, not a new scientific run.
