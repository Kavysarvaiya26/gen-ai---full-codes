import streamlit as st
import tempfile

from core import create_vector_store, ask_question

st.set_page_config(
    page_title="PDF Chatbot",
    page_icon="📄"
)

st.title("📄 PDF Chatbot")

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file:

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as temp_file:

        temp_file.write(
            uploaded_file.read()
        )

        pdf_path = temp_file.name

    if "vector_store" not in st.session_state:

        with st.spinner(
            "Processing PDF..."
        ):

            st.session_state.vector_store = (
                create_vector_store(pdf_path)
            )

    st.success(
        "PDF Ready! Ask Questions."
    )

    question = st.text_input(
        "Ask a question"
    )

    if question:

        with st.spinner(
            "Thinking..."
        ):

            answer = ask_question(
                st.session_state.vector_store,
                question
            )

        st.write("### Answer")
        st.write(answer)