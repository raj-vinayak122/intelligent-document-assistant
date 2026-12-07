# intelligent-document-assistant
Local AI-powered document assistant using RAG, LangChain, Ollama, and Milvus.
# 📄 Intelligent Document Assistant

A local AI-powered document assistant that allows users to upload PDF and TXT files and ask questions about their content using **Retrieval-Augmented Generation (RAG)**.

The application uses LangChain, Ollama, Milvus Lite, and Streamlit to provide a document question-answering experience without depending on external LLM APIs.

## 🚀 Project Overview

The Intelligent Document Assistant enables users to:

- Upload multiple PDF and TXT documents through a web interface.
- Extract text from uploaded documents.
- Split extracted text into smaller chunks.
- Generate vector embeddings for document chunks.
- Store embeddings in a local Milvus vector database.
- Retrieve relevant document content based on user questions.
- Generate answers using a locally running LLM.
- View source document names associated with retrieved content.

## 🛠️ Technology Stack

| Technology | Purpose | Why We Used It |
|---|---|---|
| Python 3.12 | Backend development | Simple and widely used in AI/ML development |
| LangChain | RAG orchestration | Connects document loading, splitting, embeddings, retrieval, and LLMs |
| Ollama | Local model runtime | Runs AI models locally without external API calls |
| Llama 3.2 1B | Language model | Generates answers using retrieved document context |
| Nomic Embed Text | Embedding model | Converts document text into numerical vectors |
| Milvus Lite | Vector database | Stores and searches document embeddings locally |
| Streamlit | Frontend | Quickly builds an interactive Python-based web interface |
| PyPDF | PDF extraction | Extracts text from PDF documents |
| python-dotenv | Configuration | Loads environment variables from `.env` |
| uv | Dependency management | Creates the virtual environment and manages Python packages |

## 🏗️ Project Architecture

```text
intelligent-document-assistant/
│
├── app/
│   ├── config/
│   │   └── settings.py
│   │
│   ├── ingestion/
│   │   ├── document_loader.py
│   │   └── text_splitter.py
│   │
│   ├── embeddings/
│   │   └── embedding_model.py
│   │
│   ├── vectorstore/
│   │   └── milvus_store.py
│   │
│   ├── retriever/
│   │   └── document_retriever.py
│   │
│   ├── llm/
│   │   ├── ollama_model.py
│   │   └── prompt_template.py
│   │
│   ├── chain/
│   │   └── rag_chain.py
│   │
│   ├── ui/
│   │   └── interface.py
│   │
│   └── main.py
│
├── data/
│   ├── documents/
│   └── vector_db/
│
├── tests/
│
├── .env
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

## 🧠 How It Works: RAG Pipeline

The application follows a Retrieval-Augmented Generation architecture.

### 1. Document Upload

Users upload one or multiple PDF or TXT files using the Streamlit interface.

**Implementation:** `app/ui/interface.py`

### 2. Document Loading

The uploaded documents are processed to extract their text.

- PDF files are processed using PyPDF.
- TXT files are decoded using UTF-8.
- Source filename and page number are stored as metadata.

**Implementation:** `app/ingestion/document_loader.py`

### 3. Text Splitting

Extracted text is divided into smaller chunks using LangChain's `RecursiveCharacterTextSplitter`.

Current configuration:

- Chunk size: 500 characters
- Chunk overlap: 50 characters

**Why?**

Large documents can exceed the context window of language models. Splitting helps retrieve smaller, more relevant sections.

**Implementation:** `app/ingestion/text_splitter.py`

### 4. Generate Embeddings

Each text chunk is converted into a numerical vector using the `nomic-embed-text` model through Ollama.

**Why embeddings?**

Embeddings represent the semantic meaning of text. They allow the application to find relevant content based on meaning rather than only exact keyword matches.

**Implementation:** `app/embeddings/embedding_model.py`

### 5. Store Vectors in Milvus Lite

The generated embeddings and corresponding document chunks are stored in a local Milvus Lite database.

Database location:

```text
data/vector_db/milvus.db
```

**Why Milvus Lite?**

- Local vector storage.
- Semantic similarity search.
- No separate Milvus server required for this setup.
- Suitable for learning and small local applications.

**Implementation:** `app/vectorstore/milvus_store.py`

### 6. Retrieve Relevant Documents

When a user asks a question:

1. The question is converted into an embedding.
2. Milvus searches for semantically similar document chunks.
3. The top 5 relevant chunks are retrieved.
4. The retrieved content is passed to the LLM as context.

**Implementation:** `app/retriever/document_retriever.py`

### 7. Generate the Answer

The retrieved context and user question are combined using a LangChain prompt template.

The prompt instructs the LLM to answer using the provided document context and avoid inventing missing information.

The locally running Llama 3.2 1B model generates the response through Ollama.

**Implementation:**
- `app/llm/ollama_model.py`
- `app/llm/prompt_template.py`

### 8. Display Results

The generated answer is displayed in the Streamlit chat interface along with the source document names.

**Implementation:** `app/ui/interface.py`

## 🔄 End-to-End Workflow

```text
User Uploads Documents
          |
          v
    Document Loader
          |
          v
     Text Extraction
          |
          v
      Text Splitting
          |
          v
   Generate Embeddings
          |
          v
     Milvus Lite DB
          |
          |
    User Asks Question
          |
          v
  Question Embedding
          |
          v
   Similarity Search
          |
          v
 Retrieve Top 5 Chunks
          |
          v
   Prompt Construction
          |
          v
    Ollama LLM
          |
          v
    Generate Answer
          |
          v
   Streamlit Interface
