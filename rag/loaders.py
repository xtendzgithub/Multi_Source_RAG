import json
import os
import tempfile
from urllib.parse import urlparse

from langchain_community.document_loaders import PyPDFLoader, WebBaseLoader
from langchain_core.documents import Document

os.environ.setdefault("USER_AGENT", "MultiSourceRAGChatbot/1.0")


def load_json_documents(uploaded_file):
    """Convert an uploaded JSON file into LangChain Document objects."""
    try:
        raw_text = uploaded_file.getvalue().decode("utf-8-sig")
        data = json.loads(raw_text)
    except UnicodeDecodeError as exc:
        raise ValueError("JSON file could not be decoded as UTF-8.") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON: {exc}") from exc

    records = data if isinstance(data, list) else [data]
    documents = []

    for index, record in enumerate(records, start=1):
        page_content = (
            record
            if isinstance(record, str)
            else json.dumps(record, ensure_ascii=False, indent=2)
        )
        if page_content.strip():
            documents.append(
                Document(
                    page_content=page_content,
                    metadata={
                        "source": uploaded_file.name,
                        "file_type": "JSON",
                        "record": index,
                    },
                )
            )

    if not documents:
        raise ValueError("JSON file contains no readable records.")

    return documents


def load_uploaded_documents(uploaded_files):
    """Load PDF, JSON and TXT uploads. Return (documents, errors)."""
    all_documents = []
    errors = []

    for uploaded_file in uploaded_files or []:
        file_name = getattr(uploaded_file, "name", "Unknown file")
        extension = os.path.splitext(file_name)[1].lower()

        try:
            if extension == ".pdf":
                temp_path = None
                try:
                    with tempfile.NamedTemporaryFile(
                        mode="wb", suffix=".pdf", delete=False
                    ) as temp_file:
                        temp_file.write(uploaded_file.getvalue())
                        temp_path = temp_file.name

                    pdf_documents = PyPDFLoader(temp_path).load()
                    for document in pdf_documents:
                        document.metadata["source"] = file_name
                        document.metadata["file_type"] = "PDF"
                    all_documents.extend(pdf_documents)
                finally:
                    if temp_path and os.path.exists(temp_path):
                        os.unlink(temp_path)

            elif extension == ".json":
                all_documents.extend(load_json_documents(uploaded_file))

            elif extension == ".txt":
                try:
                    text = uploaded_file.getvalue().decode("utf-8-sig")
                except UnicodeDecodeError as exc:
                    raise ValueError(
                        "TXT file could not be decoded as UTF-8."
                    ) from exc

                if text.strip():
                    all_documents.append(
                        Document(
                            page_content=text,
                            metadata={
                                "source": file_name,
                                "file_type": "TXT",
                            },
                        )
                    )
                else:
                    errors.append(f"{file_name}: file is empty.")

            else:
                errors.append(f"{file_name}: unsupported file type.")

        except Exception as exc:
            errors.append(f"{file_name}: {exc}")

    return all_documents, errors


def load_website_documents(url):
    """Load and tag documents from an HTTP or HTTPS website."""
    cleaned_url = url.strip()
    parsed = urlparse(cleaned_url)

    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError("Enter a valid HTTP or HTTPS URL.")

    documents = WebBaseLoader(cleaned_url).load()
    for document in documents:
        document.metadata["source"] = cleaned_url
        document.metadata["file_type"] = "Website"

    if not documents:
        raise ValueError("No readable content found at the supplied URL.")

    return documents
