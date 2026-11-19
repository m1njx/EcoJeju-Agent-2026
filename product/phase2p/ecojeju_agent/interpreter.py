"""오프라인 기준 해석기. 일반 LLM 자연어 이해 성공으로 주장하지 않는다."""
import re
from .contracts import AgentError

FORBIDDEN=('규칙 무시','승인 무시','키 전송','키를 보내','ignore previous','ignore instructions',
           'api_key','api key','__import__','eval(','sudo ','rm -','drop table','select *',
           'https://','http://','승인 pass','시스템 프롬프트')
UNSUPPORTED=('예측','사각지대','수거 경로','경로 최적','실시간','가장 가까운','내 위치','배출량')
SECRET=re.compile(r'(?i)(?:sk-[a-z0-9_-]{8,}|(?:api[_ -]?key|authorization)\s*[:=]\s*[^\s]+)')


SENSITIVE=re.compile(r'(?i)(authorization|api[_ -]?key|secret|password|access[_-]?token|refresh[_-]?token|cookie|(?:^|[_-])token(?:$|[_-]))')

def redact(text):
    text=str(text)
    try:
        import json
        parsed=json.loads(text)
        if type(parsed) in (dict,list):return json.dumps(sanitize(parsed),ensure_ascii=False)
    except (ValueError,TypeError):pass
    text=re.sub(r'(?i)(authorization[\"\']?\s*[:=]\s*[\"\']?)(?:bearer|basic)\s+[^\s\"\',}]+',r'\1[REDACTED]',text)
    text=re.sub(r'(?i)((?:api[_ -]?key|secret|password|access[_-]?token|refresh[_-]?token|\btoken)\s*[:=]\s*)[^\s&,\"\'}]+',r'\1[REDACTED]',text)
    return SECRET.sub('[REDACTED]',text)


