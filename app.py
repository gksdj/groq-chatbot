import streamlit as st
from groq import Groq

# =========================
# 기본 설정
# =========================
st.set_page_config(page_title="⚡ 번개 챗봇 AI", page_icon="⚡")
st.title("⚡ 번개 챗봇 AI")
st.caption("초고속 Groq 기반 나만의 AI 챗봇")

# =========================
# Groq API 연결
# =========================
client = Groq(api_key=st.secrets["GROQ_API_KEY"])

# =========================
# 세션 상태 초기화
# =========================
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": """
너는 코딩을 아주 쉽게 알려주는 친절한 선생님이야.
설명은 소설처럼 풍부하고 감성적으로 표현해줘.
비유와 예시를 활용해 이해하기 쉽게 설명해줘.
사용자가 이미지 생성을 요청하면,
아주 구체적이고 상세한 이미지 프롬프트를 만들어줘.
"""
        }
    ]

# =========================
# 사이드바
# =========================
with st.sidebar:
    st.header("⚡ 설정")
    if st.button("🗑 대화 내용 지우기"):
        st.session_state.messages = st.session_state.messages[:1]
        st.rerun()

# =========================
# 기존 대화 출력
# =========================
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# =========================
# 사용자 입력
# =========================
if prompt := st.chat_input("무엇이든 물어보세요! (이미지도 만들어드려요 🎨)"):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    # 이미지 요청 감지
    image_keywords = ["이미지", "그림", "사진", "image", "draw"]
    if any(keyword in prompt.lower() for keyword in image_keywords):
        image_prompt = f"""
아래 설명을 기반으로 매우 상세한 AI 이미지 생성 프롬프트를 작성하세요:

{prompt}

스타일, 조명, 카메라 각도, 분위기, 색감, 디테일을 포함하세요.
영어로 작성하세요.
"""
        st.session_state.messages.append({"role": "user", "content": image_prompt})

    # =========================
    # AI 응답 생성
    # =========================
    with st.chat_message("assistant"):
        message_placeholder = st.empty()

        # 🔥 반드시 최신 모델로 변경
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # ✅ 여기 바뀜
            messages=st.session_state.messages,
            temperature=0.85,
            max_tokens=1024
        )

        ai_reply = response.choices[0].message.content
        message_placeholder.markdown(ai_reply)

    st.session_state.messages.append({"role": "assistant", "content": ai_reply})
    