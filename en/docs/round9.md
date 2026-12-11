<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../9%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md">한국어</a> &nbsp; · &nbsp; <a href="round9.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&amp;view=doc&amp;file=en%2Fdocs%2Fround9.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Round 9 · Advertising-response data suitability

[한국어](../../9차/docs/차수설명.md)

<a id="reading-level-1"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 8](round8.md#reading-level-1) · [Next: 10](round10.md#reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We reviewed public respondent-level data needed for three-location advertising-response research. | No eligible three-location respondent dataset was obtained; no new models were fitted. |

**Meaning.** Exposure-estimate aggregate data points, effect estimates and participant counts cannot be combined as one sample size.

<a id="reading-level-2"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 8](round8.md#reading-level-2) · [Next: 10](round10.md#reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | Three candidates were reviewed: AdPsyche, exposure aggregates and a humor meta-analysis.<br>The 4,116 exposure-estimate aggregate data points and 50 effect estimates are not participant counts. |
| **Inputs and processing** | Observation unit, release scope, location variables and permission were checked. |
| **Output** | No eligible three-location respondent dataset was obtained; no new models were fitted. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<a id="reading-level-3"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 8](round8.md#reading-level-3) · [Next: 10](round10.md#reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | Candidate suitability and reasons are preserved in the verification JSON. |
| **Input contract** | Observation unit, release scope, location variables and permission were checked. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **—** | No model-training code in this source-feasibility round. | — |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

<a id="reading-level-4"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 8](round8.md#reading-level-4) · [Next: 10](round10.md#reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | This is a separate source review from round-8 sharing prediction, informing the following aggregate advertising audit. |
| **Evidence** | No eligible three-location respondent dataset was obtained; no new models were fitted. |
| **Failure / limit** | Exposure-estimate aggregate data points, effect estimates and participant counts cannot be combined as one sample size. |


<a id="reading-level-5"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 8](round8.md#reading-level-5) · [Next: 10](round10.md#reading-level-5)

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
