# Round 13 · Training-location exclusion sensitivity

<!-- portfolio-doc-nav:start -->

[Project overview](../README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&view=doc&file=en%2Fdocs%2Fround13.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

[한국어](../../13%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md)

<!-- portfolio-doc-nav:end -->

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 12](round12.md#user-content-reading-level-1) · [Next: 14](round14.md#user-content-reading-level-1) · [한국어 · 같은 수준](../../13%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We checked sensitivity to a broader exclusion of training-location codes. | Four model fits, 24 evaluation rows and 24 previous-round deltas are recorded.<br>No new participants were recruited. |

**Meaning.** This is a sensitivity analysis after round 12. Code exclusions do not define political nationality or constitute confirmatory preregistration.

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 12](round12.md#user-content-reading-level-2) · [Next: 14](round14.md#user-content-reading-level-2) · [한국어 · 같은 수준](../../13%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | Additional exclusions HKG/MAC/TWN/PRK remove 61 rows, leaving 16,142 training rows across 48 locations.<br>Evaluation remains the same 1,789/849 rows as round 12. |
| **Inputs and processing** | Inputs and evaluation procedures are retained while training exclusions change. |
| **Output** | Four model fits, 24 evaluation rows and 24 previous-round deltas are recorded.<br>No new participants were recruited. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 12](round12.md#user-content-reading-level-3) · [Next: 14](round14.md#user-content-reading-level-3) · [한국어 · 같은 수준](../../13%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | Scale alpha K=.910/C=.917/J=.923 measures internal consistency, not measurement invariance. |
| **Input contract** | Inputs and evaluation procedures are retained while training exclusions change. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **[measure_and_compare.py](../../13차/measure_and_compare.py)** | `read` L10–12 | Byte-identical |
| **[train_transfer.py](../../13차/train_transfer.py)** | Top-level program; do not import for inspection. | Public portability adaptation |
| **[verify_transfer.py](../../13차/verify_transfer.py)** | `read` L9–11 | Byte-identical |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

### Exact source settings

| Module | Line | Constructor / seed |
| :--- | :--- | :--- |
| **train_transfer.py** | L39–39 | DummyRegressor(strategy='mean') |
| **train_transfer.py** | L40–40 | Ridge(alpha=10) |
| **train_transfer.py** | L41–41 | RandomForestRegressor(n_estimators=100, max_depth=10, min_samples_leaf=50, random_state=20261203, n_jobs=2) |
| **train_transfer.py** | L42–42 | MLPRegressor(hidden_layer_sizes=(32, 16), alpha=1, learning_rate_init=.001, max_iter=300, early_stopping=True, n_iter_no_change=20, random_state=20261203) |

<details>
<summary><strong>Complete fixed-design fields</strong></summary>

| File | Field | Exact value |
| :---: | :--- | :--- |
| **학습전_고정설계.json** | created_at | "2026-12-03T22:11:47.473868" |
| **학습전_고정설계.json** | purpose | Sensitivity to broadening the range of location codes excluded from training. The source data’s political and administrative classifications are retained.<br>Original Korean: <span lang="ko">"학습 제외 위치 코드 범위 확대 민감도; 원자료의 정치적·행정적 분류를 재정의하지 않음"</span> |
| **학습전_고정설계.json** | source_round | 12 |
| **학습전_고정설계.json** | source_sha256 | "cbd5586283523f3032503fab1705d630a46a6c82cd074fa4a68fe4520ccbeb60" |
| **학습전_고정설계.json** | excluded_training_location_codes | ["KOR", "JPN", "CHN", "HKG", "MAC", "TWN", "PRK"] |
| **학습전_고정설계.json** | newly_removed_rows | 61 |
| **학습전_고정설계.json** | new_target_participants | 0 |
| **학습전_고정설계.json** | training_n | 16142 |
| **학습전_고정설계.json** | training_location_codes | 48 |
| **학습전_고정설계.json** | evaluation_n | 1789 |
| **학습전_고정설계.json** | target_rows_and_balanced_flags_unchanged | true |
| **학습전_고정설계.json** | settings_and_seed_unchanged_from_round12 | true |
| **학습전_고정설계.json** | model_fits_planned | 4 |
| **학습전_고정설계.json** | performance_seen_before_design | false |
| **학습전_고정설계.json** | national_representativeness_or_measurement_invariance_not_established | true |

</details>

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 12](round12.md#user-content-reading-level-4) · [Next: 14](round14.md#user-content-reading-level-4) · [한국어 · 같은 수준](../../13%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | Against round 12, evaluation is fixed while 61 TWN training rows are removed. |
| **Evidence** | Four model fits, 24 evaluation rows and 24 previous-round deltas are recorded.<br>No new participants were recruited. |
| **Failure / limit** | This is a sensitivity analysis after round 12.<br>Code exclusions do not define political nationality or constitute confirmatory preregistration. |

<div id="reading-level-5"></div>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 12](round12.md#user-content-reading-level-5) · [Next: 14](round14.md#user-content-reading-level-5) · [한국어 · 같은 수준](../../13%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-5)

| Technical decision | Evidence / boundary |
| :--- | :--- |
| **Data unit** | Additional exclusions HKG/MAC/TWN/PRK remove 61 rows, leaving 16,142 training rows across 48 locations.<br>Evaluation remains the same 1,789/849 rows as round 12. |
| **Exact settings** | Scale alpha K=.910/C=.917/J=.923 measures internal consistency, not measurement invariance. |
| **Inference** | This is a sensitivity analysis after round 12.<br>Code exclusions do not define political nationality or constitute confirmatory preregistration. |

### Original aggregate artifacts

| Artifact | Bytes | SHA-256 |
| :--- | ---: | :--- |
| **[설계시점_명시.json](../../13차/설계시점_명시.json)** | 273 | `51f5ad426ba6a888056b15c43eeb9f0b4ae27d8a8f2714faefbd0a435a49f58b` |
| **[학습전_고정설계.json](../../13차/학습전_고정설계.json)** | 833 | `01725b35aeb68256d5256ccc64f4596281e70ec09253dc17a0ec5f6d82e385fb` |
| **[결과/再計算検証.json](../../13차/결과/再計算検証.json)** | 336 | `53e0d10c1388fa62108bf40715845d26588d2778829bb95bc1edd52dd93c4c25` |
| **[결과/測定分布.json](../../13차/결과/測定分布.json)** | 11386 | `a5958768a256beaf43303631c2b4261f097be7438e64997ef8e353cbdbe3181b` |
| **[결과/評価.json](../../13차/결과/評価.json)** | 7983 | `67d777d563c72df69e10106930db2b25fac359365c1c90f70f2755f0f718e240` |
| **[결과/適合記録.json](../../13차/결과/適合記録.json)** | 2109 | `d49823cdba128a5fea90b84a3da367ba51c7dc8434fdbdd6fd07dd3d459e9e2a` |
| **[결과/除外範囲_比較.json](../../13차/결과/除外範囲_比較.json)** | 6803 | `3347504ef63439bab13725681d7e699b8b483fc009651d95055196300704a08a` |
| **[결과/측정과차이_교차검증.json](../../13차/결과/측정과차이_교차검증.json)** | 319 | `7725dada2cbb36d579ae88da2fa2c8f548446abf8a5a0fe35da8f381f9f0c69c` |

Aggregate files above are byte-identical to the selected local originals. Read full precision in the linked files; rounded explanatory numbers do not replace them.

Publication checks cover source equality, arithmetic and documentation, not a new scientific run.

### Exact source settings

| Module | Line | Constructor / seed |
| :--- | :--- | :--- |
| **train_transfer.py** | L39–39 | DummyRegressor(strategy='mean') |
| **train_transfer.py** | L40–40 | Ridge(alpha=10) |
| **train_transfer.py** | L41–41 | RandomForestRegressor(n_estimators=100, max_depth=10, min_samples_leaf=50, random_state=20261203, n_jobs=2) |
| **train_transfer.py** | L42–42 | MLPRegressor(hidden_layer_sizes=(32, 16), alpha=1, learning_rate_init=.001, max_iter=300, early_stopping=True, n_iter_no_change=20, random_state=20261203) |

<details>
<summary><strong>Complete fixed-design fields</strong></summary>

| File | Field | Exact value |
| :---: | :--- | :--- |
| **학습전_고정설계.json** | created_at | "2026-12-03T22:11:47.473868" |
| **학습전_고정설계.json** | purpose | Sensitivity to broadening the range of location codes excluded from training. The source data’s political and administrative classifications are retained.<br>Original Korean: <span lang="ko">"학습 제외 위치 코드 범위 확대 민감도; 원자료의 정치적·행정적 분류를 재정의하지 않음"</span> |
| **학습전_고정설계.json** | source_round | 12 |
| **학습전_고정설계.json** | source_sha256 | "cbd5586283523f3032503fab1705d630a46a6c82cd074fa4a68fe4520ccbeb60" |
| **학습전_고정설계.json** | excluded_training_location_codes | ["KOR", "JPN", "CHN", "HKG", "MAC", "TWN", "PRK"] |
| **학습전_고정설계.json** | newly_removed_rows | 61 |
| **학습전_고정설계.json** | new_target_participants | 0 |
| **학습전_고정설계.json** | training_n | 16142 |
| **학습전_고정설계.json** | training_location_codes | 48 |
| **학습전_고정설계.json** | evaluation_n | 1789 |
| **학습전_고정설계.json** | target_rows_and_balanced_flags_unchanged | true |
| **학습전_고정설계.json** | settings_and_seed_unchanged_from_round12 | true |
| **학습전_고정설계.json** | model_fits_planned | 4 |
| **학습전_고정설계.json** | performance_seen_before_design | false |
| **학습전_고정설계.json** | national_representativeness_or_measurement_invariance_not_established | true |

</details>

### Recorded evaluation metrics

**Lower MAE/RMSE/Brier is better.** Rows are protocol- and denominator-specific; rounded values below retain original full precision in the linked JSON. Especially in round 8, conditional_users and conditional_stress are different estimands.

| Model | Location / dataset | Sample | Protocol / variant | n | MAE | RMSE | Brier |
| :---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| **Mean** | China - CHN | full | — | 460 | 1.28090576 | 1.53673331 | — |
| **Mean** | Japan - JPN | full | — | 1046 | 1.22936567 | 1.41700216 | — |
| **Mean** | Korea (the Republic of) - KOR | full | — | 283 | 1.37039074 | 1.58321251 | — |
| **Mean** | China - CHN | balanced | — | 283 | 1.26668122 | 1.5283265 | — |
| **Mean** | Japan - JPN | balanced | — | 283 | 1.22657503 | 1.43996078 | — |
| **Mean** | Korea (the Republic of) - KOR | balanced | — | 283 | 1.37039074 | 1.58321251 | — |
| **Ridge** | China - CHN | full | — | 460 | 1.29600592 | 1.55570866 | — |
| **Ridge** | Japan - JPN | full | — | 1046 | 1.21567247 | 1.40382576 | — |
| **Ridge** | Korea (the Republic of) - KOR | full | — | 283 | 1.36882463 | 1.58984867 | — |
| **Ridge** | China - CHN | balanced | — | 283 | 1.26994898 | 1.538151 | — |
| **Ridge** | Japan - JPN | balanced | — | 283 | 1.20669644 | 1.42308666 | — |
| **Ridge** | Korea (the Republic of) - KOR | balanced | — | 283 | 1.36882463 | 1.58984867 | — |
| **RandomForest** | China - CHN | full | — | 460 | 1.29442414 | 1.56953671 | — |
| **RandomForest** | Japan - JPN | full | — | 1046 | 1.22472973 | 1.42137671 | — |
| **RandomForest** | Korea (the Republic of) - KOR | full | — | 283 | 1.37394703 | 1.60633365 | — |
| **RandomForest** | China - CHN | balanced | — | 283 | 1.25959853 | 1.53924617 | — |
| **RandomForest** | Japan - JPN | balanced | — | 283 | 1.22151567 | 1.44326701 | — |
| **RandomForest** | Korea (the Republic of) - KOR | balanced | — | 283 | 1.37394703 | 1.60633365 | — |
| **MLP** | China - CHN | full | — | 460 | 1.30140772 | 1.55657145 | — |
| **MLP** | Japan - JPN | full | — | 1046 | 1.21691445 | 1.40335752 | — |
| **MLP** | Korea (the Republic of) - KOR | full | — | 283 | 1.3802318 | 1.59315333 | — |
| **MLP** | China - CHN | balanced | — | 283 | 1.2774627 | 1.53947978 | — |
| **MLP** | Japan - JPN | balanced | — | 283 | 1.21590237 | 1.42891964 | — |
| **MLP** | Korea (the Republic of) - KOR | balanced | — | 283 | 1.3802318 | 1.59315333 | — |
