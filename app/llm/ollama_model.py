from langchain_openai import ChatOpenAI
from app.config.settings import settings


def get_llm():
    return ChatOpenAI(
        model=settings.LLM_MODEL,
        base_url=settings.DOCKER_MODEL_RUNNER_BASE_URL,
        api_key="not-needed",
        temperature=settings.LLM_TEMPERATURE,
    )
