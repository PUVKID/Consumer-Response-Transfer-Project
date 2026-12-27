<!-- ky-reader:start -->
<p><a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Consumer-Response-Transfer-Project"><img alt="PUVKID" src="https://raw.githubusercontent.com/PUVKID/PUVKID/main/assets/pages-style/v1/logo.svg" width="38" /></a></p>
<p><strong>국가 간 소비자 반응 예측</strong></p>
<p>국가별 반응 데이터의 측정 조건과 전이 예측을 검토합니다.</p>
<p><a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Consumer-Response-Transfer-Project">포트폴리오에서 보기 ↗</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Consumer-Response-Transfer-Project&amp;view=rounds">전체 차수</a> &nbsp;·&nbsp; <a href="https://puvkid.github.io/PUVKID/?lang=ko#project=Consumer-Response-Transfer-Project&amp;view=docs">문서</a> &nbsp;·&nbsp; <a href="README.md">한국어</a> &nbsp;·&nbsp; <a href="en/README.md">English</a></p>
<p><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/PUVKID/PUVKID/main/assets/pages-style/v1/Consumer-Response-Transfer-Project-dark.svg" /><img alt="국가별 응답 자료 → 측정·입력 조건 확인 → 기준 모델과 전이 모델 → 타국 응답 예측 비교" src="https://raw.githubusercontent.com/PUVKID/PUVKID/main/assets/pages-style/v1/Consumer-Response-Transfer-Project-light.svg" width="540" /></picture></p>
<p>국가별 응답 자료 → 측정·입력 조건 확인 → 기준 모델과 전이 모델 → 타국 응답 예측 비교</p>
<p><strong>읽기 수준</strong> &nbsp; <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md">1 입문</a> &nbsp;·&nbsp; <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md">2 초급</a> &nbsp;·&nbsp; <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md">3 중급</a> &nbsp;·&nbsp; <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md">4 고급</a> &nbsp;·&nbsp; <a href="docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md">5 전문가</a></p>
<!-- ky-reader:end -->

# Consumer Response Transfer Project

<!-- portfolio-doc-nav:start -->

