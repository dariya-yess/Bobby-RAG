import streamlit as st
from rag import ask_bobby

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

with st.sidebar:
    st.header("About Bobby")
    st.write(
        "Bobby uses Retrieval-Augmented Generation "
        "(RAG) to provide career guidance."
    )

    st.header("Knowledge Base")
    st.write("• Finance internships")
    st.write("• UK visa requirements")
    st.write("• CV and applications")
    st.write("• Interview preparation")

    st.info(
        "Always verify deadlines and visa rules "
        "using official sources."
    )

    st.header("Technology")
    st.write("ChromaDB")
    st.write("Sentence Transformers")
    st.write("Gemini")
    st.write("Streamlit")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            with st.expander("Retrieved sources"):
                for i, source in enumerate(message["sources"], 1):
                    st.markdown(
                        f"**[{i}] {source['title']}**"
                    )
                    st.write(source["source"])

question = st.chat_input("Ask Bobby about your career...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching the knowledge base..."):
            try:
                answer, sources = ask_bobby(question)

                st.markdown(answer)

                with st.expander("Retrieved sources"):
                    for i, source in enumerate(sources, 1):
                        st.markdown(
                            f"**[{i}] {source['title']}**"
                        )
                        st.write(source["source"])

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception:
                st.error("Unable to generate a response. Please try again.")

st.divider()
st.caption("Bobby | EPAM Generative AI Project 2026")
