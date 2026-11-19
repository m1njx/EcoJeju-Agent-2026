"""최종 제품: MAIN 표시/검증 엔진 재사용, 사용자 관리형 유료 세션과 기록."""
from pathlib import Path
import copy,json,os,sys,uuid
ROOT=Path(__file__).resolve().parents[1]
for p in (ROOT,ROOT/'phase1p',ROOT/'phase2p'):
    if str(p) not in sys.path:sys.path.insert(0,str(p))
import streamlit as st
from phase3p import service_router as original,provider_runtime as native
from phase3p.design import view
from phase3p.product_session import Session,PreviewError,DEFAULT_LIMITS,run_live
from phase3p.product_credentials import config_home
from phase3p.design.forest import stylesheet,art,ART
from phase3p.product_editor import result_editor,original_reset
from phase3p.product_submission import Submissions
from phase3p.design import multi_view,product_results
from phase3p import product_experience
from phase3p.multi_service import comparison_context

original_new_question=original_reset(view)
if 'product_submissions' not in st.session_state:
    st.session_state['product_submissions']=Submissions()
coordinator=st.session_state['product_submissions']

def mode():return st.session_state.get('product_provider','OFFLINE')
def current_session():
    path=st.session_state.get('product_ledger')
    return Session(path) if path else None
def clear_result():
    coordinator.cancel(invalidate=True)
    st.session_state.pop('product_editor_open',None)
    st.session_state.pop('product_query_context',None)
    st.session_state.pop('product_experience',None)
    st.session_state.pop('product_scroll_to_result',None)
    original_new_question()

class Service:
    result_first_enabled=True
    preview_caption='이 첫 화면 미리보기는 OFFLINE 계산입니다. 선택한 GPT 모드의 응답이나 입력한 질문의 결과가 아닙니다.'
    scope_caption='고정 공개자료 4종 · 등록 기록·자료 품질·인구 현황을 출처와 함께 확인합니다.'
    def __getattr__(self,name):return getattr(original,name)
    @property
    def submissions(self):
        return st.session_state['product_submissions']

    @staticmethod
    def analyse(job, selected, session, multi, context_result):
        if selected=='LIVE':
            if session is None:
                raise original.legacy.UIError('PRODUCT_ACTIVATION_REQUIRED')
            try:
                result=run_live(session,job.question,multi,context_result=context_result,
                                submission_id=job.id,cancelled=job.cancelled)
            except PreviewError as exc:
                raise original.legacy.UIError(exc.code) from None
        else:
            result=native.run_selected(job.question,multi,mode=selected,context_result=context_result)
        if job.source_id:
            sources=([ref['source_id'] for ref in result.get('sources',[])] if result.get('_multi_source')
                     else [result['data']['source_id']])
            if job.source_id not in sources:
                raise original.legacy.UIError('SOURCE_SELECTION_BINDING_MISMATCH')
        experience=product_experience.prepare(result,selected,multi)
        context=comparison_context(result)
        if context is None and result['status']=='UNSUPPORTED':
            context=context_result or (comparison_context(experience['related']) if experience['related'] else None)
        return result,experience,context,selected

    def advance_submission(self):
        job=self.submissions.current()
        if job is None:
            return
        if not job.done:
            prior=st.session_state.get('product_query_context')
            selected=mode()
            session=current_session() if selected=='LIVE' else None
            self.submissions.launch(job,self.analyse,selected,session,original.multi_source_enabled(),
                                    comparison_context(prior) if prior is not None else None)
            return
        # The finished job stays owned until the UI commit completes. Rerunning the
        # commit may replace fields but can never append the same history entry twice.
        if self.submissions.current() is not job:
            return
        state=st.session_state
        state.pop('analysis',None)
        state.pop('input_error',None)
        state.pop('show_live_gate',None)
        state['product_editor_open']=False
        state['question']=job.question
        if job.cancelled.is_set():
            state['input_error']='분석을 취소했습니다. 새 질문을 제출할 수 있습니다.'
        elif not job.question.strip():
            state['input_error']='질문을 입력하거나 위 예시를 선택해 주세요.'
        elif job.result is None:
            state['input_error']=(view.friendly_error(job.error.code) if isinstance(job.error,original.legacy.UIError)
                                  else '검증 중 문제가 발생해 분석을 중단했습니다. 질문을 다시 확인해 주세요.')
        else:
            result,experience,context,selected=job.result
            state['product_experience']=experience
            state['product_query_context']=context
            state['product_scroll_to_result']=True
            history=state.setdefault('product_history',[])
            if not any(entry['id']==job.id for entry in history):
                history.append({'id':job.id,'provider':selected,'question':job.question,
                                'result':copy.deepcopy(result),'experience':copy.deepcopy(experience)})
            state['analysis']=result
            state['editor_close_requested']=True
            for key in ('population_city','population_search'):
                state.pop(key,None)
        self.submissions.acknowledge(job)

    @st.fragment(run_every=1.0)
    def render_progress(self):
        job=self.submissions.current()
        if job is None:
            return
        if job.done:
            if self.submissions.request_refresh(job):
                st.rerun(scope='app')
            return
        st.status('원본을 계산하고 연결을 확인하고 있습니다…',expanded=False)
        st.button('분석 취소',key='cancel_analysis_'+job.id,on_click=self.submissions.cancel,
                  kwargs={'job':job},disabled=job.cancelled.is_set())
        if job.cancelled.is_set():
            st.caption('취소 요청을 처리하고 있습니다.')

