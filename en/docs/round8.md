<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../8%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md">한국어</a> &nbsp; · &nbsp; <a href="round8.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&amp;view=doc&amp;file=en%2Fdocs%2Fround8.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Round 8 · Sharing prediction and conditional-use limits

[한국어](../../8차/docs/차수설명.md)

<a id="reading-level-1"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 7](round7.md#reading-level-1) · [Next: 9](round9.md#reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We compared the populations to which user-conditional sharing probabilities can be applied. | There are 16 fits, 120 evaluation rows and 48 difference intervals. |

**Meaning.** Scores with different denominators must not be ranked as performance on the same population. No new participants were recruited.

<a id="reading-level-2"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 7](round7.md#reading-level-2) · [Next: 9](round9.md#reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | Training has 50,868 rows across 60 locations (37,885 users); evaluation has 2,722 rows (K580/C814/J1328); balanced evaluation has 1,740 (580 each). |
| **Inputs and processing** | Mean, Logistic, Random Forest and MLP model families are applied to four tasks; user-conditional evaluation is separated from all-response stress application. |
| **Output** | There are 16 fits, 120 evaluation rows and 48 difference intervals. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<a id="reading-level-3"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 7](round7.md#reading-level-3) · [Next: 9](round9.md#reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | conditional_stress deliberately applies user-conditional probabilities to everyone as a misuse check.<br>Its denominator and estimand differ from conditional_users. |
| **Input contract** | Mean, Logistic, Random Forest and MLP model families are applied to four tasks; user-conditional evaluation is separated from all-response stress application. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **[train_sharing.py](../../8차/train_sharing.py)** | `save` L19–19, `prep` L20–21, `make` L22–25, `prob` L26–27, `metrics` L28–30, `main` L31–83 | Public portability adaptation |
| **[verify_sharing.py](../../8차/verify_sharing.py)** | `main` L6–49 | Public portability adaptation |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

### Exact source settings

| Module | Line | Constructor / seed |
| :--- | :--- | :--- |
| **train_sharing.py** | L17 | SEED=20261208 |
| **train_sharing.py** | L23–23 | DummyClassifier(strategy='prior') |
| **train_sharing.py** | L24–24 | LogisticRegression(C=1,max_iter=1000) |
| **train_sharing.py** | L24–24 | RandomForestClassifier(n_estimators=100,max_depth=10,min_samples_leaf=100,random_state=SEED,n_jobs=2) |
| **train_sharing.py** | L24–24 | MLPClassifier(hidden_layer_sizes=(32,16),alpha=1,learning_rate_init=.001,max_iter=300,early_stopping=True,n_iter_no_change=20,random_state=SEED) |

<details>
<summary><strong>Complete fixed-design fields</strong></summary>

| File | Field | Exact value |
| :---: | :--- | :--- |
| **결과/固定設定.json** | seed | 20261208 |
| **결과/固定設定.json** | source_sha256 | "f8eb817eae4f7539b511fea6c59014387c0ad2861bd280aef8072b1300006b8c" |
| **결과/固定設定.json** | raw_codes.0 | "unwilling" |
| **결과/固定設定.json** | raw_codes.1 | "willing" |
| **결과/固定設定.json** | raw_codes.2 | "does not use social media" |
| **결과/固定設定.json** | primary_event | "Share == 1 among all respondents with known 0/1/2 category; 0 and 2 are distinct raw categories" |
| **결과/固定設定.json** | protocols.all_binary | "P(willing) trained on known categories; nonuser is not relabeled refusal" |
| **결과/固定設定.json** | protocols.joint_three_class | "P(willing) from 3-category model" |
| **결과/固定設定.json** | protocols.hurdle | "P(user) × P(willing &#124; user)" |
| **결과/固定設定.json** | protocols.conditional_stress | "P(willing &#124; user) intentionally applied to all for a labeled misuse stress test, not primary comparison" |
| **결과/固定設定.json** | protocols.conditional_users | "correct users-only evaluation, different estimand/denominator" |
| **결과/固定設定.json** | features | ["Age", "Gender", "Education.2", "condName"] |
| **결과/固定設定.json** | excluded | "target countries in all fits; SystemJust globally; missing IDs/condition/Share; political orientation, income, SES, language, IDs, country, teams, timers, beliefs, task outcomes" |
| **결과/固定設定.json** | weight | "same base weights for all tasks: each foreign country equal total weight on all known categories; users subset retains relative base weights" |
| **결과/固定設定.json** | settings | "Mean prior; Logistic C1 max_iter1000; RF100 depth10 leaf100; MLP32,16 alpha1 lr.001 max_iter300 early_stopping20; seed fixed" |
| **결과/固定設定.json** | scope | "exploratory follow-up after previous results, no preregistration or fresh blinded data; same source participants, not new people" |
| **결과/固定設定.json** | stop_rule | "exactly 16 fitted models, fixed settings; no search on target results" |

</details>

<a id="reading-level-4"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 7](round7.md#reading-level-4) · [Next: 9](round9.md#reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | Sharing prediction builds on the release, missingness and nonuser distinctions established in round 7. |
| **Evidence** | There are 16 fits, 120 evaluation rows and 48 difference intervals. |
| **Failure / limit** | Scores with different denominators must not be ranked as performance on the same population.<br>No new participants were recruited. |


<a id="reading-level-5"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 7](round7.md#reading-level-5) · [Next: 9](round9.md#reading-level-5)

| Technical decision | Evidence / boundary |
| :--- | :--- |
| **Data unit** | Training has 50,868 rows across 60 locations (37,885 users); evaluation has 2,722 rows (K580/C814/J1328); balanced evaluation has 1,740 (580 each). |
| **Exact settings** | conditional_stress deliberately applies user-conditional probabilities to everyone as a misuse check.<br>Its denominator and estimand differ from conditional_users. |
| **Inference** | Scores with different denominators must not be ranked as performance on the same population.<br>No new participants were recruited. |

### Original aggregate artifacts

| Artifact | Bytes | SHA-256 |
| :--- | ---: | :--- |
| **[결과/Logistic_fit_receipts.json](../../8차/결과/Logistic_fit_receipts.json)** | 696 | `ffdbc3c5458caf01f4314e5117f486aac07e727d849a92e81a7f6debc618f5dd` |
| **[결과/Mean_fit_receipts.json](../../8차/결과/Mean_fit_receipts.json)** | 696 | `15cf6c36d791d2bfc2cfeedcb20e58bb13ed702fa9d178d8471f66c629298fe1` |
| **[결과/MLP_fit_receipts.json](../../8차/결과/MLP_fit_receipts.json)** | 696 | `73dce0377093ab53b60b279a0b3e5af6b8add06cdefcd65a82d9d987e6f65b66` |
| **[결과/RandomForest_fit_receipts.json](../../8차/결과/RandomForest_fit_receipts.json)** | 696 | `01b58ad039c40346439da533a76112c2e5e3036f662c1f20973d6faee142165e` |
| **[결과/固定設定.json](../../8차/결과/固定設定.json)** | 1604 | `6ac08d9bb6e6d7ab3518a63f20ad7c8466f2132469cc1d2ccc79ba22e7e898ca` |
| **[결과/有効手法_差分不確実性.json](../../8차/결과/有効手法_差分不確実性.json)** | 23220 | `539adf4b43d352178c2094a5c7bf1cf2b900d386ffcb2cd14eee8df4034ff715` |
| **[결과/評価.json](../../8차/결과/評価.json)** | 44424 | `bbf0c4ca412d9f982b634b4fce98eb12c9102c5cdd0741c9c14b7c4bf7759743` |
| **[결과/資料分割.json](../../8차/결과/資料分割.json)** | 520 | `4fe247e6955ffb7985cd4a5f810170eb30146f036680d327dea133e24bcf9def` |
| **[결과/재계산검증.json](../../8차/결과/재계산검증.json)** | 446 | `009626286653185eb257545e28a2b698ec715107ab1acc3a9b971cef16cb0475` |

Aggregate files above are byte-identical to the selected local originals. Read full precision in the linked files; rounded explanatory numbers do not replace them.

Publication checks cover source equality, arithmetic and documentation, not a new scientific run.

### Exact source settings

| Module | Line | Constructor / seed |
| :--- | :--- | :--- |
| **train_sharing.py** | L17 | SEED=20261208 |
| **train_sharing.py** | L23–23 | DummyClassifier(strategy='prior') |
| **train_sharing.py** | L24–24 | LogisticRegression(C=1,max_iter=1000) |
| **train_sharing.py** | L24–24 | RandomForestClassifier(n_estimators=100,max_depth=10,min_samples_leaf=100,random_state=SEED,n_jobs=2) |
| **train_sharing.py** | L24–24 | MLPClassifier(hidden_layer_sizes=(32,16),alpha=1,learning_rate_init=.001,max_iter=300,early_stopping=True,n_iter_no_change=20,random_state=SEED) |

<details>
<summary><strong>Complete fixed-design fields</strong></summary>

| File | Field | Exact value |
| :---: | :--- | :--- |
| **결과/固定設定.json** | seed | 20261208 |
| **결과/固定設定.json** | source_sha256 | "f8eb817eae4f7539b511fea6c59014387c0ad2861bd280aef8072b1300006b8c" |
| **결과/固定設定.json** | raw_codes.0 | "unwilling" |
| **결과/固定設定.json** | raw_codes.1 | "willing" |
| **결과/固定設定.json** | raw_codes.2 | "does not use social media" |
| **결과/固定設定.json** | primary_event | "Share == 1 among all respondents with known 0/1/2 category; 0 and 2 are distinct raw categories" |
| **결과/固定設定.json** | protocols.all_binary | "P(willing) trained on known categories; nonuser is not relabeled refusal" |
| **결과/固定設定.json** | protocols.joint_three_class | "P(willing) from 3-category model" |
| **결과/固定設定.json** | protocols.hurdle | "P(user) × P(willing &#124; user)" |
| **결과/固定設定.json** | protocols.conditional_stress | "P(willing &#124; user) intentionally applied to all for a labeled misuse stress test, not primary comparison" |
| **결과/固定設定.json** | protocols.conditional_users | "correct users-only evaluation, different estimand/denominator" |
| **결과/固定設定.json** | features | ["Age", "Gender", "Education.2", "condName"] |
| **결과/固定設定.json** | excluded | "target countries in all fits; SystemJust globally; missing IDs/condition/Share; political orientation, income, SES, language, IDs, country, teams, timers, beliefs, task outcomes" |
| **결과/固定設定.json** | weight | "same base weights for all tasks: each foreign country equal total weight on all known categories; users subset retains relative base weights" |
| **결과/固定設定.json** | settings | "Mean prior; Logistic C1 max_iter1000; RF100 depth10 leaf100; MLP32,16 alpha1 lr.001 max_iter300 early_stopping20; seed fixed" |
| **결과/固定設定.json** | scope | "exploratory follow-up after previous results, no preregistration or fresh blinded data; same source participants, not new people" |
| **결과/固定設定.json** | stop_rule | "exactly 16 fitted models, fixed settings; no search on target results" |

</details>

### Recorded evaluation metrics

**Lower MAE/RMSE/Brier is better.** Rows are protocol- and denominator-specific; rounded values below retain original full precision in the linked JSON. Especially in round 8, conditional_users and conditional_stress are different estimands.

| Model | Location / dataset | Sample | Protocol / variant | n | MAE | RMSE | Brier |
| :---: | :--- | :--- | :--- | ---: | :--- | :--- | ---: |
| **Mean** | 한국 | full | all_binary | 580 | — | — | 0.252703614 |
| **Mean** | 한국 | full | joint_three_class | 580 | — | — | 0.252703614 |
| **Mean** | 한국 | full | hurdle | 580 | — | — | 0.252703614 |
| **Mean** | 한국 | full | conditional_stress | 580 | — | — | 0.256838165 |
| **Mean** | 한국 | full | conditional_users | 366 | — | — | 0.211887183 |
| **Mean** | 중국 | full | all_binary | 814 | — | — | 0.286031524 |
| **Mean** | 중국 | full | joint_three_class | 814 | — | — | 0.286031524 |
| **Mean** | 중국 | full | hurdle | 814 | — | — | 0.286031524 |
| **Mean** | 중국 | full | conditional_stress | 814 | — | — | 0.211753681 |
| **Mean** | 중국 | full | conditional_users | 806 | — | — | 0.210543127 |
| **Mean** | 일본 | full | all_binary | 1328 | — | — | 0.213774507 |
| **Mean** | 일본 | full | joint_three_class | 1328 | — | — | 0.213774507 |
| **Mean** | 일본 | full | hurdle | 1328 | — | — | 0.213774507 |
| **Mean** | 일본 | full | conditional_stress | 1328 | — | — | 0.309499697 |
| **Mean** | 일본 | full | conditional_users | 860 | — | — | 0.296321006 |
| **Mean** | 한국 | balanced | all_binary | 580 | — | — | 0.252703614 |
| **Mean** | 한국 | balanced | joint_three_class | 580 | — | — | 0.252703614 |
| **Mean** | 한국 | balanced | hurdle | 580 | — | — | 0.252703614 |
| **Mean** | 한국 | balanced | conditional_stress | 580 | — | — | 0.256838165 |
| **Mean** | 한국 | balanced | conditional_users | 366 | — | — | 0.211887183 |
| **Mean** | 중국 | balanced | all_binary | 580 | — | — | 0.287950892 |
| **Mean** | 중국 | balanced | joint_three_class | 580 | — | — | 0.287950892 |
| **Mean** | 중국 | balanced | hurdle | 580 | — | — | 0.287950892 |
| **Mean** | 중국 | balanced | conditional_stress | 580 | — | — | 0.209157247 |
| **Mean** | 중국 | balanced | conditional_users | 574 | — | — | 0.207855229 |
| **Mean** | 일본 | balanced | all_binary | 580 | — | — | 0.214486061 |
| **Mean** | 일본 | balanced | joint_three_class | 580 | — | — | 0.214486061 |
| **Mean** | 일본 | balanced | hurdle | 580 | — | — | 0.214486061 |
| **Mean** | 일본 | balanced | conditional_stress | 580 | — | — | 0.308537139 |
| **Mean** | 일본 | balanced | conditional_users | 372 | — | — | 0.294458105 |
| **Logistic** | 한국 | full | all_binary | 580 | — | — | 0.264312602 |
| **Logistic** | 한국 | full | joint_three_class | 580 | — | — | 0.264359395 |
| **Logistic** | 한국 | full | hurdle | 580 | — | — | 0.264413681 |
| **Logistic** | 한국 | full | conditional_stress | 580 | — | — | 0.263362188 |
| **Logistic** | 한국 | full | conditional_users | 366 | — | — | 0.228792519 |
| **Logistic** | 중국 | full | all_binary | 814 | — | — | 0.257640745 |
| **Logistic** | 중국 | full | joint_three_class | 814 | — | — | 0.257647321 |
| **Logistic** | 중국 | full | hurdle | 814 | — | — | 0.257640761 |
| **Logistic** | 중국 | full | conditional_stress | 814 | — | — | 0.199666767 |
| **Logistic** | 중국 | full | conditional_users | 806 | — | — | 0.19805657 |
| **Logistic** | 일본 | full | all_binary | 1328 | — | — | 0.203709251 |
| **Logistic** | 일본 | full | joint_three_class | 1328 | — | — | 0.203738686 |
| **Logistic** | 일본 | full | hurdle | 1328 | — | — | 0.203524005 |
| **Logistic** | 일본 | full | conditional_stress | 1328 | — | — | 0.294073036 |
| **Logistic** | 일본 | full | conditional_users | 860 | — | — | 0.288816527 |
| **Logistic** | 한국 | balanced | all_binary | 580 | — | — | 0.264312602 |
| **Logistic** | 한국 | balanced | joint_three_class | 580 | — | — | 0.264359395 |
| **Logistic** | 한국 | balanced | hurdle | 580 | — | — | 0.264413681 |
| **Logistic** | 한국 | balanced | conditional_stress | 580 | — | — | 0.263362188 |
| **Logistic** | 한국 | balanced | conditional_users | 366 | — | — | 0.228792519 |
| **Logistic** | 중국 | balanced | all_binary | 580 | — | — | 0.258852213 |
| **Logistic** | 중국 | balanced | joint_three_class | 580 | — | — | 0.25886932 |
| **Logistic** | 중국 | balanced | hurdle | 580 | — | — | 0.258818278 |
| **Logistic** | 중국 | balanced | conditional_stress | 580 | — | — | 0.196651865 |
| **Logistic** | 중국 | balanced | conditional_users | 574 | — | — | 0.195174612 |
| **Logistic** | 일본 | balanced | all_binary | 580 | — | — | 0.203000296 |
| **Logistic** | 일본 | balanced | joint_three_class | 580 | — | — | 0.20304536 |
| **Logistic** | 일본 | balanced | hurdle | 580 | — | — | 0.20281399 |
| **Logistic** | 일본 | balanced | conditional_stress | 580 | — | — | 0.292091925 |
| **Logistic** | 일본 | balanced | conditional_users | 372 | — | — | 0.286534289 |
| **RandomForest** | 한국 | full | all_binary | 580 | — | — | 0.264822299 |
| **RandomForest** | 한국 | full | joint_three_class | 580 | — | — | 0.264491605 |
| **RandomForest** | 한국 | full | hurdle | 580 | — | — | 0.266420007 |
| **RandomForest** | 한국 | full | conditional_stress | 580 | — | — | 0.265547205 |
| **RandomForest** | 한국 | full | conditional_users | 366 | — | — | 0.230315125 |
| **RandomForest** | 중국 | full | all_binary | 814 | — | — | 0.25726485 |
| **RandomForest** | 중국 | full | joint_three_class | 814 | — | — | 0.257428366 |
| **RandomForest** | 중국 | full | hurdle | 814 | — | — | 0.256864883 |
| **RandomForest** | 중국 | full | conditional_stress | 814 | — | — | 0.198044301 |
| **RandomForest** | 중국 | full | conditional_users | 806 | — | — | 0.196353663 |
| **RandomForest** | 일본 | full | all_binary | 1328 | — | — | 0.215983276 |
| **RandomForest** | 일본 | full | joint_three_class | 1328 | — | — | 0.216027838 |
| **RandomForest** | 일본 | full | hurdle | 1328 | — | — | 0.215569209 |
| **RandomForest** | 일본 | full | conditional_stress | 1328 | — | — | 0.304888749 |
| **RandomForest** | 일본 | full | conditional_users | 860 | — | — | 0.305486314 |
| **RandomForest** | 한국 | balanced | all_binary | 580 | — | — | 0.264822299 |
| **RandomForest** | 한국 | balanced | joint_three_class | 580 | — | — | 0.264491605 |
| **RandomForest** | 한국 | balanced | hurdle | 580 | — | — | 0.266420007 |
| **RandomForest** | 한국 | balanced | conditional_stress | 580 | — | — | 0.265547205 |
| **RandomForest** | 한국 | balanced | conditional_users | 366 | — | — | 0.230315125 |
| **RandomForest** | 중국 | balanced | all_binary | 580 | — | — | 0.259118322 |
| **RandomForest** | 중국 | balanced | joint_three_class | 580 | — | — | 0.259368616 |
| **RandomForest** | 중국 | balanced | hurdle | 580 | — | — | 0.25869728 |
| **RandomForest** | 중국 | balanced | conditional_stress | 580 | — | — | 0.195124504 |
| **RandomForest** | 중국 | balanced | conditional_users | 574 | — | — | 0.193481765 |
| **RandomForest** | 일본 | balanced | all_binary | 580 | — | — | 0.215674695 |
| **RandomForest** | 일본 | balanced | joint_three_class | 580 | — | — | 0.215785077 |
| **RandomForest** | 일본 | balanced | hurdle | 580 | — | — | 0.215301233 |
| **RandomForest** | 일본 | balanced | conditional_stress | 580 | — | — | 0.303744893 |
| **RandomForest** | 일본 | balanced | conditional_users | 372 | — | — | 0.302619422 |
| **MLP** | 한국 | full | all_binary | 580 | — | — | 0.264498711 |
| **MLP** | 한국 | full | joint_three_class | 580 | — | — | 0.266522131 |
| **MLP** | 한국 | full | hurdle | 580 | — | — | 0.262984027 |
| **MLP** | 한국 | full | conditional_stress | 580 | — | — | 0.264386115 |
| **MLP** | 한국 | full | conditional_users | 366 | — | — | 0.226488274 |
| **MLP** | 중국 | full | all_binary | 814 | — | — | 0.248324769 |
| **MLP** | 중국 | full | joint_three_class | 814 | — | — | 0.25248928 |
| **MLP** | 중국 | full | hurdle | 814 | — | — | 0.256780163 |
| **MLP** | 중국 | full | conditional_stress | 814 | — | — | 0.197236792 |
| **MLP** | 중국 | full | conditional_users | 806 | — | — | 0.195515034 |
| **MLP** | 일본 | full | all_binary | 1328 | — | — | 0.21982914 |
| **MLP** | 일본 | full | joint_three_class | 1328 | — | — | 0.215270245 |
| **MLP** | 일본 | full | hurdle | 1328 | — | — | 0.211525747 |
| **MLP** | 일본 | full | conditional_stress | 1328 | — | — | 0.305085068 |
| **MLP** | 일본 | full | conditional_users | 860 | — | — | 0.30132364 |
| **MLP** | 한국 | balanced | all_binary | 580 | — | — | 0.264498711 |
| **MLP** | 한국 | balanced | joint_three_class | 580 | — | — | 0.266522131 |
| **MLP** | 한국 | balanced | hurdle | 580 | — | — | 0.262984027 |
| **MLP** | 한국 | balanced | conditional_stress | 580 | — | — | 0.264386115 |
| **MLP** | 한국 | balanced | conditional_users | 366 | — | — | 0.226488274 |
| **MLP** | 중국 | balanced | all_binary | 580 | — | — | 0.249458737 |
| **MLP** | 중국 | balanced | joint_three_class | 580 | — | — | 0.254176735 |
| **MLP** | 중국 | balanced | hurdle | 580 | — | — | 0.258188526 |
| **MLP** | 중국 | balanced | conditional_stress | 580 | — | — | 0.194083155 |
| **MLP** | 중국 | balanced | conditional_users | 574 | — | — | 0.192408606 |
| **MLP** | 일본 | balanced | all_binary | 580 | — | — | 0.218880328 |
| **MLP** | 일본 | balanced | joint_three_class | 580 | — | — | 0.214692544 |
| **MLP** | 일본 | balanced | hurdle | 580 | — | — | 0.211106332 |
| **MLP** | 일본 | balanced | conditional_stress | 580 | — | — | 0.303072876 |
| **MLP** | 일본 | balanced | conditional_users | 372 | — | — | 0.298512297 |
