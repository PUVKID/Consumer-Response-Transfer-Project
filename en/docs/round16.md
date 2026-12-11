<!-- ky-reader:start -->
<p align="center"><a href="../README.md"><img src="../../assets/ky/mark.svg" alt="Home" width="24"/></a> &nbsp; <a href="../../16%EC%B0%A8/docs/%EC%B0%A8%EC%88%98%EC%84%A4%EB%AA%85.md">한국어</a> &nbsp; · &nbsp; <a href="round16.md">English</a> &nbsp; · &nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=en#project=Consumer-Response-Transfer-Project&amp;view=doc&amp;file=en%2Fdocs%2Fround16.md"><strong>Open explorer ↗</strong></a></p>
<p align="center"><a href="#reading-level-1"><img src="../../assets/ky/l1.svg" alt="Level 1 · Beginner" width="16%"/></a> <a href="#reading-level-2"><img src="../../assets/ky/l2.svg" alt="Level 2 · Explorer" width="16%"/></a> <a href="#reading-level-3"><img src="../../assets/ky/l3.svg" alt="Level 3 · Practitioner" width="16%"/></a> <a href="#reading-level-4"><img src="../../assets/ky/l4.svg" alt="Level 4 · Advanced" width="16%"/></a> <a href="#reading-level-5"><img src="../../assets/ky/l5.svg" alt="Level 5 · Expert" width="16%"/></a></p>
<p align="center"><img src="../../assets/ky/rule.svg" alt="" width="560"/></p>
<!-- ky-reader:end -->

# Round 16 · Official-source access and training eligibility

[한국어](../../16차/docs/차수설명.md)

<a id="reading-level-1"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 1 - Beginner

| Work | Observed result | Meaning |
| :--- | :--- | :--- |
| **Reference material** | One PDF each from Korea,China and Japan | Three references are not a balanced training corpus |
| **Japanese list** | 50 official notice URLs:26 orders,14 surcharge orders,8 commitment plans,2 other | URLs are not cases,ads or people |
| **Training** | 0 eligible common examples;0 new fits | No new predictive performance |

This revision records source feasibility and research scope,not a new predictive result.

<a id="reading-level-2"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 2 - Explorer

| Stage | Decision |
| ---: | :--- |
| 1 | Separate publishers,document types and units of observation |
| 2 | Check access conditions and immutable source fingerprints |
| 3 | Require target-market evidence,common labels and duplicate control |
| 4 | Hold training when eligibility remains unconfirmed |

Round16 reference PDFs and Japanese URLs use different denominators. Historical access observations do not establish a new permission to collect or train today.

<a id="reading-level-3"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 3 - Practitioner

| Source | Responsibility |
| :--- | :--- |
| **Round16 verify_sources.py** | NFKC/whitespace normalization and official identifier/date checks |
| **Round16 audit_expansion.py** | Source hashes,50 notice URLs,type counts and conservative eligibility gate |
| **Round17 notes/results** | Scope,excluded candidates and closed research status;no training implementation |

The two Python scripts require separately authorized local source inputs and installed lxml/PyMuPDF.

Official HTML/PDF snapshots are intentionally outside this source-only publication.

<a id="reading-level-4"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 4 - Advanced

| Boundary | Interpretation |
| :--- | :--- |
| **Korea** | Stop additional automatic collection on the restricted decision site;review alternative publishers separately |
| **China** | 403 is unconfirmed access;404 does not grant rights or imply all Chinese data are unavailable |
| **Japan** | Separate public notice metadata from document-specific and third-party rights |
| **Market identity** | Publisher country,language or currency alone does not establish the advertised target market |

External peer or legal review has not been completed. Existing access checks are not evidence of general legal clearance.

<a id="reading-level-5"></a>

<img src="../../assets/ky/section.svg" width="46" height="5" alt=""/>

## LEVEL 5 - Expert

| Reproduction | Limit |
| :--- | :--- |
| **Saved outputs** | Reuse the original producer reports;no new scraping or model fit is performed here |
| **Manuscripts** | Writing is complete,but publication is pending;unpublished manuscripts and PDFs remain private |
| **Earlier studies** | Preserve rounds1–15 rather than recounting them as new results |
| **Stop condition** | Round17 is closed;do not start round18,additional fits or automatic research |
