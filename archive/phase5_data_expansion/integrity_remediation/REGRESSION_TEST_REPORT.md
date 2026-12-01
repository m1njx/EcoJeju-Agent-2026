# 전체 회귀 결과

| 시험 | 실제 결과 | 증거 |
| --- | --- | --- |
| 수정 전 최신 독립QA45 |36 PASS/9 FAIL|before_45.json |
| 수정 후 같은QA45 |45 PASS/0 FAIL|after_45.json |
| 기존DATA자체22 |22 PASS,exit0|replays/after의DATA22.txt와after로그 |
| 이전독립34 |32 PASS/2 FAIL|regression_legacy34_actual.json |
| 기존DATA v2 14 |14 PASS,exit0|regression_DATA_v2_14.txt |
| 신규반례 |32 PASS,exit0|adversarial_tests.log |
| 정상7지표 독립수치 |7/7일치|seven_values_validation.json |
| 동일입력·정제결정성 |지표2회동일,v2정제CLI2회동일|determinism.json,regression_summary.json |

기존독립34의좌표·날짜2FAIL은원래기대값에서그대로남는다. 현재Major2결함의9개FAIL해소와혼합하지않는다. QA코드는전용루트에복제하고바이트동일성을확인했다. 기존독립QA원본을실행해그경로에쓰기하지않았다. 초깃값/기대값변경,skip,xfail없음. 모든실제명령/exit는before_45/after_45와legacy_regression_command,regression_commands에보존했다.

실행명령: python3 -B phase5_data_expansion/integrity_remediation/scripts/replay.py before (코드수정전실행),같은명령 after,legacy_regression.py,python3 -B -m unittest discover -s phase5_data_expansion/integrity_remediation/tests -v. 런너는저장된공식문서만읽고네트워크를거부한다.
