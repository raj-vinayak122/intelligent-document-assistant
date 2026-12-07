
from app.retriever.document_retriever import get_retriever
from app.llm.ollama_model import get_llm
from app.llm.prompt_template import get_prompt


def ask_question(question: str):
    retriever = get_retriever()

    documents = retriever.invoke(question)

    if not documents:
        return {
            "answer": "No relevant information found in the uploaded documents.",
            "sources": [],
        }

    context = "\n\n".join(
        f"Source: {doc.metadata.get('source', 'Unknown')}\n"
        f"Content: {doc.page_content}"
        for doc in documents
    )

    prompt = get_prompt()

    formatted_prompt = prompt.invoke({
        "context": context,
        "question": question,
    })

    response = get_llm().invoke(formatted_prompt)

    return {
        "answer": response.content,
        "sources": documents,
    }
