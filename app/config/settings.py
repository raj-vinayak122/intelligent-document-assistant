
import os
from pathlib import Path

from dotenv import load_dotenv

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Load environment variables
load_dotenv(BASE_DIR / ".env")


class Settings:
    # Ollama
    OLLAMA_BASE_URL = os.getenv(
        "OLLAMA_BASE_URL", "http://localhost:11434"
    )

    # LLM
    LLM_MODEL = os.getenv("LLM_MODEL", "llama3.2:1b")
    LLM_TEMPERATURE = float(
        os.getenv("LLM_TEMPERATURE", "0")
    )

    # Embeddings
    EMBEDDING_MODEL = os.getenv(
        "EMBEDDING_MODEL", "nomic-embed-text"
    )

    # Milvus Lite
    MILVUS_DB_PATH = str(
        BASE_DIR / "data" / "vector_db" / "milvus.db"
    )
    MILVUS_COLLECTION_NAME = os.getenv(
        "MILVUS_COLLECTION_NAME", "document_collection"
    )


settings = Settings()
