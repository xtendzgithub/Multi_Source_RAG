
import os
import streamlit as st
from dotenv import load_dotenv

#Import our modular RAG components

from rag.loaders import (load_uploaded_documents,load_website_documents)
from rag.pipeline import build_rag_chain
from ui.chat import render_animated_bot




# --------------------------------------------------
# 1. CONFIGURATION
# --------------------------------------------------




load_dotenv()

os.environ.setdefault(
    "USER_AGENT",
    "MultiSourceRAGChatbot/1.0"
)

st.set_page_config(
    page_title="Multi-Source RAG Chatbot",
    page_icon="🤖",
    layout="wide"
)




# --------------------------------------------------
# 2. SESSION STATE
# --------------------------------------------------




DEFAULT_SESSION_VALUES = {
    "messages": [],
    "rag_chain": None,
    "chunk_count": 0,
    "document_count": 0
}

for key, default_value in DEFAULT_SESSION_VALUES.items():

    if key not in st.session_state:
        st.session_state[key] = default_value





# --------------------------------------------------
# 3. SIDEBAR
# --------------------------------------------------




with st.sidebar:

    st.title("⚙️ Settings")
    st.subheader("Knowledge Base")

    website_url = st.text_input(
        "Website URL (optional)",
        placeholder="https://example.com"
    )

    st.divider()

    st.subheader("Upload Documents")

    uploaded_files = st.file_uploader(
        "Choose PDF, JSON or TXT files",
        type=["pdf", "json", "txt"],
        accept_multiple_files=True
    )

    if uploaded_files:

        for uploaded_file in uploaded_files:
            st.write(f"📄 {uploaded_file.name}")

    st.divider()

    st.subheader("Ollama Models")

    embedding_model = st.text_input(
        "Embedding model",
        value="nomic-embed-text"
    )

    chat_model = st.text_input(
        "Chat model",
        value="llama3"
    )

    build_clicked = st.button(
        "Build RAG Pipeline",
        width="stretch",
        type="primary"
    )


# --------------------------------------------------
# 4. BUILD RAG PIPELINE
# --------------------------------------------------

if build_clicked:

    docs = []
    load_errors = []

    # Website Loading

    if website_url.strip():

        try:
            docs.extend(
                load_website_documents(website_url)
            )

        except Exception as exc:
            load_errors.append(f"Website: {exc}")

    # Uploaded Files Loading

    uploaded_docs, upload_errors = load_uploaded_documents(
        uploaded_files
    )

    docs.extend(uploaded_docs)
    load_errors.extend(upload_errors)

    for error in load_errors:
        st.sidebar.warning(error)

    if not docs:

        st.sidebar.error(
            "No readable documents were loaded."
        )

    else:

        try:

            with st.spinner("Building RAG Pipeline..."):

                chain, chunk_count, document_count = (
    build_rag_chain(
                        docs,
                        embedding_model=(
                            embedding_model.strip()
                            or "nomic-embed-text"
                        ),
                        chat_model=(
                            chat_model.strip()
                            or "gemma:2b"
                        )
                    )
                )

            st.session_state.rag_chain = chain
            st.session_state.chunk_count = chunk_count
            st.session_state.document_count = document_count

            st.sidebar.success(
                "RAG Pipeline Built Successfully!"
            )

        except Exception as exc:

            st.sidebar.error(
                f"Pipeline Error: {exc}"
            )


# --------------------------------------------------
# 5. KNOWLEDGE BASE STATUS
# --------------------------------------------------

with st.sidebar:

    st.divider()

    if st.session_state.rag_chain is not None:

        st.success("Knowledge Base Active")

        st.caption(
            f"Documents: {st.session_state.document_count}"
        )

        st.caption(
            f"Indexed Chunks: {st.session_state.chunk_count}"
        )

    else:

        st.warning("Knowledge Base Not Built")

    if st.button(
        "Clear Chat",
        width="stretch"
    ):

        st.session_state.messages = []
        st.rerun()

    st.caption(
        "Powered by LangChain · FAISS · Ollama"
    )


# --------------------------------------------------
# 6. MAIN CHAT UI
# --------------------------------------------------

bot_column, intro_column = st.columns([1, 5])

with bot_column:
    render_animated_bot()

with intro_column:
    st.title("Multi-Source RAG Chatbot")
    st.write(
        "Ask questions about website content "
        "and uploaded PDF, JSON or TXT files."
    )


# Display Previous Messages

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# --------------------------------------------------
# 7. USER QUESTION AND RESPONSE
# --------------------------------------------------

user_query = st.chat_input(
    "Ask a question about your knowledge base..."
)

if user_query:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_query
        }
    )

    with st.chat_message("user"):
        st.markdown(user_query)

    answer = ""

    with st.chat_message("assistant"):

        if st.session_state.rag_chain is None:

            answer = "Please build the RAG pipeline first."
            st.warning(answer)

        else:

            try:

                with st.spinner(
                    "Searching the knowledge base..."
                ):

                    response = (
                        st.session_state.rag_chain.invoke(
                            {"input": user_query}
                        )
                    )

                answer = response.get("answer") or (
                    "I could not generate an answer."
                )

                st.markdown(answer)

                # Retrieved Sources

                retrieved_docs = response.get("context") or []

                with st.expander("View Retrieved Sources"):

                    if not retrieved_docs:

                        st.write(
                            "No source documents were retrieved."
                        )

                    else:

                        for index, doc in enumerate(
                            retrieved_docs,
                            start=1
                        ):

                            st.markdown(
                                f"**Source {index}**"
                            )

                            st.caption(
                                f"Source: {doc.metadata.get('source', 'Unknown')}"
                            )

                            st.caption(
                                f"Type: {doc.metadata.get('file_type', 'Unknown')}"
                            )

                            if "page" in doc.metadata:

                                st.caption(
                                    f"PDF Page: {doc.metadata['page'] + 1}"
                                )

                            if "record" in doc.metadata:

                                st.caption(
                                    f"JSON Record: {doc.metadata['record']}"
                                )

                            st.write(
                                doc.page_content[:1000]
                            )

                            st.divider()

            except Exception as exc:

                answer = f"Error generating response: {exc}"
                st.error(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )
