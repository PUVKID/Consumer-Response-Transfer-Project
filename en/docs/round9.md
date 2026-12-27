# Round 9 · Advertising-response data suitability

<!-- portfolio-doc-nav:start -->

[Project overview](../README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&view=doc&file=en%2Fdocs%2Fround9.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

[한국어](../../9%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md)

<!-- portfolio-doc-nav:end -->

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 8](round8.md#user-content-reading-level-1) · [Next: 10](round10.md#user-content-reading-level-1) · [Read this level in Korean](../../9%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We reviewed public respondent-level data needed for three-location advertising-response research. | No eligible three-location respondent dataset was obtained; no new models were fitted. |

**Meaning.** Exposure-estimate aggregate data points, effect estimates and participant counts cannot be combined as one sample size.

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 8](round8.md#user-content-reading-level-2) · [Next: 10](round10.md#user-content-reading-level-2) · [Read this level in Korean](../../9%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | Three candidates were reviewed: AdPsyche, exposure aggregates and a humor meta-analysis.<br>The 4,116 exposure-estimate aggregate data points and 50 effect estimates are not participant counts. |
| **Inputs and processing** | Observation unit, release scope, location variables and permission were checked. |
| **Output** | No eligible three-location respondent dataset was obtained; no new models were fitted. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 8](round8.md#user-content-reading-level-3) · [Next: 10](round10.md#user-content-reading-level-3) · [Read this level in Korean](../../9%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | Candidate suitability and reasons are preserved in the verification JSON. |
| **Input contract** | Observation unit, release scope, location variables and permission were checked. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **—** | No model-training code in this source-feasibility round. | — |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 8](round8.md#user-content-reading-level-4) · [Next: 10](round10.md#user-content-reading-level-4) · [Read this level in Korean](../../9%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | This is a separate source review from round-8 sharing prediction, informing the following aggregate advertising audit. |
| **Evidence** | No eligible three-location respondent dataset was obtained; no new models were fitted. |
| **Failure / limit** | Exposure-estimate aggregate data points, effect estimates and participant counts cannot be combined as one sample size. |

<div id="reading-level-5"></div>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 8](round8.md#user-content-reading-level-5) · [Next: 10](round10.md#user-content-reading-level-5) · [Read this level in Korean](../../9%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-5)

| Technical decision | Evidence / boundary |
| :--- | :--- |
| **Data unit** | Three candidates were reviewed: AdPsyche, exposure aggregates and a humor meta-analysis.<br>The 4,116 exposure-estimate aggregate data points and 50 effect estimates are not participant counts. |
| **Exact settings** | Candidate suitability and reasons are preserved in the verification JSON. |
| **Inference** | Exposure-estimate aggregate data points, effect estimates and participant counts cannot be combined as one sample size. |

### Original aggregate artifacts

| Artifact | Bytes | SHA-256 |
| :---: | ---: | :--- |
| **[후보적합성검증.json](../../9차/후보적합성검증.json)** | 3288 | `81ebc7987375b11ad18567583d3c11f663325cd96f0c2535dd50ae28f23c6613` |

Aggregate files above are byte-identical to the selected local originals. Read full precision in the linked files; rounded explanatory numbers do not replace them.

Publication checks cover source equality, arithmetic and documentation, not a new scientific run.
