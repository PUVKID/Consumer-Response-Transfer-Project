# Round 11 · Reactance scale and response-unit audit

<!-- portfolio-doc-nav:start -->

[Project overview](../README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&view=doc&file=en%2Fdocs%2Fround11.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

[한국어](../../11%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md)

<!-- portfolio-doc-nav:end -->

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 10](round10.md#user-content-reading-level-1) · [Next: 12](round12.md#user-content-reading-level-1) · [Read this level in Korean](../../11%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| Before prediction, we checked item direction and response denominators. | No new models were fitted.<br>Audit counts are distinguished from round-12 prediction-eligible counts Korea 283, China 460, Japan 1,046. |

**Meaning.** Scale arithmetic is not predictive performance or evidence of cross-location measurement invariance.

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 10](round10.md#user-content-reading-level-2) · [Next: 12](round12.md#user-content-reading-level-2) · [Read this level in Korean](../../11%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | Official PSACR OSF gvw56: 73,223 participants overall, 1,047,400 Study-3 item/screen rows and 619,277 numeric items.<br>Item rows are not people. |
| **Inputs and processing** | Questionnaire wording, reverse scoring, consent and numeric-response ranges were checked.<br>Measurement-audit counts are Korea 283, China 464, Japan 1,057. |
| **Output** | No new models were fitted.<br>Audit counts are distinguished from round-12 prediction-eligible counts Korea 283, China 460, Japan 1,046. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 10](round10.md#user-content-reading-level-3) · [Next: 12](round12.md#user-content-reading-level-3) · [Read this level in Korean](../../11%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | Arithmetic for reactance and forward/reverse-scored items was verified. |
| **Input contract** | Questionnaire wording, reverse scoring, consent and numeric-response ranges were checked.<br>Measurement-audit counts are Korea 283, China 464, Japan 1,057. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **[verify_study3.py](../../11차/verify_study3.py)** | Top-level program; do not import for inspection. | Byte-identical |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 10](round10.md#user-content-reading-level-4) · [Next: 12](round12.md#user-content-reading-level-4) · [Read this level in Korean](../../11%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | This preparation moves to a different public response dataset from the advertising aggregates. |
| **Evidence** | No new models were fitted.<br>Audit counts are distinguished from round-12 prediction-eligible counts Korea 283, China 460, Japan 1,046. |
| **Failure / limit** | Scale arithmetic is not predictive performance or evidence of cross-location measurement invariance. |

<div id="reading-level-5"></div>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 10](round10.md#user-content-reading-level-5) · [Next: 12](round12.md#user-content-reading-level-5) · [Read this level in Korean](../../11%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-5)

| Technical decision | Evidence / boundary |
| :--- | :--- |
| **Data unit** | Official PSACR OSF gvw56: 73,223 participants overall, 1,047,400 Study-3 item/screen rows and 619,277 numeric items.<br>Item rows are not people. |
| **Exact settings** | Arithmetic for reactance and forward/reverse-scored items was verified. |
| **Inference** | Scale arithmetic is not predictive performance or evidence of cross-location measurement invariance. |

### Original aggregate artifacts

| Artifact | Bytes | SHA-256 |
| :--- | ---: | :--- |
| **[研究3_수치자료_품질점검.json](../../11차/研究3_수치자료_품질점검.json)** | 11203 | `3fb95ba1f040c73c29dc39d53d7034fbbadf392866bff5945a92c830671f91af` |
| **[수치응답_재계산검증.json](../../11차/수치응답_재계산검증.json)** | 392 | `31ab34f294286e689241abba034a5265b26bd733d0f6b6450b97a6db403f96ab` |
| **[정방향역방향_척도검증.json](../../11차/정방향역방향_척도검증.json)** | 6617 | `04e02628baefbde4ac99e469dc7c3613fe0c8cb265ce4780c5037247f9f49345` |
| **[한중일_측정분모검증.json](../../11차/한중일_측정분모검증.json)** | 2047 | `827ebd4d86376c9e1777bb251d0e193bba5a7cc7e64e70755609206e9e9ac2cb` |

Aggregate files above are byte-identical to the selected local originals. Read full precision in the linked files; rounded explanatory numbers do not replace them.

Publication checks cover source equality, arithmetic and documentation, not a new scientific run.
