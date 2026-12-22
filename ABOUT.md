# LocalRAG — Local PDF Question Answering System

## Overview

LocalRAG is a locally running Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask questions about their contents.

It retrieves relevant information from uploaded documents and uses a locally hosted Large Language Model (LLM) to generate context-aware answers.

The application runs locally using Ollama, Streamlit and ChromaDB, without requiring external LLM API keys.

## Features

- Upload and process multiple PDF documents.
- Extract text while preserving page numbers.
- Split documents into smaller overlapping chunks.
- Generate embeddings using Ollama.
- Store embeddings and document chunks in ChromaDB.
- Retrieve relevant chunks using semantic search.
- Generate answers using a locally hosted LLM.
- Display source filenames and page references.
- Maintain chat history during the session.
- Store query history and response times in SQLite.
- Handle empty databases and document-processing errors.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | User interface |
| PyPDF | PDF text extraction |
| Ollama | Local LLM and embedding generation |
| Llama 3.2 (3B) | Answer generation |
| Nomic Embed Text | Text embeddings |
| ChromaDB | Vector storage and semantic retrieval |
| SQLite | Query logging |

## Architecture

The application follows a Retrieval-Augmented Generation pipeline.

### 1. Document Ingestion

When a PDF is uploaded:

1. Extract text page by page using PyPDF.
2. Split extracted text into smaller chunks.
3. Preserve source filename and page number as metadata.
4. Generate embeddings using Nomic Embed Text.
5. Store chunks, embeddings and metadata in ChromaDB.

### 2. Retrieval

When a user asks a question:

1. Convert the question into an embedding.
2. Search ChromaDB for the most relevant document chunks.
3. Retrieve the top matching chunks.

### 3. Answer Generation

1. Combine retrieved chunks into context.
2. Construct a prompt containing the context and user question.
3. Send the prompt to the locally hosted Llama 3.2 model through Ollama.
4. Generate an answer grounded in the retrieved context.
5. Return the answer along with source references.

### 4. Monitoring

The application records:
- User questions
- Generated answers
- Retrieved source information
- Timestamps
- Response times

These records are stored locally using SQLite.

## Project Structure

```text
LocalRAG/
│
├── app.py
├── requirements.txt
├── README.md
│
├── ingestion/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── chunking.py
│   └── pipeline.py
│
├── embeddings/
│   ├── __init__.py
│   └── embedding_model.py
│
├── retrieval/
│   ├── __init__.py
│   └── vector_store.py
│
├── generation/
│   ├── __init__.py
│   └── rag_chain.py
│
├── monitoring/
│   ├── __init__.py
│   └── logger.py
│
├── data/
├── chroma_db/
└── localrag_logs.db
```

## Setup and Installation

### Prerequisites

- Python 3.14+
- Ollama installed
- Required Ollama models downloaded

Pull the models:

```bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

### Install dependencies

Activate your virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

### Run the application

```bash
streamlit run app.py
```

The application will open in your local browser.

## Limitations

- Supports text-based PDFs; scanned PDFs requiring OCR are not currently supported.
- Uses locally hosted models, so performance depends on available hardware.
- Answer quality depends on document quality, chunking and retrieval relevance.
- The current implementation retrieves a limited number of relevant chunks per query.

## Future Improvements

- Add OCR support for scanned PDFs.
- Improve retrieval using reranking.
- Add document-level evaluation and retrieval metrics.
- Implement conversation-aware retrieval.
- Add support for additional document formats.
- Improve monitoring and performance evaluation.

## Project Goal

The goal of LocalRAG is to demonstrate the practical implementation of a complete local RAG pipeline, covering document ingestion, embedding generation, vector storage, semantic retrieval, LLM-based generation and basic monitoring.
