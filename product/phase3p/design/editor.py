"""공식 dialog 수명으로 제출 완료와 편집 초안을 분리한다.

Streamlit popover는 서버 측 닫기 API가 없다. 완료 후 st.rerun()으로
닫을 수 있는 공식 dialog를 사용하며, 초안은 기존 question 키에 유지한다.
"""
import streamlit as st

@st.dialog('질문 수정',width='small',dismissible=True)
def _edit_question(question_panel,execute_requested):
    with st.container(key='forest_editor_body'):
        requested=question_panel(True)
        if st.session_state.pop('editor_cancel_requested',False):
            # full-app rerun으로 dialog를 닫는다. 복원은 submit callback에서 이미 완료했다.
            # 취소가 도구 재실행이나 기존 분석/다운로드 교체를 유발하지 않는다.
            st.rerun()
        execute_requested(requested)
        if requested:st.rerun()

def result_editor(question_panel,execute_requested):
    opened=st.button('질문 수정',icon=':material/edit_note:',key='open_question_editor')
    # fragment에서 전체 재실행으로 넘어갈 때 남아 있는 open trigger도 소비한다.
    # 닫기 의도는 이 한 번만 처리하며 다음 실제 열기 클릭은 정상적으로 수락한다.
    if st.session_state.pop('editor_close_requested',False):return
    if opened:
        if st.session_state.pop('editor_restore_on_open',False):
            completed=st.session_state.get('analysis')
            if completed is not None:st.session_state['question']=completed['question']
        _edit_question(question_panel,execute_requested)
