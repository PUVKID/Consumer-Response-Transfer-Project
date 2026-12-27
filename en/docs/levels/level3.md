<!-- portfolio-doc-nav:start -->

[Project overview](../../README.md) · [한국어](../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&view=level&level=3)

**Reading levels** · [1 Beginner](level1.md) · [2 Explorer](level2.md) · **3 Practitioner** · [4 Advanced](level4.md) · [5 Expert](level5.md)

<!-- portfolio-doc-nav:end -->

# LEVEL 3 - Practitioner

[LEVEL 1](level1.md) · [LEVEL 2](level2.md) · [LEVEL 4](level4.md) · [LEVEL 5](level5.md)

[Project home](../../README.md) · [LEVEL 3 · English profile](https://github.com/PUVKID/PUVKID/blob/main/en/docs/levels/level3.md) · [Korean project home](../../../README.md)

[Unnumbered project overview](../../../docs/project-overview/README.md#user-content-reading-level-3)

## Locate and check an experimental record

1. Identify the round, dataset release, outcome and unit of observation.
2. Check the stated split and whether preprocessing was fitted on training data. Keep country codes or post-outcome fields separate where the protocol excludes them from predictors.
3. Compare saved aggregate metrics and uncertainty under the same denominator. An audit of saved outputs is separate from model refitting.
4. For the source audit, use the round 16 eligibility records and the round 17 exclusions and closeout. Source availability alone does not establish permission to collect or train.

When reading rounds 5 and 6 together, first distinguish the full source counts from the observations eligible for evaluation in round 5. Then check in round 6 that calibration and evaluation use disjoint samples. Rounds 16 and 17 document a separate source-eligibility review. Opening a candidate page does not establish training permission or show that a new model was fitted.

| Round | Same-level detail | Focus |
| ---: | :--- | :--- |
| **1** | [Purchase-intention prediction pilot](../round1.md#user-content-reading-level-3) | seed=20261203.<br>RF uses 200 trees, depth 4, minimum leaf size 15 and n_jobs=2. MLP uses (16,8), alpha=1, learning rate .01, at most 500 iterations and early stopping. |
| **2** | [Official Korea–China–Japan survey review](../round2.md#user-content-reading-level-3) | The valid selection-conclusion JSON is included.<br>The original 828-byte country-comparison JSON contains only NUL bytes and is excluded; no values are claimed to have been recovered. |
| **3** | [Brand and advertising data feasibility](../round3.md#user-content-reading-level-3) | Candidate-specific status is recorded in the official-metadata verification JSON.<br>HTTP 403 is not counted as successful acquisition. |
| **4** | [Purchase-intention permutation controls](../round4.md#user-content-reading-level-3) | With 19 permutations, the smallest exploratory rank-based tail probability is 1/20=.05. |
| **5** | [Cross-location climate-task prediction](../round5.md#user-content-reading-level-3) | Official full-source counts Korea 639, China 896, Japan 1,455 are distinguished from eligible evaluation counts Korea 582, China 820, Japan 1,328. |
| **6** | [Small-sample calibration and held-out evaluation](../round6.md#user-content-reading-level-3) | The calibration and evaluation sets are disjoint. We resampled each set separately by stratum, keeping the global models and split fixed, to estimate conditional intervals for the RMSE difference. |
| **7** | [Sharing-response release and denominator audit](../round7.md#user-content-reading-level-3) | Numeric verification code is included; only the embedded unpublished-manuscript generator block is removed from the public copy. |
| **8** | [Sharing prediction and conditional-use limits](../round8.md#user-content-reading-level-3) | conditional_stress deliberately applies user-conditional probabilities to everyone as a misuse check.<br>Its denominator and estimand differ from conditional_users. |
| **9** | [Advertising-response data suitability](../round9.md#user-content-reading-level-3) | Candidate suitability and reasons are preserved in the verification JSON. |
| **10** | [Published advertising gender-role aggregates](../round10.md#user-content-reading-level-3) | The same ads recur across indicators; 36 aggregate rows do not represent 36 independent advertisements. |
| **11** | [Reactance scale and response-unit audit](../round11.md#user-content-reading-level-3) | Arithmetic for reactance and forward/reverse-scored items was verified. |
| **12** | [Cross-location psychological-reactance prediction](../round12.md#user-content-reading-level-3) | The amended fixed design and actual input fields take precedence over the early design.<br>Condition-stratified difference intervals use saved predictions. |
| **13** | [Training-location exclusion sensitivity](../round13.md#user-content-reading-level-3) | Scale alpha K=.910/C=.917/J=.923 measures internal consistency, not measurement invariance. |
| **14** | [Ordinal configural measurement checks](../round14.md#user-content-reading-level-3) | 144 thresholds, 24 loadings and 36 residuals were compared.<br>The empirical cumulative-probability/probit threshold cross-check differs by at most about 4.83e−6, prompting its arithmetic tolerance change from 1e−7 to 1e−5. Same-engine direct-syntax refit differences are zero; fit criteria were unchanged. |
| **15** | [Incremental prediction in a separate framing study](../round15.md#user-content-reading-level-3) | Full-evaluation Brier scores (Mean / MLP base / MLP frame) are K .143152/.147063/.153113, C .127816/.133055/.133793 and J .109374/.120232/.118932.<br>Lower is better; both MLPs are worse than Mean in all three locations. |
| **16** | [Document-audit tooling](../round16.md#user-content-reading-level-3) | The tools compare normalized identifiers, source hashes and list counts. |
| **17** | [Closeout records](../round17.md#user-content-reading-level-3) | Find the research scope, exclusion decisions and structured closeout. |
