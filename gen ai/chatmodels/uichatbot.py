import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import AIMessage, SystemMessage, HumanMessage

load_dotenv()

st.set_page_config(
    page_title="AI Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Custom AI Assistant")

assistant_type = st.selectbox(
    "Choose Assistant Type",
    ["coding", "math", "general", "angry", "funny"]
)

if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(
            content=f"You are a {assistant_type} assistant."
        )
    ]

if "assistant_type" not in st.session_state:
    st.session_state.assistant_type = assistant_type

if st.session_state.assistant_type != assistant_type:
    st.session_state.assistant_type = assistant_type
    st.session_state.messages = [
        SystemMessage(
            content=f"You are a {assistant_type} assistant."
        )
    ]

try:
    model = ChatMistralAI(
        model="mistral-small-latest",
        temperature=0.8,
        max_tokens=500
    )
    st.success("Model Loaded Successfully")
except Exception as e:
    st.error(f"Error: {e}")

for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)

    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

prompt = st.chat_input("Type your message...")

if prompt:
    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    with st.chat_message("user"):
        st.write(prompt)

try:
    response = model.invoke(st.session_state.messages)

    st.session_state.messages.append(
        AIMessage(content=response.content)
    )

    with st.chat_message("assistant"):
        st.write(response.content)

except Exception as e:
    st.error(f"Chat Error: {e}")

    st.session_state.messages.append(
        AIMessage(content=response.content)
    )

    with st.chat_message("assistant"):
        st.write(response.content)