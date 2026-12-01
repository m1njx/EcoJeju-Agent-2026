# Python 의존성·wheel 정적 감사

RC5 ZIP의 requirements36줄과 기존 격리 venv의 METADATA/WHEEL/RECORD를 읽었다. 패키지를 새로 설치하거나 네이티브 모듈을 조사 목적으로 import하지 않았다. 기존 실행 검증은 별도로 수행했다. Windows 호환 일반 CPython3.14 x64가 검토 대상이며 cp314t/free-threaded를 혼용하지 않는다.

| 배포판 | pin | Requires-Python | 현재 native파일 수 | 관찰 |
|---|---|---|---:|---|
| altair | 6.0.0 | >=3.9 | 0 | 현재 설치본 pure wheel |
| attrs | 25.4.0 | >=3.9 | 0 | 현재 설치본 pure wheel |
| blinker | 1.9.0 | >=3.9 | 0 | 현재 설치본 pure wheel |
| cachetools | 6.2.6 | >=3.9 | 0 | 현재 설치본 pure wheel |
| certifi | 2026.1.4 | >=3.7 | 0 | 현재 설치본 pure wheel |
| charset-normalizer | 3.4.4 | >=3.7 | 2 | 네이티브 포함 |
| click | 8.1.8 | >=3.7 | 0 | 현재 설치본 pure wheel |
| gitdb | 4.0.12 | >=3.7 | 0 | 현재 설치본 pure wheel |
| gitpython | 3.1.46 | >=3.7 | 0 | 현재 설치본 pure wheel |
| idna | 3.11 | >=3.8 | 0 | 현재 설치본 pure wheel |
| jinja2 | 3.1.6 | >=3.7 | 0 | 현재 설치본 pure wheel |
| jsonschema | 4.26.0 | >=3.10 | 0 | 현재 설치본 pure wheel |
| jsonschema-specifications | 2025.9.1 | >=3.9 | 0 | 현재 설치본 pure wheel |
| markupsafe | 3.0.3 | >=3.9 | 1 | 네이티브 포함 |
| narwhals | 2.16.0 | >=3.9 | 0 | 현재 설치본 pure wheel |
| numpy | 2.4.2 | >=3.11 | 19 | 네이티브 포함 |
| packaging | 26.0 | >=3.8 | 0 | 현재 설치본 pure wheel |
| pandas | 2.3.3 | >=3.9 | 44 | 네이티브 포함 |
| pillow | 12.1.1 | >=3.10 | 26 | 네이티브 포함 |
| protobuf | 5.29.6 | >=3.8 | 1 | 네이티브 포함 |
| pyarrow | 23.0.0 | >=3.10 | 37 | 네이티브 포함 |
| pydeck | 0.9.1 | >=3.8 | 0 | 현재 설치본 pure wheel |
| python-dateutil | 2.9.0.post0 | !=3.0.*,!=3.1.*,!=3.2.*,>=2.7 | 0 | 현재 설치본 pure wheel |
| pytz | 2025.2 | 미명시 | 0 | 현재 설치본 pure wheel |
| referencing | 0.37.0 | >=3.10 | 0 | 현재 설치본 pure wheel |
| requests | 2.32.5 | >=3.9 | 0 | 현재 설치본 pure wheel |
| rpds-py | 0.30.0 | >=3.10 | 1 | 네이티브 포함 |
| six | 1.17.0 | >=2.7, !=3.0.*, !=3.1.*, !=3.2.* | 0 | 현재 설치본 pure wheel |
| smmap | 5.0.2 | >=3.7 | 0 | 현재 설치본 pure wheel |
| streamlit | 1.54.0 | >=3.10 | 0 | 현재 설치본 pure wheel |
| tenacity | 9.1.4 | >=3.10 | 0 | 현재 설치본 pure wheel |
| toml | 0.10.2 | >=2.6, !=3.0.*, !=3.1.*, !=3.2.* | 0 | 현재 설치본 pure wheel |
| tornado | 6.5.4 | >= 3.9 | 1 | 네이티브 포함 |
| typing-extensions | 4.15.0 | >=3.9 | 0 | 현재 설치본 pure wheel |
| tzdata | 2025.3 | >=2 | 0 | 현재 설치본 pure wheel |
| urllib3 | 2.6.3 | >=3.9 | 0 | 현재 설치본 pure wheel |

