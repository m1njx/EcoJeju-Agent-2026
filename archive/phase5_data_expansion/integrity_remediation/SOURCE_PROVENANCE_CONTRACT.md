# 출처 불변 계약

metric_id → 배포코드에 고정된 검증 계약 → Source ID/역할/버전/원본경로·해시 → 고정 정제본/행 추적 → 결과 source_refs를 결합한다. 입력 snapshot.raw_files와 files를 서로 독립적인 권위로 사용하지 않는다. SOURCE_PARALLEL도 고정 EXISTING 원본에서만1294와 실제 등록일을 읽고 A 원본에서388과 실제 기준일을 읽는다. 포인터를 바꾼 metadata는 파일 조회 전에 거부된다.

Source Label은 검증계약의 공식명칭에서 생성하며 요청의 라벨·모델 생성 이름을 받지 않는다. 등록되지 않은 Source,다른버전,원본SHA,정제SHA,whitelist/후보Registry의SourceID 변조 모두 거부한다. 기존 제주시 참조는 신뢰된 기존 승인ID 한 개이며 새Registry등록이 아니다.

결과는 source_refs에 Source ID,version,label,raw_sha256,processed_sha256,input/included/excluded/pending counts를 담고 최상위에 unit,reference_time,region_scope,aggregation_definition,quality_flags,required_user_notice,computation_status,contract_sha256을 제공한다. 병렬지표는 여러 출처를 합치지 않고 각각의증거로 분리한다. C분모는없으며재고인구표시다.

verify_result는 자신이선언한 해시만 비교하는 대신 현재검증입력으로 해당지표를 다시 계산해 전체봉투를 대조한다. 결과생성뒤SourceID/라벨/값/버전/단위/주의문을 바꾸면 실패한다. 서명된 영구문서가 아니라 고정계약에 대한 오프라인 재검증 방식이다. 이후표시단계가 검증을 생략하면 보호가 보장되지 않으므로 미래 MAIN adapter/E2E가 필요하다.
