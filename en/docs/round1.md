<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../1%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md">한국어</a> &nbsp; · &nbsp; <a href="round1.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&amp;view=doc&amp;file=en%2Fdocs%2Fround1.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Round 1 · Purchase-intention prediction pilot

[한국어](../../1차/docs/차수설명.md)

<a id="reading-level-1"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Next: 2](round2.md#reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| Can photograph format and participant characteristics predict purchase intention? | Mean, Ridge, Random Forest and MLP were compared with five-fold out-of-fold predictions: 60 fold fits plus 12 full-data fits, yielding 12 evaluation rows and 12 saved models. |

**Meaning.** This is neither a country comparison nor a causal study. Bootstrap intervals conditional on fixed OOF predictions do not include uncertainty from refitting models.

<a id="reading-level-2"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Next: 2](round2.md#reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | Three datasets contain 281, 305 and 253 records (839 records in total).<br>Cross-experiment participant overlap is unknown; no country field is available. |
| **Inputs and processing** | Inputs are age, gender, photograph format and regulatory focus; dataset 2 additionally uses psr_condition.<br>Post-outcome attitude and manipulation-check fields are excluded. |
| **Output** | Mean, Ridge, Random Forest and MLP were compared with five-fold out-of-fold predictions: 60 fold fits plus 12 full-data fits, yielding 12 evaluation rows and 12 saved models. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<a id="reading-level-3"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Next: 2](round2.md#reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | seed=20261203.<br>RF uses 200 trees, depth 4, minimum leaf size 15 and n_jobs=2. MLP uses (16,8), alpha=1, learning rate .01, at most 500 iterations and early stopping. |
| **Input contract** | Inputs are age, gender, photograph format and regulatory focus; dataset 2 additionally uses psr_condition.<br>Post-outcome attitude and manipulation-check fields are excluded. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **[analyze.py](../../1차/analyze.py)** | `save` L23–25, `prep` L27–30, `models` L32–37, `main` L39–93 | Public portability adaptation |
| **[download_official.py](../../1차/download_official.py)** | Top-level program; do not import for inspection. | Public portability adaptation |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

### Exact source settings

| Module | Line | Constructor / seed |
| :---: | :--- | :--- |
| **analyze.py** | L21 | SEED = 20261203 |
| **analyze.py** | L34–34 | DummyRegressor(strategy='mean') |
| **analyze.py** | L35–35 | Ridge(alpha=10.0) |
| **analyze.py** | L36–36 | RandomForestRegressor(n_estimators=200,max_depth=4,min_samples_leaf=15,random_state=SEED,n_jobs=2) |
| **analyze.py** | L37–37 | MLPRegressor(hidden_layer_sizes=(16,8),activation='relu',alpha=1.0,learning_rate_init=.01,max_iter=500,early_stopping=True,n_iter_no_change=30,validation_fraction=.2,random_state=SEED) |

<details>
<summary><strong>Complete fixed-design fields</strong></summary>

| File | Field | Exact value |
| :--- | :--- | :--- |
| **결과/固定分析設定.json** | seed | 20261203 |
| **결과/固定分析設定.json** | target | "purchase_intention" |
| **결과/固定分析設定.json** | folds | 5 |
| **결과/固定分析設定.json** | selection | "fixed settings; no hyperparameter search" |
| **결과/固定分析設定.json** | features | "age,gender,photo_format,regulatory_focus; Dataset2 also assigned psr_condition" |
| **결과/固定分析設定.json** | excluded | "participant IDs; all response/manipulation-check/attitude/familiarity scores" |
| **결과/固定分析設定.json** | scope | "Exploratory, not preregistered; within-experiment prediction, no country comparison" |
| **결과/固定分析設定.json** | stop_rule | "one prespecified benchmark run; no optimize-until-positive loop" |

</details>

<a id="reading-level-4"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Next: 2](round2.md#reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | This is the initial prediction pilot; round 4 later adds permutation controls. |
| **Evidence** | Mean, Ridge, Random Forest and MLP were compared with five-fold out-of-fold predictions: 60 fold fits plus 12 full-data fits, yielding 12 evaluation rows and 12 saved models. |
| **Failure / limit** | This is neither a country comparison nor a causal study.<br>Bootstrap intervals conditional on fixed OOF predictions do not include uncertainty from refitting models. |


<a id="reading-level-5"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Next: 2](round2.md#reading-level-5)

| Technical decision | Evidence / boundary |
| :--- | :--- |
| **Data unit** | Three datasets contain 281, 305 and 253 records (839 records in total).<br>Cross-experiment participant overlap is unknown; no country field is available. |
| **Exact settings** | seed=20261203.<br>RF uses 200 trees, depth 4, minimum leaf size 15 and n_jobs=2. MLP uses (16,8), alpha=1, learning rate .01, at most 500 iterations and early stopping. |
| **Inference** | This is neither a country comparison nor a causal study.<br>Bootstrap intervals conditional on fixed OOF predictions do not include uncertainty from refitting models. |

### Original aggregate artifacts

| Artifact | Bytes | SHA-256 |
| :--- | ---: | :--- |
| **[다운로드검증.json](../../1차/다운로드검증.json)** | 1538 | `851c71c580715062cd064e64515bd4a2db874eef544ddbcde12ea30b808faeeb` |
| **[결과/固定分析設定.json](../../1차/결과/固定分析設定.json)** | 508 | `0ce04a3f4415e844c7135091568855a839b88bab8b5c3f6144ffa99c2180ab68` |
| **[결과/評価.json](../../1차/결과/評価.json)** | 5877 | `83b638fc7da12d465d984686c2b6cdedce712e59d9f026f9bb0bbd3fd8f3c374` |
| **[결과/資料品質.json](../../1차/결과/資料品質.json)** | 1938 | `f99e458da46ccaa6eb1a0101c13d7ec0c2e2a3e63af048ff09bfff39c4ed5175` |
| **[결과/재계산검증.json](../../1차/결과/재계산검증.json)** | 3527 | `3ffa93d6de158db6ce1bea99a758823a7fdc1d06f743bafcb8a3a544dbc331c4` |

Aggregate files above are byte-identical to the selected local originals. Read full precision in the linked files; rounded explanatory numbers do not replace them.

Publication checks cover source equality, arithmetic and documentation, not a new scientific run.

### Exact source settings

| Module | Line | Constructor / seed |
| :---: | :--- | :--- |
| **analyze.py** | L21 | SEED = 20261203 |
| **analyze.py** | L34–34 | DummyRegressor(strategy='mean') |
| **analyze.py** | L35–35 | Ridge(alpha=10.0) |
| **analyze.py** | L36–36 | RandomForestRegressor(n_estimators=200,max_depth=4,min_samples_leaf=15,random_state=SEED,n_jobs=2) |
| **analyze.py** | L37–37 | MLPRegressor(hidden_layer_sizes=(16,8),activation='relu',alpha=1.0,learning_rate_init=.01,max_iter=500,early_stopping=True,n_iter_no_change=30,validation_fraction=.2,random_state=SEED) |

<details>
<summary><strong>Complete fixed-design fields</strong></summary>

| File | Field | Exact value |
| :--- | :--- | :--- |
| **결과/固定分析設定.json** | seed | 20261203 |
| **결과/固定分析設定.json** | target | "purchase_intention" |
| **결과/固定分析設定.json** | folds | 5 |
| **결과/固定分析設定.json** | selection | "fixed settings; no hyperparameter search" |
| **결과/固定分析設定.json** | features | "age,gender,photo_format,regulatory_focus; Dataset2 also assigned psr_condition" |
| **결과/固定分析設定.json** | excluded | "participant IDs; all response/manipulation-check/attitude/familiarity scores" |
| **결과/固定分析設定.json** | scope | "Exploratory, not preregistered; within-experiment prediction, no country comparison" |
| **결과/固定分析設定.json** | stop_rule | "one prespecified benchmark run; no optimize-until-positive loop" |

</details>

### Recorded evaluation metrics

**Lower MAE/RMSE/Brier is better.** Rows are protocol- and denominator-specific; rounded values below retain original full precision in the linked JSON. Especially in round 8, conditional_users and conditional_stress are different estimands.

| Model | Location / dataset | Sample | Protocol / variant | n | MAE | RMSE | Brier |
| :---: | ---: | :--- | :--- | ---: | ---: | ---: | :--- |
| **平均基準線** | 1 | OOF | — | 281 | 1.18705841 | 1.40800557 | — |
| **Ridge** | 1 | OOF | — | 281 | 1.17007029 | 1.40233175 | — |
| **RandomForest** | 1 | OOF | — | 281 | 1.1636967 | 1.40062829 | — |
| **MLP** | 1 | OOF | — | 281 | 1.15981466 | 1.40807588 | — |
| **平均基準線** | 2 | OOF | — | 305 | 1.30120935 | 1.53620859 | — |
| **Ridge** | 2 | OOF | — | 305 | 1.25386262 | 1.50235539 | — |
| **RandomForest** | 2 | OOF | — | 305 | 1.24835833 | 1.50255583 | — |
| **MLP** | 2 | OOF | — | 305 | 1.22162331 | 1.47524503 | — |
| **平均基準線** | 3 | OOF | — | 253 | 1.33160075 | 1.60874335 | — |
| **Ridge** | 3 | OOF | — | 253 | 1.24200866 | 1.51696936 | — |
| **RandomForest** | 3 | OOF | — | 253 | 1.25959891 | 1.51979008 | — |
| **MLP** | 3 | OOF | — | 253 | 1.27402811 | 1.53801789 | — |
