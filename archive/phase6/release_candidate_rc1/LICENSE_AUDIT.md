# 출처·라이선스

Playbook·외부 디자인 스킬/분석 라이브러리 원문을 동봉하지 않는다. 핵심프로젝트코드는 사용자 지시로 개발한 현재 코드의 복사본이다. 별도 검증 없는 MIT 등 오픈소스 라이선스를 프로젝트 전체에 임의 부여하지 않았다. 최종 제출자의 권리 진술은 제출 단계에서 확인해야 한다.

로컬 SUIT400/600·SUITE600은 SUNN,SIL OFL1.1. 원문 WOFF2와 copyright/라이선스 전문2개를 그대로 동봉한다. 폰트 단독 판매·이름 변형·기관후원 주장을 하지 않는다. 참고: https://github.com/sun-typeface/SUIT/blob/master/LICENSE , https://github.com/sun-typeface/SUITE/blob/main/LICENSE . 브랜드SVG4종은 프로젝트용 오리지널 도형이며 공식 기관 심벌이 아니다.

실행 라이브러리36종은 설치 requirement만 명시하고 코드·wheel·venv를ZIP에 넣지 않는다. 설치된 정확한 배포판 metadata의 SPDX/라이선스 classifier를 감사했고 아래와 같이 미확인항목은 없었다. Apache/BSD/MIT/MPL/PSF 등 라이선스 의무는 각각의 설치 배포판 전문을 따른다. vendor 재배포를 추가할 경우 transitive 바이너리 notices까지 다시 검사해야 한다.

|배포판|버전|확인된 라이선스 metadata|포함|
|---|---|---|---|
|altair|6.0.0|License :: OSI Approved :: BSD License|미동봉,설치의존성|
|attrs|25.4.0|MIT|미동봉,설치의존성|
|blinker|1.9.0|License :: OSI Approved :: MIT License|미동봉,설치의존성|
|cachetools|6.2.6|MIT|미동봉,설치의존성|
|certifi|2026.1.4|License :: OSI Approved :: Mozilla Public License 2.0 (MPL 2.0)|미동봉,설치의존성|
|charset-normalizer|3.4.4|MIT|미동봉,설치의존성|
|click|8.1.8|License :: OSI Approved :: BSD License|미동봉,설치의존성|
|gitdb|4.0.12|License :: OSI Approved :: BSD License|미동봉,설치의존성|
|gitpython|3.1.46|BSD-3-Clause|미동봉,설치의존성|
|idna|3.11|BSD-3-Clause|미동봉,설치의존성|
|jinja2|3.1.6|License :: OSI Approved :: BSD License|미동봉,설치의존성|
|jsonschema|4.26.0|MIT|미동봉,설치의존성|
|jsonschema-specifications|2025.9.1|MIT|미동봉,설치의존성|
|markupsafe|3.0.3|BSD-3-Clause|미동봉,설치의존성|
|narwhals|2.16.0|License :: OSI Approved :: MIT License|미동봉,설치의존성|
|numpy|2.4.2|BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0|미동봉,설치의존성|
|packaging|26.0|Apache-2.0 OR BSD-2-Clause|미동봉,설치의존성|
|pandas|2.3.3|License :: OSI Approved :: BSD License|미동봉,설치의존성|
|pillow|12.1.1|MIT-CMU|미동봉,설치의존성|
|protobuf|5.29.6|3-Clause BSD License|미동봉,설치의존성|
|pyarrow|23.0.0|Apache-2.0|미동봉,설치의존성|
|pydeck|0.9.1|Apache License 2.0|미동봉,설치의존성|
|python-dateutil|2.9.0.post0|License :: OSI Approved :: BSD License, License :: OSI Approved :: Apache Software License|미동봉,설치의존성|
|pytz|2025.2|License :: OSI Approved :: MIT License|미동봉,설치의존성|
|referencing|0.37.0|MIT|미동봉,설치의존성|
|requests|2.32.5|License :: OSI Approved :: Apache Software License|미동봉,설치의존성|
|rpds-py|0.30.0|MIT|미동봉,설치의존성|
|six|1.17.0|License :: OSI Approved :: MIT License|미동봉,설치의존성|
|smmap|5.0.2|License :: OSI Approved :: BSD License|미동봉,설치의존성|
|streamlit|1.54.0|Apache-2.0|미동봉,설치의존성|
|tenacity|9.1.4|License :: OSI Approved :: Apache Software License|미동봉,설치의존성|
|toml|0.10.2|License :: OSI Approved :: MIT License|미동봉,설치의존성|
|tornado|6.5.4|License :: OSI Approved :: Apache Software License|미동봉,설치의존성|
|typing-extensions|4.15.0|PSF-2.0|미동봉,설치의존성|
|tzdata|2025.3|Apache-2.0|미동봉,설치의존성|
|urllib3|2.6.3|MIT|미동봉,설치의존성|

원본 CSV는 이용허락범위 제한 없음 및 사용자 전달 Dacon 답변의 선택적 ZIP 동봉 허용을 근거로 포함한다. 근거URL·한계·활용은 DATA_PROVENANCE.md에 있다. 법률적 권리 보증이나 다른 데이터/Playbook의 승인으로 확대하지 않는다.

PDF 생성 도구 ReportLab(BSD)·fontTools(MIT)·Brotli(MIT)는 작업용이고 실행ZIP에 동봉하지 않았다. WOFF2 변환에 필요한Brotli를 scratch/pdf_support에만 설치했으며 전역 설치 변경은 없다. PDF에는 OFL 변환판 이름을 EcoJejuDocument로 바꾼 서체를 부분 포함했고 원본 WOFF2는 수정하지 않았다. 공동Playbook은 import/복사하지 않았고 과거PARTIAL·코드 동봉권리 미확정을 해소했다고 주장하지 않는다. SVG는 기존 디자인 전담의 프로젝트 전용 도형을 재사용했다.
