# Baseline A 청정 설치·실행 검증

판정 **PASS_MAC_WITH_LIMITATIONS**. Mac의 실제 새 임시 HOME과 `venv_rc6_1`에서 원본 ZIP의 런처를 실행했다. Python/OS/아키텍처·sys.path·prefix는 evidence/python_environment.log, 경로와 명령은 clean_environment.json, 설치 원문은 launcher.log에 있다. 개발용 설치 패키지나 MAIN의 sys.path를 상속하지 않았다. 최초 pip 설치는 고정 requirements36개와 binary wheel을 사용했고 pip check는 정상이다. wheelhouse는 없어 최초 설치에는 PyPI HTTPS가 필요하다. 인터넷 없는 최초 설치 PASS가 아니다.

실행한 안내 명령:

```sh
python3 -I -S launch_product.py --port 8650 --no-browser --no-live-api
```

원본 ZIP 해제 폴더가 작업 경로이며 기본8616이 사용 중이라 빈8650을 선택했다. 신규 HOME을 통해 기존 키/세션/운영 원장 접근을 분리했다. OPENAI_API_KEY 등 인증정보 환경변수를 전달하지 않았고 실제 키 설정 명령은 실행하지 않았다. 런처가 원본 파일 집합·payload/Manifest 해시를 검사한 뒤 별도 검증 사본에서 Streamlit을 시작했다.106개 파일 검증과 staged bytes 재확인을 로그로 확인했다.

검사 명령 및 종료코드는 evidence/clean_commands.json에 있다. 원본 검사기의 verify 모드로 **54/54 PASS**. 기존 단일5문항·Multi Source7지표·19개 상태 질문·행/출처·Finish·다운로드·오프라인 네트워크/키 차단·테스트 전용 승인 원장 재사용 거절·비용 가드가 검사 범위다. 검증 결과 실제 runtime_root와 python_prefix도 저장했다. 모든 역사적 회귀/현재 MAIN Phase7.4 검사를 이 수치에 합산하지 않는다.

Chrome 신규 검사 **34기록**: Desktop1440×900 및Mobile375×812, OFFLINE/Mock 각각 실제 데이터 계산, 제주시1294/26·한림70/빈칸1·서귀포388/17·도움센터116=108+8·인구43 및483966/178151, SOURCE_PARALLEL LIMITED, 안전한 UNSUPPORTED와 LIVE 미승인 거절, 오류 후 OFFLINE 복구. 다운로드32세트160파일의 표/질문/Source/Metric/Trace/상태/BOM/수식 방어를 대조했다. 콘솔오류0/페이지오류0/수평오버플로0이다. 일부 Streamlit 테마 경고는 프레임워크 한계로 수집했다. 물리 모바일/Safari/IME 전수 검증은 미수행이다.

독립 보조 수량 감사는 원본 CP949 인코딩과 실제 헤더 `종량제 수거함 수`/`재활용 수거함 수`를 확인하여2603/3753으로 계산했다. 초기 보조 스크립트의 인코딩/표시명 가정 오류는 iteration_notes에 구분했으며 원본/제품은 변경하지 않았다.

Windows11 실제 실행은 **NOT_VERIFIED**. 설치된Mac venv 성공을 Windows PASS로 바꾸지 않는다. 검증 전용8650 서버는 종료했고 보호 서버/운영 원장은 유지했다. 실제 OpenAI/공공데이터 API0, 외부 LLM 인증 검사0, 새 실제 승인/키 생성0이다. Mock 도구 선택을 실제 GPT 성공으로 표시하지 않았다.