view.service=Service()
view.new_question=clear_result
view.result_editor=result_editor
multi_view.result_editor=result_editor
view.selected_mode=mode
view.mode_label=lambda:'현재 선택: '+native.LABELS[mode()]
view.result_panel=lambda result:product_results.render(result,view.service,view.question_panel,view.execute_requested,result_editor,mode(),view.question_action)
MESSAGES={'PRODUCT_ACTIVATION_REQUIRED':'먼저 사이드바의 Live 사용량 설정에서 한도를 확인하고 유료 사용을 활성화해 주세요.',
          'PREVIEW_SESSION_STOPPED':'이 유료 세션은 종료·중단되었거나 실행 중입니다. 한도를 확인하고 필요하면 새 세션을 명시적으로 활성화해 주세요.',
          'PREVIEW_APPROVAL_EXPIRED':'설정한 사용 시간이 끝났습니다. 추가 호출을 차단했습니다.',
          'PROVIDER_TIMEOUT':'GPT 응답 연결 시간이 초과되어 중단했습니다. 자동 재시도는 없으며 이미 접수된 요청에는 비용이 발생할 수 있습니다.',
          'PROVIDER_DEADLINE_EXCEEDED':'GPT 응답을 기다리는 시간이 초과되어 중단했습니다. 자동 재시도는 없으며 이미 접수된 요청에는 비용이 발생할 수 있습니다.',
          'TOTAL_TIMEOUT':'분석 전체 제한 시간이 초과되어 중단했습니다. 자동 재시도는 없습니다.',
          'PREVIEW_QUESTION_LIMIT':'설정한 질문 한도에 도달했습니다.',
          'LOCAL_ENV_MISSING':'서버 키 파일이 없습니다. START_HERE의 키 설정 절차를 확인해 주세요. OFFLINE은 계속 사용할 수 있습니다.',
          'LOCAL_ENV_WINDOWS_ACL_OR_FORMAT':'Windows 키 파일의 접근 권한 또는 형식을 확인하지 못했습니다. 관리자 허용·ACL 안내를 확인해 주세요.',
          'PRODUCT_LIVE_DISABLED_FOR_TESTING':'이 실행은 오프라인 QA 환경입니다. 실제 Live 요청을 보내지 않았습니다.'}
view.friendly_error=lambda code:MESSAGES.get(code,native.friendly_error(code))

