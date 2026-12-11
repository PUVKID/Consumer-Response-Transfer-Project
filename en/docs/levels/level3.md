<!-- ky-reader:start -->
<p align="center"><a href="../../README.md"><img src="../../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../../docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md">한국어</a> &nbsp; · &nbsp; <a href="level3.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&amp;view=doc&amp;file=en%2Fdocs%2Flevels%2Flevel3.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="level1.md"><img src="../../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="level2.md"><img src="../../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="level3.md"><img src="../../../assets/ky/l3-on.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="level4.md"><img src="../../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="level5.md"><img src="../../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# LEVEL 3 - Practitioner

<img src="../../../assets/ky/section.svg" width="46" height="5" alt=""/>


| Revision | Same-level details |
| :---: | :---: |
| **16차** | [LEVEL 3](../round16.md#reading-level-3) |
| **17차** | [LEVEL 3](../round17.md#reading-level-3) |


[LEVEL 1](level1.md) · [LEVEL 2](level2.md) · [LEVEL 4](level4.md) · [LEVEL 5](level5.md)

[Project home](../../README.md) · [Profile LEVEL 3](https://github.com/PUVKID/PUVKID/blob/main/docs/읽기안내/레벨3.md) · [Korean project home](../../../README.md)

[Unnumbered project overview](../../../docs/project-overview/README.md#reading-level-3)

**Match actual code and required inputs before execution.**

| Round | Same-level detail | Focus |
| :---: | :--- | :--- |
| **1** | [Purchase-intention prediction pilot](../round1.md#reading-level-3) | seed=20261203.<br>RF uses 200 trees, depth 4, minimum leaf size 15 and n_jobs=2. MLP uses (16,8), alpha=1, learning rate .01, at most 500 iterations and early stopping. |
| **2** | [Official Korea–China–Japan survey review](../round2.md#reading-level-3) | The valid selection-conclusion JSON is included.<br>The original 828-byte country-comparison JSON contains only NUL bytes and is excluded; no values are claimed to have been recovered. |
| **3** | [Brand and advertising data feasibility](../round3.md#reading-level-3) | Candidate-specific status is recorded in the official-metadata verification JSON.<br>HTTP 403 is not counted as successful acquisition. |
| **4** | [Purchase-intention permutation controls](../round4.md#reading-level-3) | With 19 permutations, the smallest exploratory rank-based tail probability is 1/20=.05. |
| **5** | [Cross-location climate-task prediction](../round5.md#reading-level-3) | Official full-source counts K639/C896/J1455 are distinguished from eligible evaluation counts K582/C820/J1328. |
| **6** | [Small-sample calibration and held-out evaluation](../round6.md#reading-level-3) | Calibration and evaluation rows are disjoint. Intervals are conditional on saved predictions. |
| **7** | [Sharing-response release and denominator audit](../round7.md#reading-level-3) | Numeric verification code is included; only the embedded unpublished-manuscript generator block is removed from the public copy. |
| **8** | [Sharing prediction and conditional-use limits](../round8.md#reading-level-3) | conditional_stress deliberately applies user-conditional probabilities to everyone as a misuse check.<br>Its denominator and estimand differ from conditional_users. |
| **9** | [Advertising-response data suitability](../round9.md#reading-level-3) | Candidate suitability and reasons are preserved in the verification JSON. |
| **10** | [Published advertising gender-role aggregates](../round10.md#reading-level-3) | The same ads recur across indicators; 36 aggregate rows do not represent 36 independent advertisements. |
| **11** | [Reactance scale and response-unit audit](../round11.md#reading-level-3) | Arithmetic for reactance and forward/reverse-scored items was verified. |
| **12** | [Cross-location psychological-reactance prediction](../round12.md#reading-level-3) | The amended fixed design and actual input fields take precedence over the early design.<br>Condition-stratified difference intervals use saved predictions. |
| **13** | [Training-location exclusion sensitivity](../round13.md#reading-level-3) | Scale alpha K=.910/C=.917/J=.923 measures internal consistency, not measurement invariance. |
| **14** | [Ordinal configural measurement checks](../round14.md#reading-level-3) | 144 thresholds, 24 loadings and 36 residuals were compared.<br>The empirical cumulative-probability/probit threshold cross-check differs by at most about 4.83e−6, prompting its arithmetic tolerance change from 1e−7 to 1e−5. Same-engine direct-syntax refit differences are zero; fit criteria were unchanged. |
| **15** | [Incremental prediction in a separate framing study](../round15.md#reading-level-3) | Full-evaluation Brier scores (Mean / MLP base / MLP frame) are K .143152/.147063/.153113, C .127816/.133055/.133793 and J .109374/.120232/.118932.<br>Lower is better; both MLPs are worse than Mean in all three locations. |
