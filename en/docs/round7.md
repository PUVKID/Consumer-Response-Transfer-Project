<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../7%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md">한국어</a> &nbsp; · &nbsp; <a href="round7.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&amp;view=doc&amp;file=en%2Fdocs%2Fround7.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Round 7 · Sharing-response release and denominator audit

[한국어](../../7차/docs/차수설명.md)

<a id="reading-level-1"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 6](round6.md#reading-level-1) · [Next: 8](round8.md#reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We checked whether blank sharing responses represent nonusers or genuine missingness across releases. | No new models were fitted.<br>User-only, known-response and all-response denominators are distinguished. |

**Meaning.** Nonusers are neither refusal-to-share responses nor missing values. Releases are not pooled.

<a id="reading-level-2"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 6](round6.md#reading-level-2) · [Next: 8](round8.md#reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | The cleaned release contains 59,508 rows and 19 fields; 2,990 target-location IDs/tasks match.<br>The former 770 NAs comprise 762 nonusers and eight genuine missing values. |
| **Inputs and processing** | IDs, task completion and user status are compared between releases; a 68-record UK release difference is tracked separately. |
| **Output** | No new models were fitted.<br>User-only, known-response and all-response denominators are distinguished. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<a id="reading-level-3"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 6](round6.md#reading-level-3) · [Next: 8](round8.md#reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | Numeric verification code is included; only the embedded unpublished-manuscript generator block is removed from the public copy. |
| **Input contract** | IDs, task completion and user status are compared between releases; a 68-record UK release difference is tracked separately. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **[inspect_sharing.py](../../7차/inspect_sharing.py)** | `save` L9–9, `main` L10–43 | Public portability adaptation |
| **[verify_and_report.py](../../7차/verify_and_report.py)** | `main` L5–27 | Public portability adaptation |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

<a id="reading-level-4"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 6](round6.md#reading-level-4) · [Next: 8](round8.md#reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | Separate from calibration, this audits response meaning and denominators before sharing prediction. |
| **Evidence** | No new models were fitted.<br>User-only, known-response and all-response denominators are distinguished. |
| **Failure / limit** | Nonusers are neither refusal-to-share responses nor missing values. Releases are not pooled. |


<a id="reading-level-5"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 6](round6.md#reading-level-5) · [Next: 8](round8.md#reading-level-5)

| Technical decision | Evidence / boundary |
| :--- | :--- |
| **Data unit** | The cleaned release contains 59,508 rows and 19 fields; 2,990 target-location IDs/tasks match.<br>The former 770 NAs comprise 762 nonusers and eight genuine missing values. |
| **Exact settings** | Numeric verification code is included; only the embedded unpublished-manuscript generator block is removed from the public copy. |
| **Inference** | Nonusers are neither refusal-to-share responses nor missing values. Releases are not pooled. |

### Original aggregate artifacts

| Artifact | Bytes | SHA-256 |
| :--- | ---: | :--- |
| **[共有項目_版間照合.json](../../7차/共有項目_版間照合.json)** | 3800 | `f6fd09da375b22fac2afefaae4aa6ec2d795e347dcba2b076661d6522e8f5dd7` |
| **[다운로드와선택필드검증.json](../../7차/다운로드와선택필드검증.json)** | 1120 | `11e842d5e47f278653e9a7a487f943930c912afd6e7be2e94544f6679341f8ec` |
| **[판간대조_재계산검증.json](../../7차/판간대조_재계산검증.json)** | 1814 | `49bdeead4dcf7cbd77624eb813441a6d69e11bf575613f754daa352de3d64857` |

Aggregate files above are byte-identical to the selected local originals. Read full precision in the linked files; rounded explanatory numbers do not replace them.

Publication checks cover source equality, arithmetic and documentation, not a new scientific run.
