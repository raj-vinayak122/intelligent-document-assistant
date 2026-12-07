
from langchain_ollama import OllamaEmbeddings

from app.config.settings import settings


def get_embedding_model():
    return OllamaEmbeddings(
        model=settings.EMBEDDING_MODEL,
        base_url=settings.OLLAMA_BASE_URL,
    )
