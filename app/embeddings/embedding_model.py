from app.config.settings import settings
from langchain_openai import OpenAIEmbeddings


def get_embedding_model():
    return OpenAIEmbeddings(
        model=settings.EMBEDDING_MODEL,
        base_url=settings.DOCKER_MODEL_RUNNER_BASE_URL,
        api_key="not-needed",
        check_embedding_ctx_length=False
    )