[한국어](README.md) · [English](en/README.md) · [포트폴리오에서 보기 ↗](https://puvkid.github.io/PUVKID/?lang=ko#project=Consumer-Response-Transfer-Project&view=rounds)

**읽기 수준** · [1 입문](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A81.md) · [2 초급](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A82.md) · [3 중급](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A83.md) · [4 고급](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A84.md) · [5 전문가](docs/%EC%9D%BD%EA%B8%B0%EC%95%88%EB%82%B4/%EB%A0%88%EB%B2%A85.md)

<!-- portfolio-doc-nav:end -->

## 16·17차 · 자료 적격성 검토와 연구 마감

| 차수 | 자료 | 설명 | 직전 비교 |
| :---: | :---: | :---: | :---: |
| **16차** | [자료](16차/) | [레벨 1~5](16차/docs/차수설명.md) | [직전 비교](16차/docs/차수비교.md) |
| **17차** | [자료](17차/) | [레벨 1~5](17차/docs/차수설명.md) | [직전 비교](17차/docs/차수비교.md) |

[English](en/README.md)

공개 응답 자료로 **지역 간 예측·보정·공유 의향·측정 한계**를 연구합니다. 예측이 나아진 경우와 기준을 통과하지 못한 결과를 함께 기록합니다.

| 읽기 수준 | 초점 |
| :--- | :--- |
| **[레벨 1 · 입문](docs/읽기안내/레벨1.md)** | 질문과 결과 |
| **[레벨 2 · 초급](docs/읽기안내/레벨2.md)** | 자료와 처리 순서 |
| **[레벨 3 · 중급](docs/읽기안내/레벨3.md)** | 코드와 실행 전제 |
| **[레벨 4 · 고급](docs/읽기안내/레벨4.md)** | 변경과 실패 해석 |
| **[레벨 5 · 전문가](docs/읽기안내/레벨5.md)** | 정밀 근거와 추론 한계 |

| 차수 | 연구 | 확인한 결과 |
| ---: | :--- | :--- |
| **1** | [**구매의향 예측 파일럿**](1차/README.md) | 평균·Ridge·Random Forest·MLP를 5-fold OOF로 비교했습니다.<br>OOF 60회와 전체 자료 적합 12회를 합해 72회 적합했고, 평가표 12행과 모델 12개를 만들었습니다. |
| **2** | [**한중일 공식 조사자료 검토**](2차/README.md) | 새 모델 적합은 0회입니다. 보고서의 집계와 개인 단위 학습 자료의 차이를 구분했습니다. |
| **3** | [**브랜드·광고 자료 후보 검토**](3차/README.md) | 새 모델 적합은 0회입니다. 후보의 존재와 실제 사용 가능한 자료의 확보를 구분했습니다. |
| **4** | [**구매의향 순열 대조**](4차/README.md) | 57×4×5=1,140회 적합입니다. 집계 비교 9개와 순열 RMSE 차이 171개를 확인했습니다. |
| **5** | [**기후 행동의 지역 간 전이**](5차/README.md) | 평균·Ridge·Random Forest·MLP 네 모델을 적합하고 전체·균형 평가표 24행을 생성했습니다. |
| **6** | [**소량 보정과 별도 평가**](6차/README.md) | 조사 지역과 모델 조합마다 보정값을 하나씩 구했습니다. 12개 조합을 보정 전후로 비교해 별도 평가 결과 24행을 얻었습니다. 전역 모델과 데이터 분할을 고정하고 보정 표본과 평가 표본을 각각 조사 지역과 실험 조건으로 층화해 재추출했습니다. 보정 전 RMSE에서 보정 후 RMSE를 뺀 값이 양수면 오차가 줄었다는 뜻입니다. 이 차이의 조건부 95% 구간 12개가 모두 0을 포함했습니다. |
| **7** | [**공유 응답의 판본·분모 점검**](7차/README.md) | 새 모델 적합은 0회입니다. 이용자·알려진 응답·전체 응답의 세 분모를 구분했습니다. |
| **8** | [**공유 예측과 조건부 적용 한계**](8차/README.md) | 16회 적합, 평가표120행, 차이 구간48개입니다. |
| **9** | [**광고 반응 자료의 적합성 검토**](9차/README.md) | 사용 가능한 세 지역 개인 자료를 확보하지 못했고 새 모델 적합은 0회입니다. |
| **10** | [**광고 성역할 공개 집계 검증**](10차/README.md) | 모델 적합은 0회입니다. 이 단계의 산출물은 검증된 집계와 산술 점검입니다. |
| **11** | [**반발 척도와 응답 단위 점검**](11차/README.md) | 새 모델 적합은 0회입니다. 12차의 최종 예측 가능 표본 한국 283, 중국 460, 일본 1,046과 분모를 구분합니다. |
| **12** | [**심리적 반발의 지역 간 예측**](12차/README.md) | 평균·Ridge·Random Forest·MLP 네 모델을 적합하고 평가표24행을 확인했습니다. |
| **13** | [**학습 위치 제외 범위 민감도**](13차/README.md) | 네 모델 적합·평가표24행·직전 차이24개입니다. 새 참여자는 0명입니다. |
| **14** | [**순서형 척도의 형태동일성 검증**](14차/README.md) | 전체 표본은 강건 CFI 0.984377456, 강건 RMSEA 0.17120266, SRMR 0.01616477이었습니다.<br>같은 자료에서 조사 지역별 283명을 골라 구성한 고정 균형 표본에서는 각각 0.976488, 0.21245953, 0.018989였습니다.<br>두 표본 모두 강건 RMSEA가 사전 기준인 0.08을 초과해 이번 연구의 형태 동일성 판정 기준을 충족하지 못했습니다. |
| **15** | [**별도 프레이밍 연구의 추가 예측가치**](15차/README.md) | 평균1개와 Logistic/RF/MLP 각각 프레이밍 유무2개로7회 적합, 평가42행, 차이 구간18개입니다. 두 MLP는22회 반복했습니다. |

[자료 출처](docs/SOURCES.md) · [재현 조건](docs/REPRODUCIBILITY.md) · [전체 변경](docs/changes/consumer1-15-full.md)

**원고:** 17차에서 교수 검토용 원고 15편을 정리했습니다. 17차 마감 기록상 투고 준비는 완료되지 않았으며, 미게재 원고와 PDF는 공개 자료에 포함하지 않았습니다. 이차자료 분석을 위해 새 참여자를 모집하지 않았습니다.

[전체 차수 목차](docs/REVISION_INDEX.md) · [English revision index](en/docs/REVISION_INDEX.md) · [변경 요약](docs/changes/consumer1-15.md)

## 전체 차수 연결

| 자료 | 차수 | 상세 설명 | 직전 비교 |
| :---: | :---: | :---: | :---: |
| **[안내 폴더](docs/project-overview/)** | 프로젝트 안내 | [설명](docs/project-overview/README.md) | [최초 구성](docs/project-overview/initial.md) |
| **[1차 폴더](1차/)** | 1차 | [KO](1차/docs/차수설명.md) · [EN](en/docs/round1.md) | [비교](1차/docs/차수비교.md) |
| **[2차 폴더](2차/)** | 2차 | [KO](2차/docs/차수설명.md) · [EN](en/docs/round2.md) | [비교](2차/docs/차수비교.md) |
| **[3차 폴더](3차/)** | 3차 | [KO](3차/docs/차수설명.md) · [EN](en/docs/round3.md) | [비교](3차/docs/차수비교.md) |
| **[4차 폴더](4차/)** | 4차 | [KO](4차/docs/차수설명.md) · [EN](en/docs/round4.md) | [비교](4차/docs/차수비교.md) |
| **[5차 폴더](5차/)** | 5차 | [KO](5차/docs/차수설명.md) · [EN](en/docs/round5.md) | [비교](5차/docs/차수비교.md) |
| **[6차 폴더](6차/)** | 6차 | [KO](6차/docs/차수설명.md) · [EN](en/docs/round6.md) | [비교](6차/docs/차수비교.md) |
| **[7차 폴더](7차/)** | 7차 | [KO](7차/docs/차수설명.md) · [EN](en/docs/round7.md) | [비교](7차/docs/차수비교.md) |
| **[8차 폴더](8차/)** | 8차 | [KO](8차/docs/차수설명.md) · [EN](en/docs/round8.md) | [비교](8차/docs/차수비교.md) |
| **[9차 폴더](9차/)** | 9차 | [KO](9차/docs/차수설명.md) · [EN](en/docs/round9.md) | [비교](9차/docs/차수비교.md) |
| **[10차 폴더](10차/)** | 10차 | [KO](10차/docs/차수설명.md) · [EN](en/docs/round10.md) | [비교](10차/docs/차수비교.md) |
| **[11차 폴더](11차/)** | 11차 | [KO](11차/docs/차수설명.md) · [EN](en/docs/round11.md) | [비교](11차/docs/차수비교.md) |
| **[12차 폴더](12차/)** | 12차 | [KO](12차/docs/차수설명.md) · [EN](en/docs/round12.md) | [비교](12차/docs/차수비교.md) |
| **[13차 폴더](13차/)** | 13차 | [KO](13차/docs/차수설명.md) · [EN](en/docs/round13.md) | [비교](13차/docs/차수비교.md) |
| **[14차 폴더](14차/)** | 14차 | [KO](14차/docs/차수설명.md) · [EN](en/docs/round14.md) | [비교](14차/docs/차수비교.md) |
| **[15차 폴더](15차/)** | 15차 | [KO](15차/docs/차수설명.md) · [EN](en/docs/round15.md) | [비교](15차/docs/차수비교.md) |
