
from app.chain.rag_chain import ask_question


def main():
    question = "What is RAG?"

    print("Question:", question)
    print("\nGenerating answer...\n")

    result = ask_question(question)

    print("AI Answer:")
    print(result["answer"])

    print("\nSources:")

    for document in result["sources"]:
        print("-", document.metadata.get("source"))


if __name__ == "__main__":
    main()