27종은 현재 pure wheel이고9종은 .so/.dylib를 합쳐132파일 포함한다. 이 수는 Windows DLL/PYD의 개수가 아니다. 기존 macOS 설치의 성공 및 requirements pin 일치는 VERIFIED다. Windows 설치 성공은 UNVERIFIED다.

## Windows Release files 공개 확인

아래9개는 실제 버전별 PyPI 페이지에서 게시를 확인했다. 게시 checksum은 `evidence/wheel_catalogue_evidence.json`에 있다. wheel 다운로드·코드 실행·바이너리 서명 검사는 하지 않았다. `abi3` wheel은 일반 CPython 하위 stable ABI를 사용하지만 RC5 전체 import 성공을 보증하지 않는다.

| 배포판 | Windows x64 wheel | 공식 버전 페이지 |
|---|---|---|
| numpy | `numpy-2.4.2-cp314-cp314-win_amd64.whl` | [PyPI](https://pypi.org/project/numpy/2.4.2/#files) |
| pandas | `pandas-2.3.3-cp314-cp314-win_amd64.whl` | [PyPI](https://pypi.org/project/pandas/2.3.3/#files) |
| pyarrow | `pyarrow-23.0.0-cp314-cp314-win_amd64.whl` | [PyPI](https://pypi.org/project/pyarrow/23.0.0/#files) |
| MarkupSafe | `markupsafe-3.0.3-cp314-cp314-win_amd64.whl` | [PyPI](https://pypi.org/project/MarkupSafe/3.0.3/#files) |
| charset-normalizer | `charset_normalizer-3.4.4-cp314-cp314-win_amd64.whl` | [PyPI](https://pypi.org/project/charset-normalizer/3.4.4/#files) |
| rpds-py | `rpds_py-0.30.0-cp314-cp314-win_amd64.whl` | [PyPI](https://pypi.org/project/rpds-py/0.30.0/#files) |
| pillow | `pillow-12.1.1-cp314-cp314-win_amd64.whl` | [PyPI](https://pypi.org/project/pillow/12.1.1/#files) |
| protobuf | `protobuf-5.29.6-cp310-abi3-win_amd64.whl` | [PyPI](https://pypi.org/project/protobuf/5.29.6/#files) |
| tornado | `tornado-6.5.4-cp39-abi3-win_amd64.whl` | [PyPI](https://pypi.org/project/tornado/6.5.4/#files) |

**Windows 해석에 추가될 의존성:** click8.1.8은 `colorama; platform_system == 'Windows'`, Streamlit1.54.0은 `watchdog<7,>=2.1.5; platform_system != 'Darwin'`를 요구한다. 현재36종 pin에는 이 둘이 없다. pip resolver가 설치할 수 있으나 그 버전·전체 Windows closure는 아직 고정/검증되지 않았다. 성능 extra를 선택하지 않았으므로 uvloop의 optional extra를 설치 요구로 오인하지 않는다.

따라서 'macOS36종 설치 성공'을 'Windows도 정확히 같은36종 완전 잠금/설치 PASS'로 바꾸면 안 된다. 센터 승인 후 Windows resolver 결과·pip check·실제 import/실행을 저장하고, 변화가 필요하면 별도 검증된 버전으로 관리해야 한다. 이번 RC5 requirements는 수정하지 않았다. PyPI 최초 설치와 설치 이후 오프라인 실행은 별개이며 wheelhouse는 없다.
