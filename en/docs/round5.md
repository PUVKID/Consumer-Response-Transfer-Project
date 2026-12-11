<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../5%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md">한국어</a> &nbsp; · &nbsp; <a href="round5.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&amp;view=doc&amp;file=en%2Fdocs%2Fround5.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Round 5 · Cross-location climate-task prediction

[한국어](../../5차/docs/차수설명.md)

<a id="reading-level-1"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 4](round4.md#reading-level-1) · [Next: 6](round6.md#reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We evaluated whether models trained elsewhere predict task completion in Korean, Chinese and Japanese responses. | Four models—Mean, Ridge, Random Forest and MLP—were fitted, producing 24 full/balanced evaluation rows. |

**Meaning.** Location codes do not establish nationality or national-market representativeness. Results concern prediction in this sample and task.

<a id="reading-level-2"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 4](round4.md#reading-level-2) · [Next: 6](round6.md#reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | From 59,440 source records: 51,022 training rows across 60 location codes; 2,730 evaluation rows (K582/C820/J1328); balanced evaluation 1,746 (582 each). |
| **Inputs and processing** | The target is WEPTcc task completion on a 0–8 scale, distinct from purchase intention.<br>At this stage, 185 Taiwan records remain in training. |
| **Output** | Four models—Mean, Ridge, Random Forest and MLP—were fitted, producing 24 full/balanced evaluation rows. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<a id="reading-level-3"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 4](round4.md#reading-level-3) · [Next: 6](round6.md#reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | Official full-source counts K639/C896/J1455 are distinguished from eligible evaluation counts K582/C820/J1328. |
| **Input contract** | The target is WEPTcc task completion on a 0–8 scale, distinct from purchase intention.<br>At this stage, 185 Taiwan records remain in training. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **[audit_source.py](../../5차/audit_source.py)** | `main` L5–45 | Byte-identical |
| **[transfer_analysis.py](../../5차/transfer_analysis.py)** | `save` L19–20, `prep` L21–22, `models` L23–24, `main` L25–61 | Public portability adaptation |
| **[verify_transfer.py](../../5차/verify_transfer.py)** | `main` L5–36 | Byte-identical |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

### Exact source settings

| Module | Line | Constructor / seed |
| :--- | :--- | :--- |
| **transfer_analysis.py** | L18 | SEED=20261205 |
| **transfer_analysis.py** | L24–24 | DummyRegressor(strategy='mean') |
| **transfer_analysis.py** | L24–24 | Ridge(alpha=10) |
| **transfer_analysis.py** | L24–24 | RandomForestRegressor(n_estimators=100,max_depth=10,min_samples_leaf=100,random_state=SEED,n_jobs=2) |
| **transfer_analysis.py** | L24–24 | MLPRegressor(hidden_layer_sizes=(32,16),activation='relu',alpha=1,learning_rate_init=.001,max_iter=300,early_stopping=True,n_iter_no_change=20,random_state=SEED) |

<details>
<summary><strong>Complete fixed-design fields</strong></summary>

| File | Field | Exact value |
| :--- | :--- | :--- |
| **전이분석/固定分析設定.json** | seed | 20261205 |
| **전이분석/固定分析設定.json** | target | "WEPTcc, 0–8 completed effort-task pages, not purchase" |
| **전이분석/固定分析設定.json** | features | ["Age", "Gender", "Edu", "condName"] |
| **전이분석/固定分析設定.json** | excluded | ["all target countries from training", "SystemJust condition globally", "missing IDs", "missing condition", "invalid target", "political orientation", "income", "SES", "all attitude/outcome columns", "timers", "ResponseId as feature", "Country as feature"] |
| **전이분석/固定分析設定.json** | weight | "training countries equal total weight; all training rows retained within country" |
| **전이분석/固定分析設定.json** | models | "Mean; Ridge alpha10; RF100 max_depth10 min_leaf100; MLP32,16 alpha1 max_iter300 early_stopping20" |
| **전이분석/固定分析設定.json** | evaluation | "all three country codes completely held out; full data and fixed condition-matched subsample; no tuning on these results" |
| **전이분석/固定分析設定.json** | scope | "exploratory, already inspected outcome distributions; not preregistered or independent external study; Country provenance inconsistency remains" |
| **전이분석/固定分析設定.json** | stop_rule | "one frozen run, no optimize-until-positive" |

</details>

<a id="reading-level-4"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 4](round4.md#reading-level-4) · [Next: 6](round6.md#reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | Following brand-data feasibility constraints, transfer prediction begins with accessible public climate-response data. |
| **Evidence** | Four models—Mean, Ridge, Random Forest and MLP—were fitted, producing 24 full/balanced evaluation rows. |
| **Failure / limit** | Location codes do not establish nationality or national-market representativeness.<br>Results concern prediction in this sample and task. |


<a id="reading-level-5"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 4](round4.md#reading-level-5) · [Next: 6](round6.md#reading-level-5)

| Technical decision | Evidence / boundary |
| :--- | :--- |
| **Data unit** | From 59,440 source records: 51,022 training rows across 60 location codes; 2,730 evaluation rows (K582/C820/J1328); balanced evaluation 1,746 (582 each). |
| **Exact settings** | Official full-source counts K639/C896/J1455 are distinguished from eligible evaluation counts K582/C820/J1328. |
| **Inference** | Location codes do not establish nationality or national-market representativeness.<br>Results concern prediction in this sample and task. |

### Original aggregate artifacts

| Artifact | Bytes | SHA-256 |
| :--- | ---: | :--- |
| **[다운로드검증.json](../../5차/다운로드검증.json)** | 396 | `0476a6da29f415015a8dd20d75fc91079827db84d526487b925212c7d437b15b` |
| **[자료품질검증.json](../../5차/자료품질검증.json)** | 3655 | `4da712e14e397a95a006adc91cc51aa266f925c91a258f0bdc324e4451ac7428` |
| **[필드와국가점검.json](../../5차/필드와국가점검.json)** | 2088 | `02af2baf87a69ee83d1f5c9370bc7658e8022f26f447150815b3e4d4e82a057b` |
| **[전이분석/Mean_fit_receipt.json](../../5차/전이분석/Mean_fit_receipt.json)** | 128 | `91a86eb1b874838db0c09507e0f17b767add862f69a429ef0f8f1faf0d89caf9` |
| **[전이분석/MLP_fit_receipt.json](../../5차/전이분석/MLP_fit_receipt.json)** | 126 | `013da910a6c3dff4398a877b79a019a7c0b19a950c9c02008e3150e116d1927b` |
| **[전이분석/RandomForest_fit_receipt.json](../../5차/전이분석/RandomForest_fit_receipt.json)** | 128 | `3b0c349811433ff6e8ec2e6e175cfbd46b810df414033e0d45591d9669761846` |
| **[전이분석/Ridge_fit_receipt.json](../../5차/전이분석/Ridge_fit_receipt.json)** | 128 | `2b46a7df4767e86bab23d26eddd9be123734bcd53c27afd3e174c01a0e0ebeb9` |
| **[전이분석/固定分析設定.json](../../5차/전이분석/固定分析設定.json)** | 1084 | `7baf76a28ca91f670ffb5d58639ce5a75b983887afcc34d794333900d879a5ee` |
| **[전이분석/評価.json](../../5차/전이분석/評価.json)** | 6988 | `b1d24d0f0183ab84fde31b19ea4188550300788bbb8c5a38d3197acbf744eafa` |
| **[전이분석/資料分割.json](../../5차/전이분석/資料分割.json)** | 1670 | `1c2332bc482bd816c7d1bbb60bc7ed3f0ea3e192b8742da6bac65e942189bd49` |
| **[전이분석/재계산검증.json](../../5차/전이분석/재계산검증.json)** | 734 | `9651c47fb0a04d0fb8874676ee3e6bd7d321df3186400d9cbcab034f3c2b1cb2` |

Aggregate files above are byte-identical to the selected local originals. Read full precision in the linked files; rounded explanatory numbers do not replace them.

Publication checks cover source equality, arithmetic and documentation, not a new scientific run.

### Exact source settings

| Module | Line | Constructor / seed |
| :--- | :--- | :--- |
| **transfer_analysis.py** | L18 | SEED=20261205 |
| **transfer_analysis.py** | L24–24 | DummyRegressor(strategy='mean') |
| **transfer_analysis.py** | L24–24 | Ridge(alpha=10) |
| **transfer_analysis.py** | L24–24 | RandomForestRegressor(n_estimators=100,max_depth=10,min_samples_leaf=100,random_state=SEED,n_jobs=2) |
| **transfer_analysis.py** | L24–24 | MLPRegressor(hidden_layer_sizes=(32,16),activation='relu',alpha=1,learning_rate_init=.001,max_iter=300,early_stopping=True,n_iter_no_change=20,random_state=SEED) |

<details>
<summary><strong>Complete fixed-design fields</strong></summary>

| File | Field | Exact value |
| :--- | :--- | :--- |
| **전이분석/固定分析設定.json** | seed | 20261205 |
| **전이분석/固定分析設定.json** | target | "WEPTcc, 0–8 completed effort-task pages, not purchase" |
| **전이분석/固定分析設定.json** | features | ["Age", "Gender", "Edu", "condName"] |
| **전이분석/固定分析設定.json** | excluded | ["all target countries from training", "SystemJust condition globally", "missing IDs", "missing condition", "invalid target", "political orientation", "income", "SES", "all attitude/outcome columns", "timers", "ResponseId as feature", "Country as feature"] |
| **전이분석/固定分析設定.json** | weight | "training countries equal total weight; all training rows retained within country" |
| **전이분석/固定分析設定.json** | models | "Mean; Ridge alpha10; RF100 max_depth10 min_leaf100; MLP32,16 alpha1 max_iter300 early_stopping20" |
| **전이분석/固定分析設定.json** | evaluation | "all three country codes completely held out; full data and fixed condition-matched subsample; no tuning on these results" |
| **전이분석/固定分析設定.json** | scope | "exploratory, already inspected outcome distributions; not preregistered or independent external study; Country provenance inconsistency remains" |
| **전이분석/固定分析設定.json** | stop_rule | "one frozen run, no optimize-until-positive" |

</details>

### Recorded evaluation metrics

**Lower MAE/RMSE/Brier is better.** Rows are protocol- and denominator-specific; rounded values below retain original full precision in the linked JSON. Especially in round 8, conditional_users and conditional_stress are different estimands.

| Model | Location / dataset | Sample | Protocol / variant | n | MAE | RMSE | Brier |
| :---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| **Mean** | 한국 | full | — | 582 | 3.30670942 | 3.41523974 | — |
| **Mean** | 중국 | full | — | 820 | 3.0845286 | 3.21941657 | — |
| **Mean** | 일본 | full | — | 1328 | 3.40707876 | 3.51895138 | — |
| **Mean** | 한국 | balanced | — | 582 | 3.30670942 | 3.41523974 | — |
| **Mean** | 중국 | balanced | — | 582 | 3.10029704 | 3.22865255 | — |
| **Mean** | 일본 | balanced | — | 582 | 3.37480856 | 3.48841596 | — |
| **Ridge** | 한국 | full | — | 582 | 3.03279046 | 3.24151734 | — |
| **Ridge** | 중국 | full | — | 820 | 3.08561434 | 3.25844491 | — |
| **Ridge** | 일본 | full | — | 1328 | 3.27706333 | 3.47810312 | — |
| **Ridge** | 한국 | balanced | — | 582 | 3.03279046 | 3.24151734 | — |
| **Ridge** | 중국 | balanced | — | 582 | 3.10387609 | 3.27273505 | — |
| **Ridge** | 일본 | balanced | — | 582 | 3.24760086 | 3.45054215 | — |
| **RandomForest** | 한국 | full | — | 582 | 3.06706174 | 3.27595356 | — |
| **RandomForest** | 중국 | full | — | 820 | 3.08605523 | 3.27072631 | — |
| **RandomForest** | 일본 | full | — | 1328 | 3.28422878 | 3.48856781 | — |
| **RandomForest** | 한국 | balanced | — | 582 | 3.06706174 | 3.27595356 | — |
| **RandomForest** | 중국 | balanced | — | 582 | 3.10028932 | 3.28387356 | — |
| **RandomForest** | 일본 | balanced | — | 582 | 3.26099459 | 3.46754987 | — |
| **MLP** | 한국 | full | — | 582 | 3.03453463 | 3.24203813 | — |
| **MLP** | 중국 | full | — | 820 | 3.06279903 | 3.240066 | — |
| **MLP** | 일본 | full | — | 1328 | 3.27687468 | 3.48837395 | — |
| **MLP** | 한국 | balanced | — | 582 | 3.03453463 | 3.24203813 | — |
| **MLP** | 중국 | balanced | — | 582 | 3.07986307 | 3.25438287 | — |
| **MLP** | 일본 | balanced | — | 582 | 3.24944287 | 3.46213563 | — |
