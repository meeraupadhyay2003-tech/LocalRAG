
from ingestion.pipeline import ingest_pdf
from retrieval.vector_store import search_chunks

# Change this to the location of your test PDF
pdf_path = "data/Introduction_to_Artificial_Intelligence.pdf"
# Ingest the PDF
with open(pdf_path, "rb") as pdf:
    count = ingest_pdf(pdf)

print(f"\nSuccessfully stored {count} chunks!")

# Test semantic retrieval
question = "What are the advantages of artificial intelligence?"

results = search_chunks(question, top_k=3)

print("\nRetrieved results:\n")

for result in results:
    print("Source:", result["metadata"])
    print("Text:", result["text"][:300])
    print("-" * 50)
