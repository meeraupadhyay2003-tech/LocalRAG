
from pypdf import PdfReader


def extract_pages(uploaded_file):
    """
    Extract text from a PDF, keeping its page numbers.
    """

    reader = PdfReader(uploaded_file)

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            pages.append({
                "page_number": page_number,
                "text": text
            })

    return pages