st.set_page_config(page_title='EcoJeju · 제주 데이터 분석',layout='wide')
view.sync_session_mode(mode(),original.multi_source_enabled())
view.service.advance_submission()
ART['sidebar_reference_inspired.png']='../citrus/citrus_sidebar_product.svg'
st.markdown('<style>'+stylesheet()+'''[data-testid="stAppViewContainer"]{background:#F7F8F1} [data-testid="stSidebar"]{background:#E9F1E7} [data-testid="stSidebar"] :is(p,label,button){font-family:SUIT,sans-serif;word-break:keep-all} [data-testid="stBaseButton-primaryFormSubmit"]{background:#287458;color:white;border-color:#287458} .product-brand{font:600 28px SUITE,SUIT,sans-serif;color:#287458;margin:8px 0 16px;display:flex;gap:10px;align-items:center}.product-brand img{width:44px;height:44px}</style>''',unsafe_allow_html=True)
with st.sidebar:
    st.markdown('<div class="product-brand">'+art('citrus_mark.svg','symbol')+'EcoJeju</div>',unsafe_allow_html=True)
    st.caption('Candidate B.2.3 · 기본 OFFLINE')
    st.markdown('<style>'+Path(__file__).with_name('design').joinpath('product_results.css').read_text(encoding="utf-8")+'</style>',unsafe_allow_html=True)
    st.subheader('분석 방식')
    st.selectbox('Provider',['OFFLINE','MOCK_LIVE','LIVE'],key='product_provider',
        format_func=lambda v:{'OFFLINE':'OFFLINE · 무료 로컬 분석','MOCK_LIVE':'MOCK LIVE · 무과금 도구 모의','LIVE':'GPT LIVE · 유료 API'}[v])
    st.caption(('자료4종' if original.multi_source_enabled() else '제주시 단일 자료')+' · 기본은 무료 OFFLINE · 모드 변경 시 현재 결과를 분리합니다.')
    with st.expander('GPT Live 사용량 설정',expanded=mode()=='LIVE'):
        st.caption('설정 모델: '+native.MODEL)
        st.caption('키는 웹 화면에 입력하지 않습니다. 서버의 개인 설정 폴더에서만 관리합니다.')
        key_dir=Path(os.environ['ECOJEJU_KEY_DIRECTORY']) if os.environ.get('ECOJEJU_KEY_DIRECTORY') else config_home()
        st.code(str(key_dir/'.env.local'),language=None)
        activation_epoch=coordinator.activation_generation()
        with st.form('product_activation'):
            calls=st.number_input('총 API 요청 한도',1,10000,120,step=1)
            per_question=st.number_input('질문당 요청 한도',1,16,8,step=1)
            tokens=st.number_input('누적 예약 토큰 한도',1000,100000000,1000000,step=1000)
            cost=st.number_input('로컬 예약 비용 USD',0.01,100.0,1.0,step=0.10)
            questions=st.number_input('질문 한도 (0: 별도 제한 없음)',0,10000,0)
            minutes=st.number_input('사용 시간 분 (0: 별도 제한 없음)',0,10080,0)
            consent=st.checkbox('이 한도 내 유료 API 사용과 필요한 최소 분석 메타데이터 전송에 동의합니다.')
            submitted=st.form_submit_button('새 유료 세션 활성화',key=f'activate_live_{activation_epoch}',
                                            disabled=coordinator.current() is not None)
        if submitted and coordinator.accept_activation(activation_epoch):
            if not consent:st.warning('유료 사용 동의를 선택해야 합니다. 아직 API를 호출하지 않았습니다.')
            elif os.environ.get('ECOJEJU_PRODUCT_TEST_ONLY')=='true':st.warning('오프라인 QA 실행에서는 실제 유료 승인을 만들지 않습니다.')
            else:
                try:
                    limits=dict(DEFAULT_LIMITS,max_calls=int(calls),max_question_calls=int(per_question),max_reserved_tokens=int(tokens),budget_usd=f'{cost:.2f}',max_questions=int(questions),max_minutes=int(minutes))
                    target=config_home()/'sessions'/uuid.uuid4().hex/'evaluation.sqlite3'
                    session=Session.prepare(target,limits)
                    session.approve(approved_scope_hash=session.snapshot()['scope_sha256'],source_reference='LOCAL_USER_UI_EXPLICIT_CONSENT')
                    st.session_state['product_ledger']=str(target);clear_result()
                    st.success('새 한도로 활성화했습니다. 질문을 실행할 때만 비용이 발생합니다.')
                except Exception:st.error('승인 원장 생성에 실패했습니다. 실제 API를 호출하지 않았습니다.')
        session=current_session()
        if session:
            try:
                info=session.snapshot();st.write('세션 상태: '+info['state'])
                st.write('질문 제출',info['questions'])
                st.write('실제 요청',str(info['api_requests'])+' / '+str(info['scope']['max_calls']))
                st.write('보고 토큰',info['reported_tokens']);st.write('로컬 예약 USD',info['reserved_cost_usd']);st.write('사용량 추정 USD',info['estimated_cost_usd'])
                if info['expires']:st.caption('만료 '+info['expires'])
                st.caption('예약은 실제 청구 상한 보장이 아닙니다. 실패 후 자동 재시도/자동 연장하지 않습니다.')
            except Exception:st.error('원장 상태 오류입니다. 유료 실행은 차단됩니다.')
        else:st.caption('현재 활성화된 유료 세션 없음 · 키 존재만으로 실행하지 않습니다.')
    if st.button('새 분석 시작',key='product_new_analysis'):clear_result();st.rerun()
    if st.button('새 대화 · 기록 지우기',key='product_new_conversation'):
        st.session_state.pop('product_history',None);clear_result();st.rerun()
    if st.button('현재 Live 세션 사용 중지',key='product_deactivate'):
        st.session_state.pop('product_ledger',None);clear_result();st.rerun()
    with st.expander('이전 결과 · 대화 기록'):
        history=list(st.session_state.get('product_history',[]))
        if history:
            selected=st.selectbox('이전 분석',list(range(len(history))),format_func=lambda i:f"{i+1}. [{history[i]['provider']}] {history[i]['question']}")
            if st.button('이 결과 다시 보기'):
                st.session_state.pop('product_editor_open',None)
                st.session_state['analysis']=copy.deepcopy(history[selected]['result'])
                st.session_state['product_experience']=copy.deepcopy(history[selected]['experience'])
                entry = history[selected]
                context = entry['experience']['related'] or entry['result']
                st.session_state['product_query_context'] = (
                    comparison_context(context) if entry['provider'] == mode() else None
                )
                st.session_state['product_scroll_to_result']=True
                st.session_state['question']=history[selected]['question'];st.session_state.pop('input_error',None)
                st.rerun()
        else:st.caption('분석 기록이 없습니다. 실행 방식별 기록을 이 브라우저 세션에 보관합니다.')
    with st.expander('추천 분석 · 비교 안내'):
        examples=['제주시 클린하우스 지역별 등록 현황','한림읍 클린하우스 자료 품질',
                  '서귀포시 클린하우스 등록 현황','서귀포시 지역별 클린하우스 등록 현황',
                  '지역별 재활용도움센터 현황','재활용도움센터 운영시간','제주 읍면동별 주민등록인구',
                  '제주시와 서귀포시 클린하우스 비교해줘']
        for i,question in enumerate(examples):
            key,queue=view.question_action('product_example_'+str(i))
            st.button(question,key=key,on_click=queue,args=(question,),width='stretch',
                      disabled=coordinator.current() is not None)
        st.caption('두 도시의 등록 자료는 병렬로 확인합니다. 기준 시점·정의가 달라 우열/합산/인구당 비율로 해석하지 않습니다.')
    with st.expander('4종 데이터 출처 탐색'):
        if original.multi_source_enabled():
            from phase3p.design.multi_view import explore
            key,queue=view.question_action('multi_source_run')
            explore(queue,action_key=key,bind_source=True)
        else:st.caption('현재 실행은 기존 제주시 단일 모드입니다. 기본 제품 런처는4종 모드로 시작합니다.')
    st.markdown(art('sidebar_reference_inspired.png','oreum'),unsafe_allow_html=True)
    st.caption('공개자료의 등록 기록·정의·기준 시점을 함께 확인합니다.')

view.navigation=lambda dataset:None
view.main()
