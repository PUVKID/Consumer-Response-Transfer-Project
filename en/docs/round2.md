# Round 2 · Official Korea–China–Japan survey review

<!-- portfolio-doc-nav:start -->

[Project overview](../README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&view=doc&file=en%2Fdocs%2Fround2.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

[한국어](../../2%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md)

<!-- portfolio-doc-nav:end -->

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 1](round1.md#user-content-reading-level-1) · [Next: 3](round3.md#user-content-reading-level-1) · [Read this level in Korean](../../2%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We assessed whether official reports support individual-level comparison across three locations. | No new models were fitted. Report aggregates were distinguished from individual-level training data. |

**Meaning.** Reported survey sizes cannot be pooled into a respondent-level training sample or used as predictive-performance evidence.

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 1](round1.md#user-content-reading-level-2) · [Next: 3](round3.md#user-content-reading-level-2) · [Read this level in Korean](../../2%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | Reported survey sizes are Korea 1,002, China 1,029 and Japan 1,005.<br>These are report-level survey counts, not downloaded respondent records. |
| **Inputs and processing** | Public PDF/JPEG report material and the source-selection conclusion were reviewed.<br>Harmonized individual responses were not obtained. |
| **Output** | No new models were fitted. Report aggregates were distinguished from individual-level training data. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 1](round1.md#user-content-reading-level-3) · [Next: 3](round3.md#user-content-reading-level-3) · [Read this level in Korean](../../2%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | The valid selection-conclusion JSON is included.<br>The original 828-byte country-comparison JSON contains only NUL bytes and is excluded; no values are claimed to have been recovered. |
| **Input contract** | Public PDF/JPEG report material and the source-selection conclusion were reviewed.<br>Harmonized individual responses were not obtained. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **—** | No model-training code in this source-feasibility round. | — |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 1](round1.md#user-content-reading-level-4) · [Next: 3](round3.md#user-content-reading-level-4) · [Read this level in Korean](../../2%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | Unlike round 1, this is a source-feasibility review rather than a prediction experiment. |
| **Evidence** | No new models were fitted. Report aggregates were distinguished from individual-level training data. |
| **Failure / limit** | Reported survey sizes cannot be pooled into a respondent-level training sample or used as predictive-performance evidence. |

<div id="reading-level-5"></div>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 1](round1.md#user-content-reading-level-5) · [Next: 3](round3.md#user-content-reading-level-5) · [Read this level in Korean](../../2%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-5)

| Technical decision | Evidence / boundary |
| :--- | :--- |
| **Data unit** | Reported survey sizes are Korea 1,002, China 1,029 and Japan 1,005.<br>These are report-level survey counts, not downloaded respondent records. |
| **Exact settings** | The valid selection-conclusion JSON is included.<br>The original 828-byte country-comparison JSON contains only NUL bytes and is excluded; no values are claimed to have been recovered. |
| **Inference** | Reported survey sizes cannot be pooled into a respondent-level training sample or used as predictive-performance evidence. |

### Original aggregate artifacts

| Artifact | Bytes | SHA-256 |
| :--- | ---: | :--- |
| **[2차_자료선정결론.json](../../2차/2차_자료선정결론.json)** | 1110 | `b38d0093a01df4f74223936200cc793a39fc20d59e38b591bf00fe6787a85bb7` |

Aggregate files above are byte-identical to the selected local originals. Read full precision in the linked files; rounded explanatory numbers do not replace them.

Publication checks cover source equality, arithmetic and documentation, not a new scientific run.
