# Round 14 · Ordinal configural measurement checks

<!-- portfolio-doc-nav:start -->

[Project overview](../README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&view=doc&file=en%2Fdocs%2Fround14.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

[한국어](../../14%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md)

<!-- portfolio-doc-nav:end -->

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner

[Project](levels/level1.md) · [Previous: 13](round13.md#user-content-reading-level-1) · [Next: 15](round15.md#user-content-reading-level-1) · [Read this level in Korean](../../14%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-1)

| Question | Observed outcome |
| :--- | :--- |
| We checked whether four items support the same measurement structure across three locations. | In the full sample, robust CFI was 0.984377456, robust RMSEA was 0.17120266, and SRMR was 0.01616477.<br>In the fixed balanced subset of 283 respondents per location, the corresponding values were 0.976488, 0.21245953, and 0.018989.<br>Robust RMSEA exceeded the prespecified limit of 0.08 in both samples, so neither met the study’s configural fit criteria. |

**Meaning.** Convergence is not an invariance pass. No higher threshold/loading/intercept invariance or latent-mean comparisons were performed. DIF or translation error was not established.

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer

[Project](levels/level2.md) · [Previous: 13](round13.md#user-content-reading-level-2) · [Next: 15](round15.md#user-content-reading-level-2) · [Read this level in Korean](../../14%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-2)

| Component | What is counted / used |
| :--- | :--- |
| **Data** | A one-factor model uses four reactance items, reverse-scored as 8−response; full and balanced evaluation samples are checked separately. |
| **Inputs and processing** | Settings are WLSMV, theta, std.lv and Wu–Estabrook.<br>There are two configural fits and two same-engine refits using separately written direct syntax. |
| **Output** | In the full sample, robust CFI was 0.984377456, robust RMSEA was 0.17120266, and SRMR was 0.01616477.<br>In the fixed balanced subset of 283 respondents per location, the corresponding values were 0.976488, 0.21245953, and 0.018989.<br>Robust RMSEA exceeded the prespecified limit of 0.08 in both samples, so neither met the study’s configural fit criteria. |

**Order:** inspect eligible inputs → apply this round’s fixed procedure → calculate and check its outputs. This does not imply a new execution during publication review.

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner

[Project](levels/level3.md) · [Previous: 13](round13.md#user-content-reading-level-3) · [Next: 15](round15.md#user-content-reading-level-3) · [Read this level in Korean](../../14%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-3)

| Implementation | Details |
| :--- | :--- |
| **Configuration** | 144 thresholds, 24 loadings and 36 residuals were compared.<br>The empirical cumulative-probability/probit threshold cross-check differs by at most about 4.83e−6, prompting its arithmetic tolerance change from 1e−7 to 1e−5. Same-engine direct-syntax refit differences are zero; fit criteria were unchanged. |
| **Input contract** | Settings are WLSMV, theta, std.lv and Wu–Estabrook.<br>There are two configural fits and two same-engine refits using separately written direct syntax. |

| Module | Functions / source lines | Copy status |
| :--- | :--- | :--- |
| **[fit_measurement.R](../../14차/fit_measurement.R)** | Top-level program; do not import for inspection. | Public portability adaptation |
| **[prepare_measurement.py](../../14차/prepare_measurement.py)** | Top-level program; do not import for inspection. | Byte-identical |
| **[verify_and_decide.py](../../14차/verify_and_decide.py)** | `rows` L11–12, `load` L13–13 | Byte-identical |
| **[verify_measurement.R](../../14차/verify_measurement.R)** | Top-level program; do not import for inspection. | Public portability adaptation |

**Execution prerequisites.** Read the [environment and input contract](../../docs/REPRODUCIBILITY.md). Original respondent records, row-level predictions and fitted models are deliberately not bundled. Some checks also require original run metadata. Installing dependencies alone does not reproduce the experiment.

<details>
<summary><strong>Complete fixed-design fields</strong></summary>

| File | Field | Exact value |
| :---: | :--- | :--- |
| **실행전_고정설계.json** | created_at | "2026-12-03T22:25:23.123357+09:00" |
| **실행전_고정설계.json** | round | 14 |
| **실행전_고정설계.json** | status | "fixed_before_first_CFA_fit_not_preregistered" |
| **실행전_고정설계.json** | previous_round_results_seen | true |
| **실행전_고정설계.json** | current_CFA_results_seen | false |
| **실행전_고정설계.json** | source_sha256 | "66f564b7867ae0ec081fabf290555a5b8b24c67c7857a257b5c2f57993b0550e" |
| **실행전_고정설계.json** | input_sha256 | "7b4146382d72d98014fe6ea55b0eff476c256ffd78dd42fd9a60600bd64121b3" |
| **실행전_고정설계.json** | n | 1789 |
| **실행전_고정설계.json** | country_n.KOR | 283 |
| **실행전_고정설계.json** | country_n.CHN | 460 |
| **실행전_고정설계.json** | country_n.JPN | 1046 |
| **실행전_고정설계.json** | balanced_country_n.KOR | 283 |
| **실행전_고정설계.json** | balanced_country_n.JPN | 283 |
| **실행전_고정설계.json** | balanced_country_n.CHN | 283 |
| **실행전_고정설계.json** | items_reversed_as_8_minus_raw | ["C3_defy_aggravating", "C3_defy_intrusion", "C3_defy_opposite", "C3_defy_resist"] |
| **실행전_고정설계.json** | model | "reactance =~ aggravating + intrusion + opposite + resist" |
| **실행전_고정설계.json** | estimator | "WLSMV" |
| **실행전_고정설계.json** | parameterization | "theta" |
| **실행전_고정설계.json** | identification.ID.fac | "std.lv" |
| **실행전_고정설계.json** | identification.ID.cat | "Wu.Estabrook.2016" |
| **실행전_고정설계.json** | sequence | ["configural", "thresholds", "thresholds+loadings", "thresholds+loadings+intercepts"] |
| **실행전_고정설계.json** | configural_gate.converged | true |
| **실행전_고정설계.json** | configural_gate.post_check | true |
| **실행전_고정설계.json** | configural_gate.finite_SE | true |
| **실행전_고정설계.json** | configural_gate.min_cfi_robust_or_scaled | 0.95 |
| **실행전_고정설계.json** | configural_gate.max_rmsea_robust_or_scaled | 0.08 |
| **실행전_고정설계.json** | configural_gate.max_srmr | 0.08 |
| **실행전_고정설계.json** | subsequent_gate.scaled_difference_p_min | 0.01 |
| **실행전_고정설계.json** | subsequent_gate.max_cfi_decrease | 0.01 |
| **실행전_고정설계.json** | subsequent_gate.max_rmsea_increase | 0.015 |
| **실행전_고정설계.json** | subsequent_gate.max_srmr_increase_loadings | 0.03 |
| **실행전_고정설계.json** | subsequent_gate.max_srmr_increase_other | 0.01 |
| **실행전_고정설계.json** | gate_interpretation | "Conservative project decision rules, not universal cutoffs or proof of equivalence; report all indices and warnings.<br>Stop confirmatory sequence at first failure. No post-hoc residual covariances, dropped items, category merging, or partial invariance this round." |
| **실행전_고정설계.json** | balanced_sensitivity | "Fit same configural model to the frozen 283-per-country subset.<br>Continue equality tests only if full-sample chain and balanced configural gate both pass." |
| **실행전_고정설계.json** | limitations | ["country denotes self-reported survey location, not representative domestic market", "four items and small degrees of freedom limit fit-index stability", "randomized message conditions pooled for screening; country invariance here does not establish condition invariance", "test responses used for measurement diagnostics are no longer untouched for future model redesign", "no new participants or predictive ML fits"] |
| **실행전_고정설계.json** | sources | ["https://lavaan.ugent.be/tutorial/cat.html", "https://rdrr.io/cran/semTools/man/measEq.syntax.html", "https://doi.org/10.1007/s11336-016-9506-0"] |

</details>

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced

[Project](levels/level4.md) · [Previous: 13](round13.md#user-content-reading-level-4) · [Next: 15](round15.md#user-content-reading-level-4) · [Read this level in Korean](../../14%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-4)

| Aspect | This round |
| :--- | :--- |
| **Change** | This goes beyond round-13 alpha to structure.<br>Labels on 12 balanced residual rows were corrected without changing inputs, models or fit results. |
| **Evidence** | In the full sample, robust CFI was 0.984377456, robust RMSEA was 0.17120266, and SRMR was 0.01616477.<br>In the fixed balanced subset of 283 respondents per location, the corresponding values were 0.976488, 0.21245953, and 0.018989.<br>Robust RMSEA exceeded the prespecified limit of 0.08 in both samples, so neither met the study’s configural fit criteria. |
| **Failure / limit** | Both models converged, and testing stopped at the configural stage. The planned follow-up constraints for the ordinal model (equal response thresholds, factor loadings, and intercepts) were not tested. These results do not support direct comparisons of latent means or scale scores across locations and cannot establish differential item functioning (DIF) or translation errors. |

<div id="reading-level-5"></div>

## LEVEL 5 - Expert

[Project](levels/level5.md) · [Previous: 13](round13.md#user-content-reading-level-5) · [Next: 15](round15.md#user-content-reading-level-5) · [Read this level in Korean](../../14%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-5)

| Technical decision | Evidence / boundary |
| :--- | :--- |
| **Data unit** | A one-factor model uses four reactance items, reverse-scored as 8−response; full and balanced evaluation samples are checked separately. |
| **Exact settings** | 144 thresholds, 24 loadings and 36 residuals were compared.<br>The empirical cumulative-probability/probit threshold cross-check differs by at most about 4.83e−6, prompting its arithmetic tolerance change from 1e−7 to 1e−5. Same-engine direct-syntax refit differences are zero; fit criteria were unchanged. |
| **Inference** | Both models converged, and testing stopped at the configural stage. The planned follow-up constraints for the ordinal model (equal response thresholds, factor loadings, and intercepts) were not tested. These results do not support direct comparisons of latent means or scale scores across locations and cannot establish differential item functioning (DIF) or translation errors. |

### Original aggregate artifacts

| Artifact | Bytes | SHA-256 |
| :--- | ---: | :--- |
| **[실행전_고정설계.json](../../14차/실행전_고정설계.json)** | 2591 | `3fa4a835ac44797eacbdca97ed2bad404910786a8ba9bb5c505562287ce24495` |
| **[결과/balanced_configural_correlation_residuals.csv](../../14차/결과/balanced_configural_correlation_residuals.csv)** | 1622 | `a372cc1dd3a268620531b9bf49b6ebb3815009e87c05610b13943f3edb1e250c` |
| **[결과/balanced_configural_parameters.csv](../../14차/결과/balanced_configural_parameters.csv)** | 18456 | `41193f350c0b8bf266692df92cfbce44f410e8fd29effaf9ab03b7eb29d931fe` |
| **[결과/balanced_configural_summary.json](../../14차/결과/balanced_configural_summary.json)** | 1245 | `9751fa88c3071ca304bd432ab21ded1a95e04cee243ccae9fba7e3750ffe00ac` |
| **[결과/full_configural_correlation_residuals.csv](../../14차/결과/full_configural_correlation_residuals.csv)** | 1622 | `8305fd9df37157899f17909c633e2e8a9173c4d99933ca219f5a885c5c8d3e13` |
| **[결과/full_configural_parameters.csv](../../14차/결과/full_configural_parameters.csv)** | 18358 | `3029b86d3915cc81a055186996f3d79fe5bdca3e92906b9c267b779ef1c5e45d` |
| **[결과/full_configural_summary.json](../../14차/결과/full_configural_summary.json)** | 1222 | `f6064f0e49ccdcc68ef778b2f22d33a7d5a85eeb8e0c9f8b5f8e7bde9d6e9d11` |
| **[결과/R_별도구문_검증.json](../../14차/결과/R_별도구문_검증.json)** | 798 | `fc183896ef63efa65aba370dda00ed5a5cd54379cf8250fc4365334089579b00` |
| **[결과/범주빈도.json](../../14차/결과/범주빈도.json)** | 19256 | `2af215b9db183deaf602e79d09c8004d7ac0acd0e0ea7b718480f982b78af6fe` |
| **[결과/측정검증_결정.json](../../14차/결과/측정검증_결정.json)** | 2970 | `29430a315da12a63762bdca21bbd7a64e918038eb34e80e5cb0d27f14fd2bbdd` |

Aggregate files above are byte-identical to the selected local originals. Read full precision in the linked files; rounded explanatory numbers do not replace them.

Publication checks cover source equality, arithmetic and documentation, not a new scientific run.

<details>
<summary><strong>Complete fixed-design fields</strong></summary>

| File | Field | Exact value |
| :---: | :--- | :--- |
| **실행전_고정설계.json** | created_at | "2026-12-03T22:25:23.123357+09:00" |
| **실행전_고정설계.json** | round | 14 |
| **실행전_고정설계.json** | status | "fixed_before_first_CFA_fit_not_preregistered" |
| **실행전_고정설계.json** | previous_round_results_seen | true |
| **실행전_고정설계.json** | current_CFA_results_seen | false |
| **실행전_고정설계.json** | source_sha256 | "66f564b7867ae0ec081fabf290555a5b8b24c67c7857a257b5c2f57993b0550e" |
| **실행전_고정설계.json** | input_sha256 | "7b4146382d72d98014fe6ea55b0eff476c256ffd78dd42fd9a60600bd64121b3" |
| **실행전_고정설계.json** | n | 1789 |
| **실행전_고정설계.json** | country_n.KOR | 283 |
| **실행전_고정설계.json** | country_n.CHN | 460 |
| **실행전_고정설계.json** | country_n.JPN | 1046 |
| **실행전_고정설계.json** | balanced_country_n.KOR | 283 |
| **실행전_고정설계.json** | balanced_country_n.JPN | 283 |
| **실행전_고정설계.json** | balanced_country_n.CHN | 283 |
| **실행전_고정설계.json** | items_reversed_as_8_minus_raw | ["C3_defy_aggravating", "C3_defy_intrusion", "C3_defy_opposite", "C3_defy_resist"] |
| **실행전_고정설계.json** | model | "reactance =~ aggravating + intrusion + opposite + resist" |
| **실행전_고정설계.json** | estimator | "WLSMV" |
| **실행전_고정설계.json** | parameterization | "theta" |
| **실행전_고정설계.json** | identification.ID.fac | "std.lv" |
| **실행전_고정설계.json** | identification.ID.cat | "Wu.Estabrook.2016" |
| **실행전_고정설계.json** | sequence | ["configural", "thresholds", "thresholds+loadings", "thresholds+loadings+intercepts"] |
| **실행전_고정설계.json** | configural_gate.converged | true |
| **실행전_고정설계.json** | configural_gate.post_check | true |
| **실행전_고정설계.json** | configural_gate.finite_SE | true |
| **실행전_고정설계.json** | configural_gate.min_cfi_robust_or_scaled | 0.95 |
| **실행전_고정설계.json** | configural_gate.max_rmsea_robust_or_scaled | 0.08 |
| **실행전_고정설계.json** | configural_gate.max_srmr | 0.08 |
| **실행전_고정설계.json** | subsequent_gate.scaled_difference_p_min | 0.01 |
| **실행전_고정설계.json** | subsequent_gate.max_cfi_decrease | 0.01 |
| **실행전_고정설계.json** | subsequent_gate.max_rmsea_increase | 0.015 |
| **실행전_고정설계.json** | subsequent_gate.max_srmr_increase_loadings | 0.03 |
| **실행전_고정설계.json** | subsequent_gate.max_srmr_increase_other | 0.01 |
| **실행전_고정설계.json** | gate_interpretation | "Conservative project decision rules, not universal cutoffs or proof of equivalence; report all indices and warnings.<br>Stop confirmatory sequence at first failure. No post-hoc residual covariances, dropped items, category merging, or partial invariance this round." |
| **실행전_고정설계.json** | balanced_sensitivity | "Fit same configural model to the frozen 283-per-country subset.<br>Continue equality tests only if full-sample chain and balanced configural gate both pass." |
| **실행전_고정설계.json** | limitations | ["country denotes self-reported survey location, not representative domestic market", "four items and small degrees of freedom limit fit-index stability", "randomized message conditions pooled for screening; country invariance here does not establish condition invariance", "test responses used for measurement diagnostics are no longer untouched for future model redesign", "no new participants or predictive ML fits"] |
| **실행전_고정설계.json** | sources | ["https://lavaan.ugent.be/tutorial/cat.html", "https://rdrr.io/cran/semTools/man/measEq.syntax.html", "https://doi.org/10.1007/s11336-016-9506-0"] |

</details>
