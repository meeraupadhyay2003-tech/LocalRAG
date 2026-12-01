
import chromadb

from embeddings.embedding_model import generate_embedding


# --------------------------------------------------
# CHROMADB INITIALIZATION
# --------------------------------------------------

# Persistent database stored locally
client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="documents"
)


# --------------------------------------------------
# STORE DOCUMENT CHUNKS
# --------------------------------------------------

def store_chunks(chunks):
    """
    Store document chunks and their embeddings in ChromaDB.
    """

    if not chunks:
        return

    embeddings = [
        generate_embedding(chunk["text"])
        for chunk in chunks
    ]

    collection.upsert(
        ids=[chunk["id"] for chunk in chunks],
        documents=[chunk["text"] for chunk in chunks],
        metadatas=[chunk["metadata"] for chunk in chunks],
        embeddings=embeddings
    )


# --------------------------------------------------
# SEARCH DOCUMENT CHUNKS
# --------------------------------------------------

def search_chunks(query, top_k=3):
    """
    Search for the most relevant document chunks.
    """

    total_chunks = collection.count()

    # Handle an empty database
    if total_chunks == 0:
        return []

    query_embedding = generate_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, total_chunks)
    )

    retrieved_chunks = []

    if results["documents"] and results["documents"][0]:

        for i, document in enumerate(results["documents"][0]):

            retrieved_chunks.append({
                "text": document,
                "metadata": results["metadatas"][0][i],
                "distance": results["distances"][0][i]
            })

    return retrieved_chunks


# --------------------------------------------------
# DELETE A DOCUMENT
# --------------------------------------------------

def delete_document(source_name):
    """
    Delete all stored chunks belonging to a document.
    """

    collection.delete(
        where={"source": source_name}
    )


# --------------------------------------------------
# LIST STORED DOCUMENTS
# --------------------------------------------------

def list_documents():
    """
    Return the names of all stored documents.
    """

    results = collection.get(
        include=["metadatas"]
    )

    documents = set()

    for metadata in results["metadatas"]:

        if metadata and "source" in metadata:
            documents.add(metadata["source"])

    return sorted(documents)



