
from langchain_milvus import Milvus

from app.config.settings import settings
from app.embeddings.embedding_model import get_embedding_model


def get_retriever():
    vector_store = Milvus(
        embedding_function=get_embedding_model(),
        collection_name=settings.MILVUS_COLLECTION_NAME,
        connection_args={
            "uri": settings.MILVUS_DB_PATH
        },
    )

    return vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 5},
    )
