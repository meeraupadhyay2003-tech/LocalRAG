
import ollama


def generate_embedding(text):
    """
    Generate an embedding for a text input using Ollama.
    """

    response = ollama.embed(
        model="nomic-embed-text",
        input=text
    )

    return response["embeddings"][0]
