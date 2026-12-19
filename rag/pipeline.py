from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_community.vectorstores import FAISS
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from rag.prompts import get_rag_prompt


def build_rag_chain(
    documents,
    embedding_model="nomic-embed-text",
    chat_model="llama 3",
):
    """Build a retrieval chain and return it with corpus statistics."""
    if not documents:
        raise ValueError("At least one document is required.")

    readable_documents = [
        document
        for document in documents
        if getattr(document, "page_content", "").strip()
    ]
    if not readable_documents:
        raise ValueError("The supplied documents contain no readable text.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )
    splits = splitter.split_documents(readable_documents)
    if not splits:
        raise ValueError("No text chunks could be created.")

    embeddings = OllamaEmbeddings(model=embedding_model)
    vectorstore = FAISS.from_documents(splits, embeddings)
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    llm = ChatOllama(model=chat_model, temperature=0)
    document_chain = create_stuff_documents_chain(
        llm=llm,
        prompt=get_rag_prompt(),
    )
    retrieval_chain = create_retrieval_chain(
        retriever=retriever,
        combine_docs_chain=document_chain,
    )

    return retrieval_chain, len(splits), len(readable_documents)
