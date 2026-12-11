<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../15%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md">한국어</a> &nbsp; · &nbsp; <a href="round15.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&amp;view=doc&amp;file=en%2Fdocs%2Fround15.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Round 15 · Incremental prediction in a separate framing study

[한국어](../../15차/docs/차수설명.md)

<a id="reading-level-1"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 14](round14.md#reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We evaluated whether adding message framing improves prediction of self-reported interest in additional information; this is not an observed click or purchase. | Seven fits comprise one Mean model plus Logistic/RF/MLP with and without framing; 42 evaluation rows and 18 difference intervals.<br>Both MLPs ran 22 iterations. |

**Meaning.** There are 2,000 conditional bootstrap resamples with fixed models. Eight of nine full-sample and 16 of 18 full/balanced intervals include zero; refitting uncertainty, multiplicity adjustment and causal effects are not covered.

<a id="reading-level-2"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 14](round14.md#reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | Separate Study1: 545,660 item rows and 34,505 numeric fields checked; training 13,998 across 47 locations; evaluation 1,770 (K282/C452/J1036); balanced 846 (282 each). |
| **Inputs and processing** | Inputs are age, gender and version, with/without framing.<br>Location, language, ID and post-outcome fields are excluded; training locations receive equal total weight. |
| **Output** | Seven fits comprise one Mean model plus Logistic/RF/MLP with and without framing; 42 evaluation rows and 18 difference intervals.<br>Both MLPs ran 22 iterations. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<a id="reading-level-3"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 14](round14.md#reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | Full-evaluation Brier scores (Mean / MLP base / MLP frame) are K .143152/.147063/.153113, C .127816/.133055/.133793 and J .109374/.120232/.118932.<br>Lower is better; both MLPs are worse than Mean in all three locations. |
| **Input contract** | Inputs are age, gender and version, with/without framing.<br>Location, language, ID and post-outcome fields are excluded; training locations receive equal total weight. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **[extract_study1.py](../../15차/extract_study1.py)** | Top-level program; do not import for inspection. | Byte-identical |
| **[prepare_framing.py](../../15차/prepare_framing.py)** | `read` L5–6 | Byte-identical |
| **[train_framing.py](../../15차/train_framing.py)** | `save` L17–17, `metrics` L18–20, `main` L21–80 | Public portability adaptation |
| **[verify_bootstrap.py](../../15차/verify_bootstrap.py)** | `quantile` L8–10 | Byte-identical |
| **[verify_framing.py](../../15차/verify_framing.py)** | `read` L8–9, `load` L10–10, `calc` L52–59 | Public portability adaptation |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

### Exact source settings

| Module | Line | Constructor / seed |
| :--- | :--- | :--- |
| **train_framing.py** | L16 | SEED=20261215 |
| **train_framing.py** | L47–47 | DummyClassifier(strategy='prior') |
| **train_framing.py** | L51–51 | LogisticRegression(C=1,max_iter=1000) |
| **train_framing.py** | L51–51 | RandomForestClassifier(n_estimators=100,max_depth=10,min_samples_leaf=100,n_jobs=2,random_state=SEED) |
| **train_framing.py** | L51–51 | MLPClassifier(hidden_layer_sizes=(32,16),alpha=1,learning_rate_init=.001,max_iter=300,early_stopping=True,n_iter_no_change=20,random_state=SEED) |

<details>
<summary><strong>Complete fixed-design fields</strong></summary>

| File | Field | Exact value |
| :---: | :--- | :--- |
| **학습전_고정설계.json** | seed | 20261215 |
| **학습전_고정설계.json** | fixed_before_first_fit | true |
| **학습전_고정설계.json** | preregistered | false |
| **학습전_고정설계.json** | outcome_counts_seen | true |
| **학습전_고정설계.json** | prior_round_results_seen | true |
| **학습전_고정설계.json** | question | "Does message framing add predictive value beyond age, gender and wording version in country-code holdout samples?" |
| **학습전_고정설계.json** | outcome | "C1_infoseeking == 1 (yes to a question about wanting information at study end), not observed click or purchase" |
| **학습전_고정설계.json** | features.base | ["age", "gender", "version"] |
| **학습전_고정설계.json** | features.frame | ["age", "gender", "version", "frame"] |
| **학습전_고정설계.json** | models | "one shared Mean prior plus Logistic, RandomForest, MLP each with base and added-frame inputs; exactly7 fits" |
| **학습전_고정설계.json** | settings.Logistic.C | 1 |
| **학습전_고정설계.json** | settings.Logistic.max_iter | 1000 |
| **학습전_고정설계.json** | settings.RandomForest.n_estimators | 100 |
| **학습전_고정설계.json** | settings.RandomForest.max_depth | 10 |
| **학습전_고정설계.json** | settings.RandomForest.min_samples_leaf | 100 |
| **학습전_고정설계.json** | settings.RandomForest.n_jobs | 2 |
| **학습전_고정설계.json** | settings.MLP.hidden_layer_sizes | [32, 16] |
| **학습전_고정설계.json** | settings.MLP.alpha | 1 |
| **학습전_고정설계.json** | settings.MLP.learning_rate_init | 0.001 |
| **학습전_고정설계.json** | settings.MLP.max_iter | 300 |
| **학습전_고정설계.json** | settings.MLP.early_stopping | true |
| **학습전_고정설계.json** | settings.MLP.n_iter_no_change | 20 |
| **학습전_고정설계.json** | weights | "equal total training weight per foreign country/region code; standardization and categories fitted on training only" |
| **학습전_고정설계.json** | holdout_codes | ["KOR", "JPN", "CHN", "HKG", "MAC", "TWN", "PRK"] |
| **학습전_고정설계.json** | sample_sha256 | "f4b8415bd30d716782dbcb4b6c0c97150720754b4494e507f62f4482c6e7b5e9" |
| **학습전_고정설계.json** | metrics | ["Brier score", "log loss", "mean prediction bias"] |
| **학습전_고정설계.json** | evaluations | "full and six-randomized-group-balanced existing subsets, each country separately" |
| **학습전_고정설계.json** | uncertainty | "paired added-frame minus base Brier difference, 2000 within-six-group bootstrap replicates, fixed trained models, no multiplicity adjustment" |
| **학습전_고정설계.json** | stop_rule | "no target tuning, no extra seeds or architecture search, no stopping by favorable target score" |
| **학습전_고정설계.json** | limitations | ["respondent country position not representative domestic market", "binary self-report not validated behavior", "demographic/version inputs limited", "differences between fitted models not causal framing effects", "do not assert novelty from absence in a short search"] |
| **학습전_분할검증.json** | created_at | "2026-12-03T22:41:10.505014+09:00" |
| **학습전_분할검증.json** | eligible_before_country_threshold | 16019 |
| **학습전_분할검증.json** | train_n | 13998 |
| **학습전_분할검증.json** | train_country_codes | 47 |
| **학습전_분할검증.json** | target_n.Korea (the Republic of) - KOR | 282 |
| **학습전_분할검증.json** | target_n.China - CHN | 452 |
| **학습전_분할검증.json** | target_n.Japan - JPN | 1036 |
| **학습전_분할검증.json** | balanced_each | 282 |
| **학습전_분할검증.json** | balanced_six_groups.1 | 57 |
| **학습전_분할검증.json** | balanced_six_groups.2 | 47 |
| **학습전_분할검증.json** | balanced_six_groups.3 | 45 |
| **학습전_분할검증.json** | balanced_six_groups.4 | 41 |
| **학습전_분할검증.json** | balanced_six_groups.5 | 55 |
| **학습전_분할검증.json** | balanced_six_groups.6 | 37 |
| **학습전_분할검증.json** | exclusions.group_or_outcome_invalid | 823 |
| **학습전_분할검증.json** | exclusions.age_invalid | 267 |
| **학습전_분할검증.json** | exclusions.age_range | 133 |
| **학습전_분할검증.json** | exclusions.country_missing_or_ambiguous | 356 |
| **학습전_분할검증.json** | exclusions.consent_not_confirmed | 83 |
| **학습전_분할검증.json** | exclusions.repeated_or_conflicting_records | 2 |
| **학습전_분할검증.json** | exclusions.source_duplicate_flag | 1 |
| **학습전_분할검증.json** | exclusions.participant_unmatched | 1 |
| **학습전_분할검증.json** | sample_sha256 | "f4b8415bd30d716782dbcb4b6c0c97150720754b4494e507f62f4482c6e7b5e9" |
| **학습전_분할검증.json** | response_people_not_in_round13 | 499 |
| **학습전_분할검증.json** | overlap_with_round13 | 15269 |
| **학습전_분할검증.json** | newly_recruited_participants | 0 |
| **학습전_분할검증.json** | target_language_counts.Korea (the Republic of) - KOR.korean | 279 |
| **학습전_분할검증.json** | target_language_counts.Korea (the Republic of) - KOR.english | 2 |
| **학습전_분할검증.json** | target_language_counts.Korea (the Republic of) - KOR.german | 1 |
| **학습전_분할검증.json** | target_language_counts.China - CHN.chinesesimple | 444 |
| **학습전_분할검증.json** | target_language_counts.China - CHN.chinesetraditional | 2 |
| **학습전_분할검증.json** | target_language_counts.China - CHN.english | 6 |
| **학습전_분할검증.json** | target_language_counts.Japan - JPN.japanese | 1035 |
| **학습전_분할검증.json** | target_language_counts.Japan - JPN.norwegian | 1 |
| **학습전_분할검증.json** | country_position_not_residence_verification | true |

</details>

<a id="reading-level-4"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 14](round14.md#reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | This is a separate Study1, not a repair of round-14 measurement failure.<br>There are 15,269 overlaps with earlier samples; the additional 499 are existing public respondents, not new recruits. |
| **Evidence** | Seven fits comprise one Mean model plus Logistic/RF/MLP with and without framing; 42 evaluation rows and 18 difference intervals.<br>Both MLPs ran 22 iterations. |
| **Failure / limit** | There are 2,000 conditional bootstrap resamples with fixed models.<br>Eight of nine full-sample and 16 of 18 full/balanced intervals include zero; refitting uncertainty, multiplicity adjustment and causal effects are not covered. |


<a id="reading-level-5"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 14](round14.md#reading-level-5)

| Technical decision | Evidence / boundary |
| :--- | :--- |
| **Data unit** | Separate Study1: 545,660 item rows and 34,505 numeric fields checked; training 13,998 across 47 locations; evaluation 1,770 (K282/C452/J1036); balanced 846 (282 each). |
| **Exact settings** | Full-evaluation Brier scores (Mean / MLP base / MLP frame) are K .143152/.147063/.153113, C .127816/.133055/.133793 and J .109374/.120232/.118932.<br>Lower is better; both MLPs are worse than Mean in all three locations. |
| **Inference** | There are 2,000 conditional bootstrap resamples with fixed models.<br>Eight of nine full-sample and 16 of 18 full/balanced intervals include zero; refitting uncertainty, multiplicity adjustment and causal effects are not covered. |

### Original aggregate artifacts

| Artifact | Bytes | SHA-256 |
| :--- | ---: | :--- |
| **[연구1_항목점검.json](../../15차/연구1_항목점검.json)** | 5220 | `b275fac855068d1a598b92b64d7ed3df0a93cef407d74e2a872702760ec728a6` |
| **[원자료_다운로드검증.json](../../15차/원자료_다운로드검증.json)** | 383 | `e451b8abfee53e15681865667eb3a4ce0c813ed53637abcdd06736b9cf44179f` |
| **[추출검증.json](../../15차/추출검증.json)** | 1195 | `bee6b8885fdbcb8a138c7a31654938865f7bcc03b8a479a24dfb0de894e0d466` |
| **[학습전_고정설계.json](../../15차/학습전_고정설계.json)** | 2286 | `f266e05c54e87e1a47a1fe8062e65165ea085c2aee4157a52ab798dcdb56aeb6` |
| **[학습전_분할검증.json](../../15차/학습전_분할검증.json)** | 1299 | `008c5e101d6da7412ec0d42636668ecad9a5f813b76b5e725c17bbb5349b0276` |
| **[결과/구간_별도산술검증.json](../../15차/결과/구간_별도산술검증.json)** | 302 | `747f0ebca81f18363b429afc8574dd45b59342018b492b5166c6f10faaadbcf9` |
| **[결과/별도검증.json](../../15차/결과/별도검증.json)** | 473 | `88dc4f5e06fae98018e75feed18be051b9f43118ce74bc73c2a7bedd2767dbd6` |
| **[결과/평가.json](../../15차/결과/평가.json)** | 15232 | `4f17ecc5eb990541a02a0f95849a0c4b3897aca4998cdab9eaa0066e68dad2ae` |
| **[결과/프레이밍_추가가치_구간.json](../../15차/결과/프레이밍_추가가치_구간.json)** | 4408 | `bc2383832fd1fe2c30945b15230c84d4e568a8bee4ad0d6be63515be5ea3e46d` |
| **[결과/학습영수증.json](../../15차/결과/학습영수증.json)** | 1747 | `c7feca5a4c547d37be80c930eb71ec4be9d63fc4fa3b3d88fdbf84a723d05a9a` |

Aggregate files above are byte-identical to the selected local originals. Read full precision in the linked files; rounded explanatory numbers do not replace them.

Publication checks cover source equality, arithmetic and documentation, not a new scientific run.

### Exact source settings

| Module | Line | Constructor / seed |
| :--- | :--- | :--- |
| **train_framing.py** | L16 | SEED=20261215 |
| **train_framing.py** | L47–47 | DummyClassifier(strategy='prior') |
| **train_framing.py** | L51–51 | LogisticRegression(C=1,max_iter=1000) |
| **train_framing.py** | L51–51 | RandomForestClassifier(n_estimators=100,max_depth=10,min_samples_leaf=100,n_jobs=2,random_state=SEED) |
| **train_framing.py** | L51–51 | MLPClassifier(hidden_layer_sizes=(32,16),alpha=1,learning_rate_init=.001,max_iter=300,early_stopping=True,n_iter_no_change=20,random_state=SEED) |

<details>
<summary><strong>Complete fixed-design fields</strong></summary>

| File | Field | Exact value |
| :---: | :--- | :--- |
| **학습전_고정설계.json** | seed | 20261215 |
| **학습전_고정설계.json** | fixed_before_first_fit | true |
| **학습전_고정설계.json** | preregistered | false |
| **학습전_고정설계.json** | outcome_counts_seen | true |
| **학습전_고정설계.json** | prior_round_results_seen | true |
| **학습전_고정설계.json** | question | "Does message framing add predictive value beyond age, gender and wording version in country-code holdout samples?" |
| **학습전_고정설계.json** | outcome | "C1_infoseeking == 1 (yes to a question about wanting information at study end), not observed click or purchase" |
| **학습전_고정설계.json** | features.base | ["age", "gender", "version"] |
| **학습전_고정설계.json** | features.frame | ["age", "gender", "version", "frame"] |
| **학습전_고정설계.json** | models | "one shared Mean prior plus Logistic, RandomForest, MLP each with base and added-frame inputs; exactly7 fits" |
| **학습전_고정설계.json** | settings.Logistic.C | 1 |
| **학습전_고정설계.json** | settings.Logistic.max_iter | 1000 |
| **학습전_고정설계.json** | settings.RandomForest.n_estimators | 100 |
| **학습전_고정설계.json** | settings.RandomForest.max_depth | 10 |
| **학습전_고정설계.json** | settings.RandomForest.min_samples_leaf | 100 |
| **학습전_고정설계.json** | settings.RandomForest.n_jobs | 2 |
| **학습전_고정설계.json** | settings.MLP.hidden_layer_sizes | [32, 16] |
| **학습전_고정설계.json** | settings.MLP.alpha | 1 |
| **학습전_고정설계.json** | settings.MLP.learning_rate_init | 0.001 |
| **학습전_고정설계.json** | settings.MLP.max_iter | 300 |
| **학습전_고정설계.json** | settings.MLP.early_stopping | true |
| **학습전_고정설계.json** | settings.MLP.n_iter_no_change | 20 |
| **학습전_고정설계.json** | weights | "equal total training weight per foreign country/region code; standardization and categories fitted on training only" |
| **학습전_고정설계.json** | holdout_codes | ["KOR", "JPN", "CHN", "HKG", "MAC", "TWN", "PRK"] |
| **학습전_고정설계.json** | sample_sha256 | "f4b8415bd30d716782dbcb4b6c0c97150720754b4494e507f62f4482c6e7b5e9" |
| **학습전_고정설계.json** | metrics | ["Brier score", "log loss", "mean prediction bias"] |
| **학습전_고정설계.json** | evaluations | "full and six-randomized-group-balanced existing subsets, each country separately" |
| **학습전_고정설계.json** | uncertainty | "paired added-frame minus base Brier difference, 2000 within-six-group bootstrap replicates, fixed trained models, no multiplicity adjustment" |
| **학습전_고정설계.json** | stop_rule | "no target tuning, no extra seeds or architecture search, no stopping by favorable target score" |
| **학습전_고정설계.json** | limitations | ["respondent country position not representative domestic market", "binary self-report not validated behavior", "demographic/version inputs limited", "differences between fitted models not causal framing effects", "do not assert novelty from absence in a short search"] |
| **학습전_분할검증.json** | created_at | "2026-12-03T22:41:10.505014+09:00" |
| **학습전_분할검증.json** | eligible_before_country_threshold | 16019 |
| **학습전_분할검증.json** | train_n | 13998 |
| **학습전_분할검증.json** | train_country_codes | 47 |
| **학습전_분할검증.json** | target_n.Korea (the Republic of) - KOR | 282 |
| **학습전_분할검증.json** | target_n.China - CHN | 452 |
| **학습전_분할검증.json** | target_n.Japan - JPN | 1036 |
| **학습전_분할검증.json** | balanced_each | 282 |
| **학습전_분할검증.json** | balanced_six_groups.1 | 57 |
| **학습전_분할검증.json** | balanced_six_groups.2 | 47 |
| **학습전_분할검증.json** | balanced_six_groups.3 | 45 |
| **학습전_분할검증.json** | balanced_six_groups.4 | 41 |
| **학습전_분할검증.json** | balanced_six_groups.5 | 55 |
| **학습전_분할검증.json** | balanced_six_groups.6 | 37 |
| **학습전_분할검증.json** | exclusions.group_or_outcome_invalid | 823 |
| **학습전_분할검증.json** | exclusions.age_invalid | 267 |
| **학습전_분할검증.json** | exclusions.age_range | 133 |
| **학습전_분할검증.json** | exclusions.country_missing_or_ambiguous | 356 |
| **학습전_분할검증.json** | exclusions.consent_not_confirmed | 83 |
| **학습전_분할검증.json** | exclusions.repeated_or_conflicting_records | 2 |
| **학습전_분할검증.json** | exclusions.source_duplicate_flag | 1 |
| **학습전_분할검증.json** | exclusions.participant_unmatched | 1 |
| **학습전_분할검증.json** | sample_sha256 | "f4b8415bd30d716782dbcb4b6c0c97150720754b4494e507f62f4482c6e7b5e9" |
| **학습전_분할검증.json** | response_people_not_in_round13 | 499 |
| **학습전_분할검증.json** | overlap_with_round13 | 15269 |
| **학습전_분할검증.json** | newly_recruited_participants | 0 |
| **학습전_분할검증.json** | target_language_counts.Korea (the Republic of) - KOR.korean | 279 |
| **학습전_분할검증.json** | target_language_counts.Korea (the Republic of) - KOR.english | 2 |
| **학습전_분할검증.json** | target_language_counts.Korea (the Republic of) - KOR.german | 1 |
| **학습전_분할검증.json** | target_language_counts.China - CHN.chinesesimple | 444 |
| **학습전_분할검증.json** | target_language_counts.China - CHN.chinesetraditional | 2 |
| **학습전_분할검증.json** | target_language_counts.China - CHN.english | 6 |
| **학습전_분할검증.json** | target_language_counts.Japan - JPN.japanese | 1035 |
| **학습전_분할검증.json** | target_language_counts.Japan - JPN.norwegian | 1 |
| **학습전_분할검증.json** | country_position_not_residence_verification | true |

</details>

### Recorded evaluation metrics

**Lower MAE/RMSE/Brier is better.** Rows are protocol- and denominator-specific; rounded values below retain original full precision in the linked JSON. Especially in round 8, conditional_users and conditional_stress are different estimands.

| Model | Location / dataset | Sample | Protocol / variant | n | MAE | RMSE | Brier |
| :---: | :--- | :--- | :--- | ---: | :--- | :--- | ---: |
| **Mean** | Japan - JPN | full | shared | 1036 | — | — | 0.109373721 |
| **Mean** | China - CHN | full | shared | 452 | — | — | 0.127815731 |
| **Mean** | Korea (the Republic of) - KOR | full | shared | 282 | — | — | 0.143152207 |
| **Mean** | Japan - JPN | balanced | shared | 282 | — | — | 0.111832537 |
| **Mean** | China - CHN | balanced | shared | 282 | — | — | 0.124012408 |
| **Mean** | Korea (the Republic of) - KOR | balanced | shared | 282 | — | — | 0.143152207 |
| **Logistic** | Japan - JPN | full | base | 1036 | — | — | 0.0940085355 |
| **Logistic** | China - CHN | full | base | 452 | — | — | 0.134433549 |
| **Logistic** | Korea (the Republic of) - KOR | full | base | 282 | — | — | 0.135767606 |
| **Logistic** | Japan - JPN | balanced | base | 282 | — | — | 0.0971990516 |
| **Logistic** | China - CHN | balanced | base | 282 | — | — | 0.127503973 |
| **Logistic** | Korea (the Republic of) - KOR | balanced | base | 282 | — | — | 0.135767606 |
| **Logistic** | Japan - JPN | full | frame | 1036 | — | — | 0.0940710733 |
| **Logistic** | China - CHN | full | frame | 452 | — | — | 0.134726007 |
| **Logistic** | Korea (the Republic of) - KOR | full | frame | 282 | — | — | 0.135656381 |
| **Logistic** | Japan - JPN | balanced | frame | 282 | — | — | 0.0973434504 |
| **Logistic** | China - CHN | balanced | frame | 282 | — | — | 0.127436321 |
| **Logistic** | Korea (the Republic of) - KOR | balanced | frame | 282 | — | — | 0.135656381 |
| **RandomForest** | Japan - JPN | full | base | 1036 | — | — | 0.0969016148 |
| **RandomForest** | China - CHN | full | base | 452 | — | — | 0.133573453 |
| **RandomForest** | Korea (the Republic of) - KOR | full | base | 282 | — | — | 0.137012103 |
| **RandomForest** | Japan - JPN | balanced | base | 282 | — | — | 0.100157073 |
| **RandomForest** | China - CHN | balanced | base | 282 | — | — | 0.12650226 |
| **RandomForest** | Korea (the Republic of) - KOR | balanced | base | 282 | — | — | 0.137012103 |
| **RandomForest** | Japan - JPN | full | frame | 1036 | — | — | 0.0966004003 |
| **RandomForest** | China - CHN | full | frame | 452 | — | — | 0.132771201 |
| **RandomForest** | Korea (the Republic of) - KOR | full | frame | 282 | — | — | 0.136508413 |
| **RandomForest** | Japan - JPN | balanced | frame | 282 | — | — | 0.0998389339 |
| **RandomForest** | China - CHN | balanced | frame | 282 | — | — | 0.126099918 |
| **RandomForest** | Korea (the Republic of) - KOR | balanced | frame | 282 | — | — | 0.136508413 |
| **MLP** | Japan - JPN | full | base | 1036 | — | — | 0.120232204 |
| **MLP** | China - CHN | full | base | 452 | — | — | 0.133054542 |
| **MLP** | Korea (the Republic of) - KOR | full | base | 282 | — | — | 0.147062754 |
| **MLP** | Japan - JPN | balanced | base | 282 | — | — | 0.122606561 |
| **MLP** | China - CHN | balanced | base | 282 | — | — | 0.129910239 |
| **MLP** | Korea (the Republic of) - KOR | balanced | base | 282 | — | — | 0.147062754 |
| **MLP** | Japan - JPN | full | frame | 1036 | — | — | 0.118932448 |
| **MLP** | China - CHN | full | frame | 452 | — | — | 0.133793283 |
| **MLP** | Korea (the Republic of) - KOR | full | frame | 282 | — | — | 0.153113394 |
| **MLP** | Japan - JPN | balanced | frame | 282 | — | — | 0.121641379 |
| **MLP** | China - CHN | balanced | frame | 282 | — | — | 0.132330582 |
| **MLP** | Korea (the Republic of) - KOR | balanced | frame | 282 | — | — | 0.153113394 |
