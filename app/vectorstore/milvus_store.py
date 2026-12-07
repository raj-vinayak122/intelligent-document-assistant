
from pathlib import Path

from langchain_milvus import Milvus

from app.config.settings import settings
from app.embeddings.embedding_model import get_embedding_model


def create_vector_store(documents):
    # Ensure the database directory exists
    db_path = Path(settings.MILVUS_DB_PATH)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    embeddings = get_embedding_model()

    vector_store = Milvus.from_documents(
        documents=documents,
        embedding=embeddings,
        collection_name=settings.MILVUS_COLLECTION_NAME,
        connection_args={
            "uri": settings.MILVUS_DB_PATH
        },
        drop_old=False,
    )

    return vector_store
