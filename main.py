from retriever import (
    retrieve_context
)

from llm import (
    ask_llm
)

from prompts import (
    SYSTEM_PROMPT
)

def ask_rag(
    question,
    category=None
):

    results = retrieve_context(
        question,
        category
    )

    context = ""

    sources = []

    for item in results:

        context += (
            item["document"]
            + "\n\n"
        )

        sources.append(
            item["source"]
        )

    messages = [

        {
            "role": "system",
            "content":
            SYSTEM_PROMPT
        },

        {
            "role": "user",
            "content":
f"""
Context:

{context}

Question:

{question}
"""
        }
    ]

    response = ask_llm(
        messages
    )

    answer = (
        response
        .choices[0]
        .message
        .content
    )

    unique_sources = (
        list(set(sources))
    )

    answer += (
        "\n\nSources:\n"
    )

    for source in unique_sources:

        answer += f"- {source}\n"

    return answer


if __name__ == "__main__":

    print(
        "Production RAG Started"
    )

    while True:

        question = input(
            "\nQuestion: "
        )

        if question.lower() == "exit":
            break

        answer = ask_rag(
            question
        )

        print(
            "\nAnswer:\n"
        )

        print(answer)