<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../3%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md">한국어</a> &nbsp; · &nbsp; <a href="round3.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&amp;view=doc&amp;file=en%2Fdocs%2Fround3.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Round 3 · Brand and advertising data feasibility

[한국어](../../3차/docs/차수설명.md)

<a id="reading-level-1"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 2](round2.md#reading-level-1) · [Next: 4](round4.md#reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We searched for public data suitable for comparing brand bias and advertising responses. | No new models were fitted.<br>A candidate listing is not treated as successful acquisition of usable data. |

**Meaning.** Response language is not used as nationality, and no analysis result is invented for inaccessible data.

<a id="reading-level-2"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 2](round2.md#reading-level-2) · [Next: 4](round4.md#reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | Official metadata and access conditions were examined.<br>No harmonized three-location response dataset was selected. |
| **Inputs and processing** | Language, response location and sampling unit were separated; licensing, denied access and missing country fields were checked. |
| **Output** | No new models were fitted.<br>A candidate listing is not treated as successful acquisition of usable data. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<a id="reading-level-3"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 2](round2.md#reading-level-3) · [Next: 4](round4.md#reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | Candidate-specific status is recorded in the official-metadata verification JSON.<br>HTTP 403 is not counted as successful acquisition. |
| **Input contract** | Language, response location and sampling unit were separated; licensing, denied access and missing country fields were checked. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **—** | No model-training code in this source-feasibility round. | — |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

<a id="reading-level-4"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 2](round2.md#reading-level-4) · [Next: 4](round4.md#reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | The scope moves from official survey reports in round 2 to brand and advertising data candidates. |
| **Evidence** | No new models were fitted.<br>A candidate listing is not treated as successful acquisition of usable data. |
| **Failure / limit** | Response language is not used as nationality, and no analysis result is invented for inaccessible data. |


<a id="reading-level-5"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 2](round2.md#reading-level-5) · [Next: 4](round4.md#reading-level-5)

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
