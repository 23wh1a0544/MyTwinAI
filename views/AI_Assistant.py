import streamlit as st
from services.smart_ai import answer_question
from services.gemini_service import get_gemini_model


def show_ai_assistant():

    st.title("My Twin AI Assistant")

    if "user_id" not in st.session_state:
        st.warning("Please login first")
        st.stop()

    user_id = st.session_state.user_id

    question = st.text_input("Ask about your schedule")

    response = None

    if st.button("Ask") and question:

        llm = get_gemini_model()
        response = answer_question(llm, user_id, question)

    if response:
        st.success(response)
