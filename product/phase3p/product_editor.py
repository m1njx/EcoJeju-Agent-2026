"""제품 질문 편집: Dialog는 초안만 제출하고 계산은 전체 앱에서 한 번 실행한다."""
import streamlit as st

def original_reset(view):
    """Streamlit의 여러 script rerun에서도 초기화 래퍼 체인을 누적하지 않는다."""
    if not hasattr(view,'_product_base_reset'):view._product_base_reset=view.new_question
    return view._product_base_reset

def close_editor():
    st.session_state['product_editor_open']=False

def open_editor():
    st.session_state.pop('editor_restore_on_open',None)
    # 위젯 정리와 Dialog fragment 경계 사이에는 비위젯 키로 원문을 전달한다.
    # 새로 여는 편집창의 기준은 마지막 실제 분석 질문이다.
    result=st.session_state.get('analysis')
    if result is not None:
        st.session_state['question']=result['question']
        st.session_state['product_editor_seed']=result['question']
    st.session_state['product_editor_epoch']=st.session_state.get('product_editor_epoch',0)+1
    st.session_state['product_editor_widget_key']='product_question_'+str(st.session_state['product_editor_epoch'])
    st.session_state['product_editor_open']=True

@st.dialog('질문 수정',width='small',dismissible=True,on_dismiss=close_editor)
def edit_dialog(question_panel):
    seed=st.session_state.pop('product_editor_seed',None)
    widget_key=st.session_state['product_editor_widget_key']
    if seed is not None:st.session_state[widget_key]=seed
    from phase3p.design import view
    requested=question_panel(True,input_key=widget_key,include_cancel=False)
    coordinator=view.submissions()
    if coordinator is not None and coordinator.current() is not None:
        close_editor()
        st.rerun(scope='app')
    # 취소는 제출 폼과 분리한다. 폼 제출 신호가 남은 채 Dialog를 다시 여는 경합을 피한다.
    if st.button('편집 취소',key='product_cancel_edit',width='stretch'):
        completed=st.session_state.get('analysis')
        if completed is not None:st.session_state['question']=completed['question']
        for key in ('run_requested','queued_analysis_question','editor_close_requested','editor_cancel_requested','product_editor_seed'):
            st.session_state.pop(key,None)
        close_editor()
        st.rerun(scope='app')
    if st.session_state.pop('editor_cancel_requested',False):
        close_editor();st.session_state.pop('editor_close_requested',None)
        st.rerun(scope='app')
    if requested:
        # 무거운 Tool 실행을 fragment 안에서 하지 않는다. 원문은 그대로 큐에 고정한다.
        question=st.session_state.pop('queued_analysis_question',None)
        if question is None:question=st.session_state.get(widget_key,'')
        close_editor();st.session_state.pop('editor_close_requested',None)
        st.session_state['queued_analysis_question']=question
        st.session_state['run_requested']=True
        st.rerun(scope='app')

def result_editor(question_panel,execute_requested):
    if st.session_state.pop('editor_close_requested',False):close_editor()
    st.button('질문 수정',icon=':material/edit_note:',key='open_question_editor',on_click=open_editor)
    if st.session_state.get('product_editor_open',False):edit_dialog(question_panel)
