# streamlit_app.py

import streamlit as st
import datetime
import random

# 운세 데이터 (간단한 예시)
# 실제 서비스에서는 더 복잡한 로직이나 외부 API를 사용할 수 있습니다.
horoscope_data = {
    "양자리": "오늘은 새로운 도전을 하기에 좋은 날입니다. 긍정적인 태도를 유지하세요!",
    "황소자리": "안정적인 하루가 될 것입니다. 주변 사람들과의 관계를 소중히 여기세요.",
    "쌍둥이자리": "흥미로운 소식을 접하게 될 수도 있습니다. 열린 마음으로 하루를 보내세요.",
    "게자리": "가족과의 시간이 중요한 날입니다. 사랑하는 사람들과 함께 행복을 나누세요.",
    "사자자리": "당신의 리더십이 빛을 발하는 하루입니다. 자신감을 가지고 행동하세요.",
    "처녀자리": "세심한 계획이 필요한 날입니다. 작은 디테일도 놓치지 마세요.",
    "천칭자리": "균형을 찾는 것이 중요합니다. 중요한 결정을 내릴 때 신중하게 생각하세요.",
    "전갈자리": "깊이 있는 생각을 하기에 좋은 날입니다. 내면의 목소리에 귀 기울여보세요.",
    "궁수자리": "새로운 경험을 통해 시야를 넓힐 수 있습니다. 여행을 계획해보는 건 어떨까요?",
    "염소자리": "목표를 향해 꾸준히 나아가세요. 당신의 노력이 곧 결실을 맺을 것입니다.",
    "물병자리": "창의적인 아이디어가 떠오르는 날입니다. 영감을 놓치지 마세요.",
    "물고기자리": "직관을 따르는 것이 중요한 날입니다. 마음이 이끄는 대로 행동하세요."
}

# 별자리 계산 함수
def get_horoscope_sign(month, day):
    # 양자리 (3월 21일 - 4월 19일)
    if (month == 3 and day >= 21) or (month == 4 and day <= 19):
        return "양자리"
    # 황소자리 (4월 20일 - 5월 20일)
    elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
        return "황소자리"
    # 쌍둥이자리 (5월 21일 - 6월 21일)
    elif (month == 5 and day >= 21) or (month == 6 and day <= 21):
        return "쌍둥이자리"
    # 게자리 (6월 22일 - 7월 22일)
    elif (month == 6 and day >= 22) or (month == 7 and day <= 22):
        return "게자리"
    # 사자자리 (7월 23일 - 8월 22일)
    elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
        return "사자자리"
    # 처녀자리 (8월 23일 - 9월 23일)
    elif (month == 8 and day >= 23) or (month == 9 and day <= 23):
        return "처녀자리"
    # 천칭자리 (9월 24일 - 10월 22일)
    elif (month == 9 and day >= 24) or (month == 10 and day <= 22):
        return "천칭자리"
    # 전갈자리 (10월 23일 - 11월 22일)
    elif (month == 10 and day >= 23) or (month == 11 and day <= 22):
        return "전갈자리"
    # 궁수자리 (11월 23일 - 12월 24일)
    elif (month == 11 and day >= 23) or (month == 12 and day <= 24):
        return "궁수자리"
    # 염소자리 (12월 25일 - 1월 19일)
    elif (month == 12 and day >= 25) or (month == 1 and day <= 19):
        return "염소자리"
    # 물병자리 (1월 20일 - 2월 18일)
    elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
        return "물병자리"
    # 물고기자리 (2월 19일 - 3월 20일)
    elif (month == 2 and day >= 19) or (month == 3 and day <= 20):
        return "물고기자리"
    else:
        return "알 수 없음"

# 페이지 설정
st.set_page_config(
    page_title="오늘 하루 '?'",
    page_icon="✨",
    layout="centered"
)

# 세션 상태 초기화
if 'show_result' not in st.session_state:
    st.session_state.show_result = False

if 'name' not in st.session_state:
    st.session_state.name = ""

if 'birthday' not in st.session_state:
    st.session_state.birthday = datetime.date(2000, 1, 1)

# 시작 페이지 UI
if not st.session_state.show_result:
    st.title("✨ 오늘의 운세 ✨")
    st.subheader("이름과 생일을 입력하고 오늘의 운세를 확인해 보세요!")
    
    with st.form(key='user_input_form'):
        st.session_state.name = st.text_input("이름을 입력하세요", value=st.session_state.name)
        st.session_state.birthday = st.date_input("생일을 선택하세요", value=st.session_state.birthday)
        
        submit_button = st.form_submit_button(label="운세 확인하기")

    if submit_button:
        if st.session_state.name:
            st.session_state.show_result = True
            st.rerun()
        else:
            st.error("이름을 입력해야 합니다.")

# 결과 페이지 UI
else:
    st.title(f"✨ {st.session_state.name}님의 오늘 운세 ✨")
    
    # 별자리 계산
    month = st.session_state.birthday.month
    day = st.session_state.birthday.day
    horoscope_sign = get_horoscope_sign(month, day)
    
    st.write(f"생일: {st.session_state.birthday.strftime('%Y년 %m월 %d일')}")
    st.write(f"당신의 별자리는 **{horoscope_sign}**입니다.")
    
    # 운세 내용 표시
    if horoscope_sign in horoscope_data:
        st.success(horoscope_data[horoscope_sign])
    else:
        st.warning("죄송합니다. 별자리 정보를 찾을 수 없습니다.")

    # 돌아가기 버튼
    if st.button("처음으로 돌아가기"):
        st.session_state.show_result = False
        st.rerun()

