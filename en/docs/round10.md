<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../10%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md">한국어</a> &nbsp; · &nbsp; <a href="round10.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&amp;view=doc&amp;file=en%2Fdocs%2Fround10.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Round 10 · Published advertising gender-role aggregates

[한국어](../../10차/docs/차수설명.md)

<a id="reading-level-1"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 9](round9.md#reading-level-1) · [Next: 11](round11.md#reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We transcribed and recalculated published Korea–China–Japan TV-advertising aggregates. | No models were fitted. Outputs are verified aggregates and arithmetic checks. |

**Meaning.** Rights to raw videos or individual coding records were not obtained; they are neither redistributed nor described as respondent-level training data.

<a id="reading-level-2"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 9](round9.md#reading-level-2) · [Next: 11](round11.md#reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | The 2014 aggregates contain 36 rows and 72 original integers.<br>Ad totals are K127/C137/J150; ads with protagonists are K104/C70/J117. |
| **Inputs and processing** | The public aggregate CSV and verification script check original integers, denominators and transcription consistency. |
| **Output** | No models were fitted. Outputs are verified aggregates and arithmetic checks. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<a id="reading-level-3"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 9](round9.md#reading-level-3) · [Next: 11](round11.md#reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | The same ads recur across indicators; 36 aggregate rows do not represent 36 independent advertisements. |
| **Input contract** | The public aggregate CSV and verification script check original integers, denominators and transcription consistency. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **[verify_aggregates.py](../../10차/verify_aggregates.py)** | Top-level program; do not import for inspection. | Public portability adaptation |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

<a id="reading-level-4"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 9](round9.md#reading-level-4) · [Next: 11](round11.md#reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | After the round-9 suitability review, only accessible published aggregates are audited here. |
| **Evidence** | No models were fitted. Outputs are verified aggregates and arithmetic checks. |
| **Failure / limit** | Rights to raw videos or individual coding records were not obtained; they are neither redistributed nor described as respondent-level training data. |


<a id="reading-level-5"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 9](round9.md#reading-level-5) · [Next: 11](round11.md#reading-level-5)

| Technical decision | Evidence / boundary |
| :--- | :--- |
| **Data unit** | The 2014 aggregates contain 36 rows and 72 original integers.<br>Ad totals are K127/C137/J150; ads with protagonists are K104/C70/J117. |
| **Exact settings** | The same ads recur across indicators; 36 aggregate rows do not represent 36 independent advertisements. |
| **Inference** | Rights to raw videos or individual coding records were not obtained; they are neither redistributed nor described as respondent-level training data. |

### Original aggregate artifacts

| Artifact | Bytes | SHA-256 |
| :--- | ---: | :--- |
| **[집계추출_재계산검증.json](../../10차/집계추출_재계산검증.json)** | 1051 | `8e13df857b3bbf64b464670aad4406491941291b4eab16e70b26e490d7ab78b8` |
| **[한중일_광고성역할_공개집계.csv](../../10차/한중일_광고성역할_공개집계.csv)** | 5596 | `0f7d51940c2a270e4179e0f6657463fbd26a6428575f4fe05877999edb0c9912` |

Aggregate files above are byte-identical to the selected local originals. Read full precision in the linked files; rounded explanatory numbers do not replace them.

Publication checks cover source equality, arithmetic and documentation, not a new scientific run.
