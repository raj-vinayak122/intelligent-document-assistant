
from io import BytesIO

from pypdf import PdfReader
from langchain_core.documents import Document


def load_uploaded_file(uploaded_file) -> list[Document]:
    documents = []
    file_name = uploaded_file.name
    file_content = uploaded_file.getvalue()

    if file_name.lower().endswith(".pdf"):
        reader = PdfReader(BytesIO(file_content))

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if text.strip():
                documents.append(
                    Document(
                        page_content=text,
                        metadata={
                            "source": file_name,
                            "page": page_number,
                        },
                    )
                )

    elif file_name.lower().endswith(".txt"):
        text = file_content.decode("utf-8")

        if text.strip():
            documents.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": file_name,
                        "page": 1,
                    },
                )
            )

    return documents
