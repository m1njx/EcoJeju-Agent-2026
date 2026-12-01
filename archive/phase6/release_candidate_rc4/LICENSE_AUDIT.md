# 라이선스 및 재배포 범위

프로젝트 소스는 사용자 소유 프로젝트의 개발 결과를 제출 후보로 복사했다. 프로젝트 전체에 임의의 MIT 등 별도 오픈소스 라이선스를 부여하지 않았다. 공통 Playbook/외부 디자인 스킬의 원문·전체 코드는 동봉하지 않는다. 최소 DATA 검증 코드도 프로젝트 내부 작성 코드이며 실제 필요한 파일만 포함했다.

SUIT400/600과 SUITE600 WOFF2는 기존 로컬 원본과 SIL Open Font License1.1 전문2개를 그대로 동봉했다. 출처 https://github.com/sun-typeface/SUIT 및 https://github.com/sun-typeface/SUITE . 폰트 단독 판매·기관 후원 주장·Reserved Font Name의 변형판 사용을 하지 않는다. PDF 문서용 변환판은 기존 RC1에서 이름을 EcoJejuDocument로 변경한 서체를 읽기 전용 재사용·부분 포함한다. 원본 폰트는 수정하지 않았다.

Citrus SVG3종과 기존 브랜드 SVG는 프로젝트 전용 오리지널 도형이다. 기관 공식 심벌·실제 시설 지도라고 주장하지 않는다. 현재 앱 자산 파일은 원문과 바이트가 같다.

외부 배포판36개는 아래 설치 requirement와 라이선스 metadata를 확인했다. 코드/wheel/venv를 ZIP에 vendor하지 않는다. 각 설치 배포판의 원문 notices를 따른다. 향후 vendor/바이너리 재배포를 추가하면 별도 notices 검토가 필요하다.

| 배포판 | 버전 | 확인한 license metadata | ZIP |
| --- | --- | --- | --- |
| altair | 6.0.0 | License :: OSI Approved :: BSD License | 미동봉·설치 의존성 |
| attrs | 25.4.0 | MIT | 미동봉·설치 의존성 |
| blinker | 1.9.0 | License :: OSI Approved :: MIT License | 미동봉·설치 의존성 |
| cachetools | 6.2.6 | MIT | 미동봉·설치 의존성 |
| certifi | 2026.1.4 | License :: OSI Approved :: Mozilla Public License 2.0 (MPL 2.0) | 미동봉·설치 의존성 |
| charset-normalizer | 3.4.4 | MIT | 미동봉·설치 의존성 |
| click | 8.1.8 | License :: OSI Approved :: BSD License | 미동봉·설치 의존성 |
| gitdb | 4.0.12 | License :: OSI Approved :: BSD License | 미동봉·설치 의존성 |
| gitpython | 3.1.46 | BSD-3-Clause | 미동봉·설치 의존성 |
| idna | 3.11 | BSD-3-Clause | 미동봉·설치 의존성 |
| jinja2 | 3.1.6 | License :: OSI Approved :: BSD License | 미동봉·설치 의존성 |
| jsonschema | 4.26.0 | MIT | 미동봉·설치 의존성 |
| jsonschema-specifications | 2025.9.1 | MIT | 미동봉·설치 의존성 |
| markupsafe | 3.0.3 | BSD-3-Clause | 미동봉·설치 의존성 |
| narwhals | 2.16.0 | License :: OSI Approved :: MIT License | 미동봉·설치 의존성 |
| numpy | 2.4.2 | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 | 미동봉·설치 의존성 |
| packaging | 26.0 | Apache-2.0 OR BSD-2-Clause | 미동봉·설치 의존성 |
| pandas | 2.3.3 | License :: OSI Approved :: BSD License | 미동봉·설치 의존성 |
| pillow | 12.1.1 | MIT-CMU | 미동봉·설치 의존성 |
| protobuf | 5.29.6 | 3-Clause BSD License | 미동봉·설치 의존성 |
| pyarrow | 23.0.0 | Apache-2.0 | 미동봉·설치 의존성 |
| pydeck | 0.9.1 | Apache License 2.0 | 미동봉·설치 의존성 |
| python-dateutil | 2.9.0.post0 | License :: OSI Approved :: BSD License, License :: OSI Approved :: Apache Software License | 미동봉·설치 의존성 |
| pytz | 2025.2 | License :: OSI Approved :: MIT License | 미동봉·설치 의존성 |
| referencing | 0.37.0 | MIT | 미동봉·설치 의존성 |
| requests | 2.32.5 | License :: OSI Approved :: Apache Software License | 미동봉·설치 의존성 |
| rpds-py | 0.30.0 | MIT | 미동봉·설치 의존성 |
| six | 1.17.0 | License :: OSI Approved :: MIT License | 미동봉·설치 의존성 |
| smmap | 5.0.2 | License :: OSI Approved :: BSD License | 미동봉·설치 의존성 |
| streamlit | 1.54.0 | Apache-2.0 | 미동봉·설치 의존성 |
| tenacity | 9.1.4 | License :: OSI Approved :: Apache Software License | 미동봉·설치 의존성 |
| toml | 0.10.2 | License :: OSI Approved :: MIT License | 미동봉·설치 의존성 |
| tornado | 6.5.4 | License :: OSI Approved :: Apache Software License | 미동봉·설치 의존성 |
| typing-extensions | 4.15.0 | PSF-2.0 | 미동봉·설치 의존성 |
| tzdata | 2025.3 | Apache-2.0 | 미동봉·설치 의존성 |
| urllib3 | 2.6.3 | MIT | 미동봉·설치 의존성 |

각 데이터는 DATA_PROVENANCE의 공식 license snapshot/출처/활용/재배포 범위를 따른다. 포털 ‘이용허락범위 제한 없음’을 넘어 모든 지적재산·법률적 권리를 보증하지 않는다. 원시 민감 API 응답이나 인증키를 포함하지 않는다. PDF 저작 도구 ReportLab(BSD)·원문 폰트 변환 도구 fontTools(MIT)는 작업용이며 실행 ZIP에 동봉하지 않았다.


## RC4 회화 자산

hero_reference_inspired.png와 sidebar_reference_inspired.png는 프로젝트 visual_reference_review 후보에서 기존에 생성한 오리지널 회화 자산을 원본 그대로 복사했다. 기존 PROGRESS_REPORT의 생성 설명과 실제 PNG를 확인했다. 이번 작업은 새 이미지 API를 사용하지 않았다. 원본 승인 JPEG 전체를 UI로 대체하거나 재배포하지 않는다. 세부 생성 프롬프트·모델·외부 권리 증빙은 제공되지 않아 독립 QA가 출처·권리를 재확인해야 한다. 지리적 정확성을 보장하는 지도나 공식 심벌이 아니다.