```

## ⚙️ Installation and Setup

### Prerequisites

Install the following:

- Python 3.12
- Git
- Ollama
- uv

### Step 1: Clone the Repository

```bash
git clone https://github.com/raj-vinayak122/intelligent-document-assistant.git

cd intelligent-document-assistant
```

### Step 2: Install Dependencies

```bash
uv sync
```

This creates the project virtual environment and installs the dependencies defined in `pyproject.toml` and `uv.lock`.

### Step 3: Install Ollama Models

Download Ollama models:

```bash
ollama pull llama3.2:1b
```

```bash
ollama pull nomic-embed-text
```

The models serve two different purposes:

- `llama3.2:1b` — Answer generation.
- `nomic-embed-text` — Text embedding generation.

### Step 4: Configure Environment Variables

Create a `.env` file in the project root:

```env
OLLAMA_BASE_URL=http://localhost:11434

LLM_MODEL=llama3.2:1b
LLM_TEMPERATURE=0

EMBEDDING_MODEL=nomic-embed-text

MILVUS_DB_PATH=./data/vector_db/milvus.db
MILVUS_COLLECTION_NAME=document_collection
```

### Step 5: Start Ollama

Make sure Ollama is running locally.

```bash
ollama serve
```

If Ollama is already running as a background application, you do not need to start it again.

### Step 6: Run the Application

```bash
uv run python -m streamlit run app/ui/interface.py
```

Streamlit will start the application and provide a local URL, usually:

```text
http://localhost:8501
```

Open the URL in your browser.

## 💬 How to Use

1. Open the application.
2. Select one or multiple PDF or TXT files from the sidebar.
3. Click **Process Documents**.
4. Wait for document extraction, splitting, embedding generation, and vector storage.
5. Enter a question in the chat interface.
6. View the generated answer and source documents.

Example questions:

- What is this document about?
- Summarize the uploaded document.
- What skills are mentioned in the resume?
- Explain the main concepts discussed in the document.
- Find information about a particular topic.

## 🔐 Privacy and Local Execution

This project is designed to run locally.

- Ollama runs the language and embedding models locally.
- Milvus Lite stores vectors locally.
- Documents are processed by the local application.
- No external LLM API key is required.

**Note:** Local execution does not automatically guarantee complete data security. Uploaded documents and local database files should still be protected.

## ⚠️ Current Limitations

This is an initial working implementation of a RAG-based document assistant.

Known limitations:

- Retrieval currently uses a shared Milvus collection for uploaded documents.
- Repeated uploads can create duplicate entries.
- Document-level filtering and isolation are not implemented.
- Answer quality depends on the selected language model and retrieved context.
- Scanned PDFs requiring OCR are not currently supported.
- Advanced chat memory and conversation-aware retrieval are not implemented.

## 🔮 Future Enhancements

Potential improvements for upcoming versions:

- Document-level filtering and isolation.
- Duplicate document detection.
- Better retrieval using hybrid search.
- Reranking retrieved chunks.
- Support for DOCX and additional document formats.
- OCR support for scanned PDFs.
- Streaming LLM responses.
- Improved conversational memory.
- Document deletion and management.
- Automated evaluation of RAG response quality.
- FastAPI backend integration.
- Android application integration.

## 🎯 Learning Outcomes

Through this project, the following concepts were implemented and explored:

- Understanding Retrieval-Augmented Generation (RAG).
- Document ingestion and text extraction.
- Recursive text splitting.
- Semantic embeddings.
- Vector database integration.
- Similarity-based retrieval.
- Local LLM inference using Ollama.
- Prompt engineering.
- LangChain RAG pipeline development.
- Streamlit-based AI application development.
- Python dependency and environment management using uv.

## 👨‍💻 Author

**Rajneesh Vinayak**

Android Developer | Java | Kotlin | Python | Generative AI | RAG

---

⭐ If you find this project useful, consider giving it a star!