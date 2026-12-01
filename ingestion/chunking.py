
def split_text(text, chunk_size=1000, overlap=150):
    """
    Split text into smaller chunks with overlapping content.
    """

    text = text.strip()

    if not text:
        return []

    chunks = []
    start = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))

        # Try to end at a word boundary
        if end < len(text):
            boundary = text.rfind(" ", start, end)
            if boundary > start:
                end = boundary

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = max(end - overlap, start + 1)

    return chunks


def chunk_pages(pages, source_name):
    """
    Split extracted pages into chunks and preserve metadata.
    """

    all_chunks = []

    for page in pages:
        page_chunks = split_text(page["text"])

        for index, chunk in enumerate(page_chunks):
            all_chunks.append({
                "id": f"{source_name}_p{page['page_number']}_c{index}",
                "text": chunk,
                "metadata": {
                    "source": source_name,
                    "page": page["page_number"],
                    "chunk_index": index
                }
            })

    return all_chunks
