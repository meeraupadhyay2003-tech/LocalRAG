
import ollama

from retrieval.vector_store import search_chunks


def generate_answer(question):
    """Retrieve relevant chunks and generate an answer."""

    if not question.strip():
        raise ValueError("Please enter a question.")

    retrieved_chunks = search_chunks(question, top_k=3)

    if not retrieved_chunks:
        return {
            "answer": "No relevant information found in your documents.",
            "sources": []
        }

    context = ""

    for chunk in retrieved_chunks:
        source = chunk["metadata"]["source"]
        page = chunk["metadata"]["page"]

        context += (
            f"\nSource: {source}, Page: {page}\n"
            f"{chunk['text']}\n"
        )

    prompt = f"""
Answer using ONLY the provided document context.
If the answer is not present, say you cannot find it.
Include relevant source filenames and page numbers.

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[{"role": "user", "content": prompt}]
    )

    sources = [
        {
            "source": chunk["metadata"]["source"],
            "page": chunk["metadata"]["page"]
        }
        for chunk in retrieved_chunks
    ]

    return {
        "answer": response["message"]["content"],
        "sources": sources
    }
