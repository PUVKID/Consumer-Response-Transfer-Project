# Environment and input contract / 환경·입력 계약

<img src="../assets/ky/section.svg" width="46" height="5" alt=""/>


| Item | Included / observed | Required separately |
| :--- | :--- | :--- |
| **Python** | 27 source files; requirements.txt records versions observed in the original source environments | A compatible Python installation; no clean installation was performed during publication review |
| **R** | Two owned measurement scripts; original environment reports R 4.6.2, lavaan 0.7.3 and semTools 0.5.10 and jsonlite 2.0.0 | Install compatible R/packages. Third-party R helper implementations are not redistributed |
| **Public numeric evidence** | 76 JSON and five aggregate CSV files, byte-identical to selected originals | Full-precision values are in linked per-round artifacts |
| **Respondent-level inputs** | Not included | Obtain the correct official release under its license; match this round’s expected filenames, fields and location exclusions |
| **Saved models and predictions** | Not included | Some original verification programs expect these and run metadata from a full original execution |

**Installing requirements is not a complete reproduction.** Start by reading the selected round’s source and fixed configuration. Check its input filenames and schema before executing it. Several source programs write result files beside the script; use a separate working copy. The round-1 downloader performs network/file work at top level and should not be imported as a diagnostic.

| Publication check | Actual scope | What it does not establish |
| :--- | :--- | :--- |
| **Source comparison** | All 27 Python ASTs agree after declared portability/manuscript-generator removals; two R files differ only in dependency paths | No new scientific model fits |
| **R parse** | Byte-identical temporary ASCII-path copies parsed with process-only JIT disabled and default packages disabled | No evaluation, dependency loading or measurement-model refit |
| **Aggregate integrity** | All 81 selected aggregate files match original bytes; 20 independent aggregate arithmetic checks | No clean-room refit or new-participant replication |
| **Original migration checks** | Original environment model reloads were checked separately by the research producer | A new public checkout without private inputs is not claimed to run end-to-end |

**공개 복사본의 변경:** 로컬 의존성 검색 경로를 제거하고, 1차 다운로드 위치를 스크립트 옆으로 바꿨습니다. 7차 검증 프로그램에서는 게재 전 원고 생성 블록만 제거했으며 수치 검증은 유지했습니다. 원 연구 파일은 수정하지 않았습니다. 원고 본문과 개인 로컬 경로가 들어간 원본 대비 비공개 변환 diff는 게시하지 않습니다. 공개 Git 기준 커밋에서의 전체 추가·수정 diff는 별도로 제공합니다.

2차의 828바이트 NUL 파일은 손상된 원본으로 보존하고 공개 대상에서 제외했습니다. 원 값을 복구하거나 임의 계산한 것으로 안내하지 않습니다. 16차는 진행 중이며 이 1~15차 묶음에 포함하지 않습니다.
