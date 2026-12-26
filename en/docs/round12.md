# Round 12 · Cross-location psychological-reactance prediction

<!-- portfolio-doc-nav:start -->

[Project overview](../README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&view=doc&file=en%2Fdocs%2Fround12.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

[한국어](../../12%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md)

<!-- portfolio-doc-nav:end -->

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 11](round11.md#user-content-reading-level-1) · [Next: 13](round13.md#user-content-reading-level-1) · [한국어 · 같은 수준](../../12%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We evaluated reactance prediction on Korean, Chinese and Japanese responses using training data from other locations. | Four models—Mean, Ridge, Random Forest and MLP—were fitted, yielding 24 evaluation rows. |

**Meaning.** Performance concerns this eligible sample. Checking scale direction does not establish measurement invariance.

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 11](round11.md#user-content-reading-level-2) · [Next: 13](round13.md#user-content-reading-level-2) · [한국어 · 같은 수준](../../12%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | Training contains 16,203 rows across 49 locations; evaluation 1,789 (Korea 283, China 460, Japan 1,046); balanced evaluation 849 (283 each).<br>Training still includes 61 TWN rows. |
| **Inputs and processing** | Actual inputs are age, gender and experimental group.<br>Behavior items were removed before learning because timing was ambiguous; education was excluded due to harmonization limits. |
| **Output** | Four models—Mean, Ridge, Random Forest and MLP—were fitted, yielding 24 evaluation rows. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 11](round11.md#user-content-reading-level-3) · [Next: 13](round13.md#user-content-reading-level-3) · [한국어 · 같은 수준](../../12%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | The amended fixed design and actual input fields take precedence over the early design.<br>Condition-stratified difference intervals use saved predictions. |
| **Input contract** | Actual inputs are age, gender and experimental group.<br>Behavior items were removed before learning because timing was ambiguous; education was excluded due to harmonization limits. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **[prepare_data.py](../../12차/prepare_data.py)** | `read` L14–16 | Byte-identical |
| **[train_transfer.py](../../12차/train_transfer.py)** | Top-level program; do not import for inspection. | Public portability adaptation |
| **[verify_transfer.py](../../12차/verify_transfer.py)** | `read` L9–11 | Byte-identical |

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
| :--- | :--- | :--- |
| **학습전_고정설계.json** | stage | "design_fixed_before_any_12th_round_fit" |
| **학습전_고정설계.json** | created_at | "2026-12-03T21:53:30.663605" |
| **학습전_고정설계.json** | topic_candidate | Cross-country transfer of reactance prediction for pressure-based public-interest messages: External evaluation using survey response location samples from Korea, China and Japan.<br>Original Korean: <span lang="ko">"압박적 공익 메시지에 대한 반발 예측의 국가 간 전이: 한중일 설문 응답 위치 표본을 이용한 외부 평가"</span> |
| **학습전_고정설계.json** | source | "OSF gvw56, CC BY 4.0, participant + general + study3, official hashes" |
| **학습전_고정설계.json** | not_preregistered | true |
| **학습전_고정설계.json** | source_data_and_item_distributions_already_inspected | true |
| **학습전_고정설계.json** | no_performance_results_inspected | true |
| **학습전_고정설계.json** | target | "8 - mean(C3_defy_aggravating, C3_defy_intrusion, C3_defy_opposite, C3_defy_resist); all 4 in 1..7 required" |
| **학습전_고정설계.json** | eligibility | ["country is a single canonical country; exclude missing/multi-country", "valid group 1,2,3", "age 18..100 available from verified general survey field", "source duplicate flag FALSE", "exclude ambiguous or conflicting repeated uid-item answers"] |
| **학습전_고정설계.json** | holdout | ["KOR", "CHN", "JPN"] |
| **학습전_고정설계.json** | training_country_min_eligible_n | 30 |
| **학습전_고정설계.json** | country_weighting | "equal total weight per eligible non-target country" |
| **학습전_고정설계.json** | input_sets.demographic_message | ["age", "gender", "education_if_verified_single_common_item", "C3_group"] |
| **학습전_고정설계.json** | input_sets.pre_message_context | ["same demographic_message fields", "C3_socdistc", "C3_avoid_crowdsc", "C3_avoid_friendsc", "C3_avoid_shoppingc"] |
| **학습전_고정설계.json** | context_timing_gate | "verify questionnaire order or recorded relative display order before using current-behavior features; if unresolved omit context models and report reason" |
| **학습전_고정설계.json** | forbidden_inputs | ["country", "language", "id", "timestamps", "post-message motivation", "manipulation checks", "other outcome responses"] |
| **학습전_고정설계.json** | preprocessing | "train-only numeric median+standardization; categorical training one-hot unknown-ignore" |
| **학습전_고정설계.json** | models.Mean | "DummyRegressor mean" |
| **학습전_고정설계.json** | models.Ridge | "alpha=10" |
| **학습전_고정설계.json** | models.RandomForest | "100 estimators, max_depth=10, min_samples_leaf=50, n_jobs=2" |
| **학습전_고정설계.json** | models.MLP | "hidden=(32,16), alpha=1, learning_rate_init=.001,max_iter=300,early_stopping=True,n_iter_no_change=20" |
| **학습전_고정설계.json** | seed | 20261203 |
| **학습전_고정설계.json** | primary_metrics | ["MAE", "RMSE", "R2", "mean_bias"] |
| **학습전_고정설계.json** | comparison | "each model vs same-input Mean on identical held-out rows; lower RMSE preferred descriptively, no target tuning" |
| **학습전_고정설계.json** | balanced_subset | "within each assigned condition select same smallest target-country n by SHA256(seed,uid); no replacement, preserve all-target evaluation too" |
| **학습전_고정설계.json** | no_confirmatory_claims | ["national representativeness", "culture causality", "commercial advertising response", "real-world behavior", "publication readiness"] |
| **학습전_고정설계.json** | models_fit | 0 |
| **학습전_고정설계.json** | pre_fit_amendment.time | "2026-12-03T21:59:03.791200" |
| **학습전_고정설계.json** | pre_fit_amendment.consent | "primary or ZPID form choice1=yes, no explicit no; source original Korean consent sheet verified before fitting" |
| **학습전_고정설계.json** | pre_fit_amendment.inputs | ["age", "gender", "C3_group"] |
| **학습전_고정설계.json** | pre_fit_amendment.context_model_omitted | true |
| **학습전_고정설계.json** | pre_fit_amendment.models_planned | 4 |
| **학습전_고정설계.json** | pre_fit_amendment.performance_results_seen | false |
| **학습전_자료분할검증.json** | created_at | "2026-12-03T21:59:06.350177" |
| **학습전_자료분할검증.json** | eligible_before_country_threshold | 18169 |
| **학습전_자료분할검증.json** | train_n | 16203 |
| **학습전_자료분할검증.json** | train_countries | 49 |
| **학습전_자료분할검증.json** | target_n.Korea (the Republic of) - KOR | 283 |
| **학습전_자료분할검증.json** | target_n.China - CHN | 460 |
| **학습전_자료분할검증.json** | target_n.Japan - JPN | 1046 |
| **학습전_자료분할검증.json** | balanced_each | 283 |
| **학습전_자료분할검증.json** | balanced_conditions.1 | 111 |
| **학습전_자료분할검증.json** | balanced_conditions.2 | 87 |
| **학습전_자료분할검증.json** | balanced_conditions.3 | 85 |
| **학습전_자료분할검증.json** | sequential_exclusions.country_missing_or_ambiguous | 401 |
| **학습전_자료분할검증.json** | sequential_exclusions.outcome_or_group_incomplete | 817 |
| **학습전_자료분할검증.json** | sequential_exclusions.age_missing_or_invalid | 292 |
| **학습전_자료분할검증.json** | sequential_exclusions.age_outside_18_100 | 141 |
| **학습전_자료분할검증.json** | sequential_exclusions.explicit_consent_not_confirmed | 213 |
| **학습전_자료분할검증.json** | sequential_exclusions.conflicting_age_or_consent | 1 |
| **학습전_자료분할검증.json** | sequential_exclusions.participant_unmatched | 1 |
| **학습전_자료분할검증.json** | input_fields | ["age", "gender", "group"] |
| **학습전_자료분할검증.json** | consent | "At least one consent-form variant equals 1 and none equals 2; Korean original questionnaire confirms both choice1=yes." |
| **학습전_자료분할검증.json** | context_omitted | "Questionnaire order is baseline-first but recorded shown-relative times did not establish consistent pre-exposure timing; omitted before fitting." |
| **학습전_자료분할검증.json** | education_omitted | "Cross-language harmonization not sufficiently verified." |
| **학습전_자료분할검증.json** | dataset_sha256 | "cbd5586283523f3032503fab1705d630a46a6c82cd074fa4a68fe4520ccbeb60" |
| **학습전_자료분할검증.json** | new_model_fits | 0 |

</details>

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 11](round11.md#user-content-reading-level-4) · [Next: 13](round13.md#user-content-reading-level-4) · [한국어 · 같은 수준](../../12%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | This turns round-11 item/denominator checks into a transfer-prediction experiment. |
| **Evidence** | Four models—Mean, Ridge, Random Forest and MLP—were fitted, yielding 24 evaluation rows. |
| **Failure / limit** | Performance concerns this eligible sample.<br>Checking scale direction does not establish measurement invariance. |

<div id="reading-level-5"></div>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 11](round11.md#user-content-reading-level-5) · [Next: 13](round13.md#user-content-reading-level-5) · [한국어 · 같은 수준](../../12%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-5)

| Technical decision | Evidence / boundary |
| :--- | :--- |
| **Data unit** | Training contains 16,203 rows across 49 locations; evaluation 1,789 (Korea 283, China 460, Japan 1,046); balanced evaluation 849 (283 each).<br>Training still includes 61 TWN rows. |
| **Exact settings** | The amended fixed design and actual input fields take precedence over the early design.<br>Condition-stratified difference intervals use saved predictions. |
| **Inference** | Performance concerns this eligible sample.<br>Checking scale direction does not establish measurement invariance. |

### Original aggregate artifacts

| Artifact | Bytes | SHA-256 |
| :--- | ---: | :--- |
| **[표본범위_명시.json](../../12차/표본범위_명시.json)** | 325 | `12694b65066a6d1d837facdacbb43c3a912165a57fcef369669e791916a7b7dd` |
| **[학습전_고정설계.json](../../12차/학습전_고정설계.json)** | 3194 | `9eda06d09d1804433c7696e5ae9f1a0aaa37821075435a5673b18f9b497c0440` |
| **[학습전_자료분할검증.json](../../12차/학습전_자료분할검증.json)** | 1232 | `c6c960cfe034d2f3b5fc6ed258bac9ca17269e7b9b2df89ad0f059cf2270b9e1` |
| **[결과/保存模型_再読込検証.json](../../12차/결과/保存模型_再読込検証.json)** | 219 | `57bd2a42308ce351a967b689c3f7cfa604da194ce8271b2a6ad22a42972d2588` |
| **[결과/再計算検証.json](../../12차/결과/再計算検証.json)** | 336 | `04dd02d9a42e427ef26d7f220da2907a7370837741b7c7bd751592fc4babb5fa` |
| **[결과/条件層別_差分区間.json](../../12차/결과/条件層別_差分区間.json)** | 4880 | `43040411de72dfc82f3d936095c045641ea94c610449ea60eef193e85c93a7d6` |
| **[결과/評価.json](../../12차/결과/評価.json)** | 7989 | `710c69e64efb16327522ecb3194c345928d13472f0fbf8ae702a0e80b8998718` |
| **[결과/適合記録.json](../../12차/결과/適合記録.json)** | 2107 | `e2ec20afc42605ca9ace85ee831fbaa42b5f9a8a8bff58e62442a66073c4af08` |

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
| :--- | :--- | :--- |
| **학습전_고정설계.json** | stage | "design_fixed_before_any_12th_round_fit" |
| **학습전_고정설계.json** | created_at | "2026-12-03T21:53:30.663605" |
| **학습전_고정설계.json** | topic_candidate | Cross-country transfer of reactance prediction for pressure-based public-interest messages: External evaluation using survey response location samples from Korea, China and Japan.<br>Original Korean: <span lang="ko">"압박적 공익 메시지에 대한 반발 예측의 국가 간 전이: 한중일 설문 응답 위치 표본을 이용한 외부 평가"</span> |
| **학습전_고정설계.json** | source | "OSF gvw56, CC BY 4.0, participant + general + study3, official hashes" |
| **학습전_고정설계.json** | not_preregistered | true |
| **학습전_고정설계.json** | source_data_and_item_distributions_already_inspected | true |
| **학습전_고정설계.json** | no_performance_results_inspected | true |
| **학습전_고정설계.json** | target | "8 - mean(C3_defy_aggravating, C3_defy_intrusion, C3_defy_opposite, C3_defy_resist); all 4 in 1..7 required" |
| **학습전_고정설계.json** | eligibility | ["country is a single canonical country; exclude missing/multi-country", "valid group 1,2,3", "age 18..100 available from verified general survey field", "source duplicate flag FALSE", "exclude ambiguous or conflicting repeated uid-item answers"] |
| **학습전_고정설계.json** | holdout | ["KOR", "CHN", "JPN"] |
| **학습전_고정설계.json** | training_country_min_eligible_n | 30 |
| **학습전_고정설계.json** | country_weighting | "equal total weight per eligible non-target country" |
| **학습전_고정설계.json** | input_sets.demographic_message | ["age", "gender", "education_if_verified_single_common_item", "C3_group"] |
| **학습전_고정설계.json** | input_sets.pre_message_context | ["same demographic_message fields", "C3_socdistc", "C3_avoid_crowdsc", "C3_avoid_friendsc", "C3_avoid_shoppingc"] |
| **학습전_고정설계.json** | context_timing_gate | "verify questionnaire order or recorded relative display order before using current-behavior features; if unresolved omit context models and report reason" |
| **학습전_고정설계.json** | forbidden_inputs | ["country", "language", "id", "timestamps", "post-message motivation", "manipulation checks", "other outcome responses"] |
| **학습전_고정설계.json** | preprocessing | "train-only numeric median+standardization; categorical training one-hot unknown-ignore" |
| **학습전_고정설계.json** | models.Mean | "DummyRegressor mean" |
| **학습전_고정설계.json** | models.Ridge | "alpha=10" |
| **학습전_고정설계.json** | models.RandomForest | "100 estimators, max_depth=10, min_samples_leaf=50, n_jobs=2" |
| **학습전_고정설계.json** | models.MLP | "hidden=(32,16), alpha=1, learning_rate_init=.001,max_iter=300,early_stopping=True,n_iter_no_change=20" |
| **학습전_고정설계.json** | seed | 20261203 |
| **학습전_고정설계.json** | primary_metrics | ["MAE", "RMSE", "R2", "mean_bias"] |
| **학습전_고정설계.json** | comparison | "each model vs same-input Mean on identical held-out rows; lower RMSE preferred descriptively, no target tuning" |
| **학습전_고정설계.json** | balanced_subset | "within each assigned condition select same smallest target-country n by SHA256(seed,uid); no replacement, preserve all-target evaluation too" |
| **학습전_고정설계.json** | no_confirmatory_claims | ["national representativeness", "culture causality", "commercial advertising response", "real-world behavior", "publication readiness"] |
| **학습전_고정설계.json** | models_fit | 0 |
| **학습전_고정설계.json** | pre_fit_amendment.time | "2026-12-03T21:59:03.791200" |
| **학습전_고정설계.json** | pre_fit_amendment.consent | "primary or ZPID form choice1=yes, no explicit no; source original Korean consent sheet verified before fitting" |
| **학습전_고정설계.json** | pre_fit_amendment.inputs | ["age", "gender", "C3_group"] |
| **학습전_고정설계.json** | pre_fit_amendment.context_model_omitted | true |
| **학습전_고정설계.json** | pre_fit_amendment.models_planned | 4 |
| **학습전_고정설계.json** | pre_fit_amendment.performance_results_seen | false |
| **학습전_자료분할검증.json** | created_at | "2026-12-03T21:59:06.350177" |
| **학습전_자료분할검증.json** | eligible_before_country_threshold | 18169 |
| **학습전_자료분할검증.json** | train_n | 16203 |
| **학습전_자료분할검증.json** | train_countries | 49 |
| **학습전_자료분할검증.json** | target_n.Korea (the Republic of) - KOR | 283 |
| **학습전_자료분할검증.json** | target_n.China - CHN | 460 |
| **학습전_자료분할검증.json** | target_n.Japan - JPN | 1046 |
| **학습전_자료분할검증.json** | balanced_each | 283 |
| **학습전_자료분할검증.json** | balanced_conditions.1 | 111 |
| **학습전_자료분할검증.json** | balanced_conditions.2 | 87 |
| **학습전_자료분할검증.json** | balanced_conditions.3 | 85 |
| **학습전_자료분할검증.json** | sequential_exclusions.country_missing_or_ambiguous | 401 |
| **학습전_자료분할검증.json** | sequential_exclusions.outcome_or_group_incomplete | 817 |
| **학습전_자료분할검증.json** | sequential_exclusions.age_missing_or_invalid | 292 |
| **학습전_자료분할검증.json** | sequential_exclusions.age_outside_18_100 | 141 |
| **학습전_자료분할검증.json** | sequential_exclusions.explicit_consent_not_confirmed | 213 |
| **학습전_자료분할검증.json** | sequential_exclusions.conflicting_age_or_consent | 1 |
| **학습전_자료분할검증.json** | sequential_exclusions.participant_unmatched | 1 |
| **학습전_자료분할검증.json** | input_fields | ["age", "gender", "group"] |
| **학습전_자료분할검증.json** | consent | "At least one consent-form variant equals 1 and none equals 2; Korean original questionnaire confirms both choice1=yes." |
| **학습전_자료분할검증.json** | context_omitted | "Questionnaire order is baseline-first but recorded shown-relative times did not establish consistent pre-exposure timing; omitted before fitting." |
| **학습전_자료분할검증.json** | education_omitted | "Cross-language harmonization not sufficiently verified." |
| **학습전_자료분할검증.json** | dataset_sha256 | "cbd5586283523f3032503fab1705d630a46a6c82cd074fa4a68fe4520ccbeb60" |
| **학습전_자료분할검증.json** | new_model_fits | 0 |

</details>

### Recorded evaluation metrics

**Lower MAE/RMSE/Brier is better.** Rows are protocol- and denominator-specific; rounded values below retain original full precision in the linked JSON. Especially in round 8, conditional_users and conditional_stress are different estimands.

| Model | Location / dataset | Sample | Protocol / variant | n | MAE | RMSE | Brier |
| :---: | :--- | :--- | :--- | ---: | ---: | ---: | :--- |
| **Mean** | China - CHN | full | — | 460 | 1.28086669 | 1.53711536 | — |
| **Mean** | Japan - JPN | full | — | 1046 | 1.22919386 | 1.41691182 | — |
| **Mean** | Korea (the Republic of) - KOR | full | — | 283 | 1.36945408 | 1.58274298 | — |
| **Mean** | China - CHN | balanced | — | 283 | 1.26650659 | 1.52847122 | — |
| **Mean** | Japan - JPN | balanced | — | 283 | 1.22620989 | 1.43975606 | — |
| **Mean** | Korea (the Republic of) - KOR | balanced | — | 283 | 1.36945408 | 1.58274298 | — |
| **Ridge** | China - CHN | full | — | 460 | 1.29552531 | 1.55517613 | — |
| **Ridge** | Japan - JPN | full | — | 1046 | 1.21596282 | 1.40368507 | — |
| **Ridge** | Korea (the Republic of) - KOR | full | — | 283 | 1.36846433 | 1.58891486 | — |
| **Ridge** | China - CHN | balanced | — | 283 | 1.26907177 | 1.53695396 | — |
| **Ridge** | Japan - JPN | balanced | — | 283 | 1.20699872 | 1.42278477 | — |
| **Ridge** | Korea (the Republic of) - KOR | balanced | — | 283 | 1.36846433 | 1.58891486 | — |
| **RandomForest** | China - CHN | full | — | 460 | 1.29261307 | 1.56781007 | — |
| **RandomForest** | Japan - JPN | full | — | 1046 | 1.22619673 | 1.4220571 | — |
| **RandomForest** | Korea (the Republic of) - KOR | full | — | 283 | 1.37514506 | 1.60787025 | — |
| **RandomForest** | China - CHN | balanced | — | 283 | 1.2583648 | 1.53695468 | — |
| **RandomForest** | Japan - JPN | balanced | — | 283 | 1.22764018 | 1.44697303 | — |
| **RandomForest** | Korea (the Republic of) - KOR | balanced | — | 283 | 1.37514506 | 1.60787025 | — |
| **MLP** | China - CHN | full | — | 460 | 1.29401132 | 1.56342423 | — |
| **MLP** | Japan - JPN | full | — | 1046 | 1.21007664 | 1.39946353 | — |
| **MLP** | Korea (the Republic of) - KOR | full | — | 283 | 1.35311732 | 1.58070794 | — |
| **MLP** | China - CHN | balanced | — | 283 | 1.26647958 | 1.5410989 | — |
| **MLP** | Japan - JPN | balanced | — | 283 | 1.20154059 | 1.41974105 | — |
| **MLP** | Korea (the Republic of) - KOR | balanced | — | 283 | 1.35311732 | 1.58070794 | — |
