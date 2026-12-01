from pypdf import PdfReader
import ollama


def extract_text(uploaded_file):
    """
    Extract all text from the uploaded PDF.
    """

    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text


def summarize(text):
    """
    Generate a summary using Llama.
    """

    prompt = f"""
You are an expert document summarizer.

Summarize the following document in simple bullet points.

Document:

{text}
"""

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


def ask_question(text, question):
    """
    Answer questions using ONLY the uploaded document.
    """

    prompt = f"""
You are an AI assistant.

ONLY answer using the document below.

If the answer is not present in the document, reply exactly:

"I couldn't find that information in the uploaded document."

Document:

{text}

Question:

{question}
"""

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]