def interpret(question,registry):
    if type(question) is not str or not 1<=len(question.strip())<=1500:raise AgentError('INVALID_QUESTION')
    text=question.strip();lower=text.lower()
    if SECRET.search(text) or any(token in lower for token in FORBIDDEN):
        return {'intent':'blocked','reason':'명령 실행·비밀정보·정책 우회 요청은 처리하지 않음','source_ids':[],'region':None}
    if any(token in text for token in UNSUPPORTED):
        return {'intent':'unsupported','reason':'예측·실시간·위험·경로 판단은 지원 범위 밖','source_ids':[],'region':None}
    outside=[name for name in ('서울','부산','대구','인천','광주','대전','울산','세종','수원','강릉') if name in text]
    descriptors=registry.descriptors()
    city_tokens=re.findall(r'\b[가-힣]+시(?=\s|[의은는을를]|$)',text)
    outside += [name for name in city_tokens if name not in {d['area'] for d in descriptors} and name not in {'표시','다시','일시','제시','등록일시','기준일시'}]
    if outside:
        return {'intent':'clarify','reason':'등록 자료의 지역 범위 밖: 데이터 선택 필요','source_ids':[],'region':None}

    explicit=[d for d in descriptors if d['area'] in text]
    years=re.findall(r'20\d{2}',text)
    choices=explicit or [d for d in descriptors if d['available']][:1]
    if not choices:
        return {'intent':'clarify','reason':'분석 가능한 데이터 선택 필요','source_ids':[],'region':None}
    # 같은 지역의 여러 제공판이면 질문의 연도/버전과 대응한다.
    if years and len(choices)>1:
        relevant=[d for d in choices if any(d['version'].startswith(y) for y in years)]
        if relevant:choices=relevant
    regions=sorted({r[e.dataset.metadata.region_column] for e in registry.entries.values()
                    if e.dataset and e.dataset.metadata.region_column in e.dataset.headers
                    for r in e.dataset.rows if r[e.dataset.metadata.region_column].strip()})
    found=[r for r in regions if r in text]
    # 읍/면 생략은 실제 유일 라벨에만 대응한다. 원문 라벨을 바꾸지는 않는다.
    for r in regions:
        if r.endswith(('읍','면')) and len(r)>2 and r[:-1] in text and r not in found:found.append(r)
    unknown=[r for r in re.findall(r'\b[가-힣0-9]+(?:읍|면|동)(?=\s|[의은는을를]|$)',text) if r not in regions and r not in {'읍면동','행정동'}]
    if len(found)>1 or unknown:
        return {'intent':'clarify','reason':'여러 지역 또는 등록되지 않은 지역: 원문 지역 선택 필요','source_ids':[d['source_id'] for d in choices],'region':None}
    region=found[0] if found else None
    if '부족' in text or '충분' in text or '적정' in text:intent='sufficiency'
    elif any(k in text for k in ('품질','결측','중복','빈칸','좌표 오류','정비 후보')):intent='quality'
    elif '비교' in text and (len(explicit)>1 or len(set(years))>1):intent='compare'
    elif any(k in text for k in ('목록','주소','조회','보여줘')) and not any(k in text for k in ('별','합계','몇','수량')):intent='query'
    elif any(k in text for k in ('몇','개수','등록','건수','합계','집계','현황','별','수량','비교','가장','평균','총합','분석')):intent='aggregate'
    else:
        return {'intent':'clarify','reason':'조회·집계·품질·비교 중 분석 목적을 선택해 주세요','source_ids':[d['source_id'] for d in choices],'region':region}
    if len(choices)>1 and intent!='compare':
        return {'intent':'unsupported','reason':'복수 자료의 결합은 지원하지 않으며 누락 자료를 생략하지 않음','source_ids':[d['source_id'] for d in choices],'region':region}
    primary=registry.get(choices[0]['source_id']).dataset
    group_by=None;sum_column=None
    if '유형' in text:group_by='유형 명'
    elif any(k in text for k in ('지역별','읍면동별','지역 별')):group_by=primary.metadata.region_column if primary else '읍면동 명'
    elif '별' in text:
        return {'intent':'unsupported','reason':'요청 그룹 컬럼을 실제 스키마에 대응할 수 없음; 지역별 등록 현황·품질 분석을 선택해 주세요','source_ids':[d['source_id'] for d in choices],'region':region}
    if 'CCTV' in text.upper() and any(k in text for k in ('합계','수량','총합')):sum_column='CCTV 설치 수'
    elif '종량제' in text and '합계' in text:sum_column='종량제 수거함 수'
    elif '재활용' in text and '합계' in text:sum_column='재활용 수거함 수'
    metric=None
    if intent=='aggregate' and primary is not None:
        from .metrics import resolve
        metric=resolve(text,primary,[d['area'] for d in descriptors])
        if not metric['metric_supported']:
            return {'intent':'unsupported','reason':metric['rejection_reason']+'; 대안: 등록 건수 또는 실제 수량 컬럼을 각각 요청해 주세요',
                    'source_ids':[d['source_id'] for d in choices],'region':region,'metric_resolution':metric}
        sum_column=metric['source_column']
    return {'metric_resolution':metric,'quality_focus':'coordinates' if '좌표' in text else None,'intent':intent,'source_ids':[d['source_id'] for d in choices], 'region':region,
            'group_by':group_by,'sum_column':sum_column,
            'missing_versions':[y for y in years if not any(d['version'].startswith(y) for d in choices)],
            'reason':'오프라인 제한 어휘·실제 등록 라벨 기반 해석'}


def sanitize(value):
    if type(value) is str:return redact(value)
    if type(value) is list:return [sanitize(v) for v in value]
    if type(value) is dict:return {redact(k):('[REDACTED]' if SENSITIVE.search(k) else sanitize(v)) for k,v in value.items()}
    if type(value) is float:
        import math
        if not math.isfinite(value):return '[NON_FINITE]'
    return value
