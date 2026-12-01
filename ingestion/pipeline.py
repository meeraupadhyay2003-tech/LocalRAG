
from pathlib import Path

from ingestion.document_loader import extract_pages
from ingestion.chunking import chunk_pages
from retrieval.vector_store import store_chunks, delete_document


def ingest_pdf(uploaded_file):
    """Extract, chunk, embed and store a PDF."""

    source_name = getattr(
        uploaded_file,
        "name",
        "uploaded_document.pdf"
    )

    try:
        pages = extract_pages(uploaded_file)

        if not pages:
            raise ValueError(
                "No readable text found in this PDF."
            )

        chunks = chunk_pages(pages, source_name)

        if not chunks:
            raise ValueError("No text chunks were generated.")

        delete_document(source_name)
        store_chunks(chunks)

        return len(chunks)

    except Exception as error:
        raise RuntimeError(
            f"Could not process {source_name}: {error}"
        ) from error
