<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../2%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md">한국어</a> &nbsp; · &nbsp; <a href="round2.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&amp;view=doc&amp;file=en%2Fdocs%2Fround2.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Round 2 · Official Korea–China–Japan survey review

[한국어](../../2차/docs/차수설명.md)

<a id="reading-level-1"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 1](round1.md#reading-level-1) · [Next: 3](round3.md#reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We assessed whether official reports support individual-level comparison across three locations. | No new models were fitted. Report aggregates were distinguished from individual-level training data. |

**Meaning.** Reported survey sizes cannot be pooled into a respondent-level training sample or used as predictive-performance evidence.

<a id="reading-level-2"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 1](round1.md#reading-level-2) · [Next: 3](round3.md#reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | Reported survey sizes are Korea 1,002, China 1,029 and Japan 1,005.<br>These are report-level survey counts, not downloaded respondent records. |
| **Inputs and processing** | Public PDF/JPEG report material and the source-selection conclusion were reviewed.<br>Harmonized individual responses were not obtained. |
| **Output** | No new models were fitted. Report aggregates were distinguished from individual-level training data. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<a id="reading-level-3"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 1](round1.md#reading-level-3) · [Next: 3](round3.md#reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | The valid selection-conclusion JSON is included.<br>The original 828-byte country-comparison JSON contains only NUL bytes and is excluded; no values are claimed to have been recovered. |
| **Input contract** | Public PDF/JPEG report material and the source-selection conclusion were reviewed.<br>Harmonized individual responses were not obtained. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **—** | No model-training code in this source-feasibility round. | — |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

<a id="reading-level-4"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 1](round1.md#reading-level-4) · [Next: 3](round3.md#reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | Unlike round 1, this is a source-feasibility review rather than a prediction experiment. |
| **Evidence** | No new models were fitted. Report aggregates were distinguished from individual-level training data. |
| **Failure / limit** | Reported survey sizes cannot be pooled into a respondent-level training sample or used as predictive-performance evidence. |


<a id="reading-level-5"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 1](round1.md#reading-level-5) · [Next: 3](round3.md#reading-level-5)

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
