from langchain_core.prompts import ChatPromptTemplate


def get_rag_prompt():
    """Return the system prompt used by the RAG answer chain."""
    return ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a helpful assistant. Answer the user's question using only "
                "the provided context. If the context does not contain enough "
                "information, say that you do not have enough information.",
            ),
            ("human", "Context:\n{context}\n\nQuestion:\n{input}"),
        ]
    )
