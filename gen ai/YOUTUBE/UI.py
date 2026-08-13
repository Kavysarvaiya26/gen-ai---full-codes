import streamlit as st
from backend import get_answer

st.set_page_config(
    page_title="YouTube Chatbot",
    page_icon="🎥"
)

st.title("🎥 YouTube Chatbot")

url = st.text_input(
    "Paste YouTube Link"
)

question = st.text_input(
    "Ask a question"
)

if st.button("Ask"):

    try:
        answer = get_answer(
            url,
            question
        )

        st.success(answer)

    except Exception as e:
        st.error(str(e))