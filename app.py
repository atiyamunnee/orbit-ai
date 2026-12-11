
import streamlit as st
from generation import generate_answer

st.set_page_config(
    page_title="Orbit AI",
    page_icon="🪐",
    layout="centered"
)

st.title("🪐 Orbit AI")
st.caption(
    "Explore the solar system with a NASA-grounded AI assistant."
)

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []


def display_sources(sources):
    with st.expander("Retrieved sources"):
        for i, source in enumerate(sources, start=1):
            st.markdown(f"**Source [{i}]**")

            filename = source["source"].split("/")[-1]
            st.markdown(f"Document: `{filename}`")

            score = source.get("reranker_score")

            if score is not None:
                st.caption(
                    f"Semantic relevance score: {score:.3f}"
                )

            st.write(source["content"])
            st.divider()


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            display_sources(message["sources"])


# Accept user input
if question := st.chat_input(
    "Ask me anything about the solar system..."
):

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        try:
            with st.spinner("Searching the cosmos..."):
                result = generate_answer(question)

            st.markdown(result["answer"])

            if result["sources"]:
                display_sources(result["sources"])

            st.session_state.messages.append({
                "role": "assistant",
                "content": result["answer"],
                "sources": result["sources"]
            })

        except Exception:
            st.error(
                "Unable to generate an answer. "
                "Please try again."
            )


# Sidebar
with st.sidebar:
    st.header("About Orbit AI")

    st.write(
        "A retrieval-augmented generation application "
        "powered by Azure AI and NASA reference documents."
    )

    st.subheader("Technology Stack")

    st.markdown("""
    - Azure Blob Storage
    - Azure AI Search
    - Azure OpenAI
    - GPT-4.1-mini
    - Text Embedding 3 Small
    - Python
    - Streamlit
    """)

    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
