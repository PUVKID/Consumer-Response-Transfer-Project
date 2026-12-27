<!-- ky-reader:start -->
<p><a href="https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project"><img alt="PUVKID" src="https://raw.githubusercontent.com/PUVKID/PUVKID/main/assets/pages-style/v1/logo.svg" width="38" /></a></p>
<p><strong>Cross-Country Consumer Response</strong></p>
<p>Examine measurement assumptions and predictive transfer across countries.</p>
<p><a href="https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project">Open portfolio ↗</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&amp;view=rounds">Revisions</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&amp;view=docs">Documents</a> &nbsp;·&nbsp; <a href="../README.md">한국어</a> &nbsp;·&nbsp; <a href="README.md">English</a></p>
<p><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PUVKID/PUVKID/main/assets/pages-style/v1/Consumer-Response-Transfer-Project-dark.svg" /><img alt="Responses by country → Check measurement inputs → Baseline and transfer models → Evaluate across countries" src="https://raw.githubusercontent.com/PUVKID/PUVKID/main/assets/pages-style/v1/Consumer-Response-Transfer-Project-light.svg" width="540" /></picture></p>
<p>Responses by country → Check measurement inputs → Baseline and transfer models → Evaluate across countries</p>
<p><strong>Reading level</strong> &nbsp; <a href="docs/levels/level1.md">1 Beginner</a> &nbsp;·&nbsp; <a href="docs/levels/level2.md">2 Explorer</a> &nbsp;·&nbsp; <a href="docs/levels/level3.md">3 Practitioner</a> &nbsp;·&nbsp; <a href="docs/levels/level4.md">4 Advanced</a> &nbsp;·&nbsp; <a href="docs/levels/level5.md">5 Expert</a></p>
<!-- ky-reader:end -->

# Consumer Response Transfer Project

<!-- portfolio-doc-nav:start -->

[한국어](../README.md) · [English](README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&view=rounds)

**Reading levels** · [1 Beginner](docs/levels/level1.md) · [2 Explorer](docs/levels/level2.md) · [3 Practitioner](docs/levels/level3.md) · [4 Advanced](docs/levels/level4.md) · [5 Expert](docs/levels/level5.md)

<!-- portfolio-doc-nav:end -->

<div id="rounds1617--source-eligibility-and-research-closeout"></div>

## Rounds 16–17 · source eligibility and research closeout

| Revision | Files | Details | Comparison |
| :---: | :---: | :---: | :---: |
| **16** | [Source](../16차/) | [LEVEL 1–5](docs/round16.md) | [Compare (Korean)](../16차/docs/차수비교.md) |
| **17** | [Source](../17차/) | [LEVEL 1–5](docs/round17.md) | [Compare (Korean)](../17차/docs/차수비교.md) |

[한국어](../README.md)

Public response data are used to study cross-location prediction, calibration, sharing intentions and measurement limits. **Prediction gains and failed checks are reported together.**

| Reading level | Focus |
| :--- | :--- |
| **[LEVEL 1 - Beginner](docs/levels/level1.md)** | Purpose and outcomes |
| **[LEVEL 2 - Explorer](docs/levels/level2.md)** | Data and flow |
| **[LEVEL 3 - Practitioner](docs/levels/level3.md)** | Code and prerequisites |
| **[LEVEL 4 - Advanced](docs/levels/level4.md)** | Changes and failure boundaries |
| **[LEVEL 5 - Expert](docs/levels/level5.md)** | Exact evidence and inference limits |

| Round | Study | Recorded outcome |
| ---: | :--- | :--- |
| **1** | [**Purchase-intention prediction pilot**](docs/round1.md) | Mean, Ridge, Random Forest and MLP were compared with five-fold out-of-fold predictions: 60 fold fits plus 12 full-data fits, yielding 12 evaluation rows and 12 saved models. |
| **2** | [**Official Korea–China–Japan survey review**](docs/round2.md) | No new models were fitted. Report aggregates were distinguished from individual-level training data. |
| **3** | [**Brand and advertising data feasibility**](docs/round3.md) | No new models were fitted.<br>A candidate listing is not treated as successful acquisition of usable data. |
| **4** | [**Purchase-intention permutation controls**](docs/round4.md) | There are 57×4×5=1,140 fits, nine aggregate comparisons and 171 permutation RMSE differences. |
| **5** | [**Cross-location climate-task prediction**](docs/round5.md) | Four models—Mean, Ridge, Random Forest and MLP—were fitted, producing 24 full/balanced evaluation rows. |
| **6** | [**Small-sample calibration and held-out evaluation**](docs/round6.md) | We estimated one offset for each of 12 location–model pairs. Evaluating each pair before and after calibration gave 24 held-out result rows. We kept the global models and data split fixed and resampled the calibration and evaluation sets separately within each location and condition. A positive RMSE difference (before minus after calibration) indicates lower error after calibration. All 12 conditional 95% intervals included zero. |
| **7** | [**Sharing-response release and denominator audit**](docs/round7.md) | No new models were fitted.<br>User-only, known-response and all-response denominators are distinguished. |
| **8** | [**Sharing prediction and conditional-use limits**](docs/round8.md) | There are 16 fits, 120 evaluation rows and 48 difference intervals. |
| **9** | [**Advertising-response data suitability**](docs/round9.md) | No eligible three-location respondent dataset was obtained; no new models were fitted. |
| **10** | [**Published advertising gender-role aggregates**](docs/round10.md) | No models were fitted. Outputs are verified aggregates and arithmetic checks. |
| **11** | [**Reactance scale and response-unit audit**](docs/round11.md) | No new models were fitted.<br>Audit counts are distinguished from round-12 prediction-eligible counts Korea 283, China 460, Japan 1,046. |
| **12** | [**Cross-location psychological-reactance prediction**](docs/round12.md) | Four models—Mean, Ridge, Random Forest and MLP—were fitted, yielding 24 evaluation rows. |
| **13** | [**Training-location exclusion sensitivity**](docs/round13.md) | Four model fits, 24 evaluation rows and 24 previous-round deltas are recorded.<br>No new participants were recruited. |
| **14** | [**Ordinal configural measurement checks**](docs/round14.md) | In the full sample, robust CFI was 0.984377456, robust RMSEA was 0.17120266, and SRMR was 0.01616477.<br>In the fixed balanced subset of 283 respondents per location, the corresponding values were 0.976488, 0.21245953, and 0.018989.<br>Robust RMSEA exceeded the prespecified limit of 0.08 in both samples, so neither met the study’s configural fit criteria. |
| **15** | [**Incremental prediction in a separate framing study**](docs/round15.md) | Seven fits comprise one Mean model plus Logistic/RF/MLP with and without framing; 42 evaluation rows and 18 difference intervals.<br>Both MLPs ran 22 iterations. |

[Sources and attribution](docs/SOURCES.md) · [한국어 자료 출처](../docs/SOURCES.md) · [Reproduction contract](../docs/REPRODUCIBILITY.md) · [Complete changes](../docs/changes/consumer1-15-full.md)

**Manuscripts:** Round 17 assembled 15 drafts for faculty review. At closeout, the drafts were still being prepared for submission. The public materials exclude the unpublished drafts and PDFs. No participants were newly recruited for these secondary-data analyses.

[Revision index](../docs/REVISION_INDEX.md) · [English revision index](docs/REVISION_INDEX.md) · [Change summary](../docs/changes/consumer1-15.md)
