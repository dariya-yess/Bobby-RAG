import streamlit as st
from llm_client import generate_response

st.set_page_config(
    page_title="Bobby | AI Career Assistant",
    page_icon="💼",
    layout="centered"
)

st.title("💼 Bobby")
st.subheader("Your AI Career Assistant")

st.caption(
    "Helping international students navigate "
    "career opportunities in the UK."
)

st.divider()

question = st.text_input(
    "Ask Bobby a question:",
    placeholder="How can I prepare for a finance internship?"
)

if st.button("Ask Bobby", type="primary"):
    if question.strip():
        with st.spinner("Bobby is thinking..."):
            try:
                answer = generate_response(question)
                st.markdown("### Bobby's answer")
                st.markdown(answer)
            except Exception:
                st.error("Unable to generate a response. Please try again.")
    else:
        st.warning("Please enter a question.")

st.divider()

st.caption("Bobby | EPAM Generative AI Project 2026")
