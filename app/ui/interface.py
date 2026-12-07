
import streamlit as st

from app.ingestion.document_loader import load_uploaded_file
from app.ingestion.text_splitter import split_documents
from app.vectorstore.milvus_store import create_vector_store
from app.chain.rag_chain import ask_question

st.set_page_config(
    page_title="Intelligent Document Assistant",
    page_icon="📄",
    layout="wide",
)

st.title("📄 Intelligent Document Assistant")
st.write("Upload documents and chat with your documents using AI.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Document upload
st.sidebar.header("Upload Documents")

uploaded_files = st.sidebar.file_uploader(
    "Choose PDF or TXT files",
    type=["pdf", "txt"],
    accept_multiple_files=True,
)

if st.sidebar.button("Process Documents"):
    if uploaded_files:
        all_documents = []

        with st.spinner("Extracting documents..."):
            for file in uploaded_files:
                all_documents.extend(load_uploaded_file(file))

        chunks = split_documents(all_documents)

        if chunks:
            with st.spinner("Storing documents in Milvus..."):
                create_vector_store(chunks)

            st.sidebar.success(
                f"{len(chunks)} chunks stored successfully!"
            )
        else:
            st.sidebar.warning("No readable text found.")
    else:
        st.sidebar.warning("Please upload a document first.")

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
question = st.chat_input("Ask something about your documents...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question,
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = ask_question(question)

            answer = result["answer"]
            st.markdown(answer)

            st.markdown("**Sources:**")

            sources = set(
                document.metadata.get("source", "Unknown")
                for document in result["sources"]
            )

            for source in sources:
                st.write(f"- {source}")

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
    })
