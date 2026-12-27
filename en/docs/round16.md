# Round 16 · Official-source access and training eligibility

<!-- portfolio-doc-nav:start -->

[Project overview](../README.md) · [View portfolio ↗](https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&view=doc&file=en%2Fdocs%2Fround16.md)

**Reading levels** · [1 Beginner](#user-content-reading-level-1) · [2 Explorer](#user-content-reading-level-2) · [3 Practitioner](#user-content-reading-level-3) · [4 Advanced](#user-content-reading-level-4) · [5 Expert](#user-content-reading-level-5)

[한국어](../../16%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md)

<!-- portfolio-doc-nav:end -->

<div id="reading-level-1"></div>

## LEVEL 1 - Beginner

[Previous: 15](round15.md#user-content-reading-level-1) · [Next: 17](round17.md#user-content-reading-level-1) · [Read this level in Korean](../../16%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-1)

| Work | Observed result | Meaning |
| :--- | :--- | :--- |
| **Reference material** | One PDF each from Korea, China and Japan | Three references are not a balanced training corpus |
| **Japanese list** | 50 official notice URLs: 26 orders, 14 surcharge orders, 8 commitment plans, 2 other | URLs are not cases, ads or people |
| **Training** | 0 eligible common examples; 0 new fits | No new predictive performance |

This revision records source feasibility and research scope, not a new predictive result.

<div id="reading-level-2"></div>

## LEVEL 2 - Explorer

[Previous: 15](round15.md#user-content-reading-level-2) · [Next: 17](round17.md#user-content-reading-level-2) · [Read this level in Korean](../../16%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-2)

| Stage | Decision |
| ---: | :--- |
| 1 | Separate publishers, document types and units of observation |
| 2 | Check access conditions and immutable source fingerprints |
| 3 | Require target-market evidence, common labels and duplicate control |
| 4 | Hold training when eligibility remains unconfirmed |

Round 16 reference PDFs and Japanese URLs use different denominators. Historical access observations do not establish a new permission to collect or train today.

<div id="reading-level-3"></div>

## LEVEL 3 - Practitioner

[Previous: 15](round15.md#user-content-reading-level-3) · [Next: 17](round17.md#user-content-reading-level-3) · [Read this level in Korean](../../16%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-3)

| Source | Responsibility |
| :--- | :--- |
| **Round 16 verify_sources.py** | NFKC/whitespace normalization and official identifier/date checks |
| **Round 16 audit_expansion.py** | Source hashes, 50 notice URLs, type counts and conservative eligibility gate |
| **Round 17 notes/results** | Scope, excluded candidates and closed research status; no training implementation |

The two Python scripts require separately authorized local source inputs and installed lxml/PyMuPDF.

Official HTML/PDF snapshots are intentionally outside this source-only publication.

<div id="reading-level-4"></div>

## LEVEL 4 - Advanced

[Previous: 15](round15.md#user-content-reading-level-4) · [Next: 17](round17.md#user-content-reading-level-4) · [Read this level in Korean](../../16%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-4)

| Boundary | Interpretation |
| :--- | :--- |
| **Korea** | Stop additional automatic collection on the restricted decision site; review alternative publishers separately |
| **China** | 403 is unconfirmed access; 404 does not grant rights or imply all Chinese data are unavailable |
| **Japan** | Separate public notice metadata from document-specific and third-party rights |
| **Market identity** | Publisher country, language or currency alone does not establish the advertised target market |

External peer or legal review has not been completed. Existing access checks are not evidence of general legal clearance.

<div id="reading-level-5"></div>

## LEVEL 5 - Expert

[Previous: 15](round15.md#user-content-reading-level-5) · [Next: 17](round17.md#user-content-reading-level-5) · [Read this level in Korean](../../16%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md#user-content-reading-level-5)

| Reproduction | Limit |
| :--- | :--- |
| **Saved outputs** | Reuse the original producer reports; no new scraping or model fit is performed here |
| **Manuscripts** | According to the round 17 closeout, 15 drafts were assembled for faculty review. Preparation for submission was incomplete. The unpublished drafts and PDFs remain private. |
| **Earlier studies** | Preserve rounds 1–15 rather than recounting them as new results |
| **Stop condition** | Round 17 is closed; do not start round 18, additional fits or automatic research |
