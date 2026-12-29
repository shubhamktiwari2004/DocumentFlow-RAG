# DocumentFlow – Query Pipeline

## 1. Overview

The Query Pipeline allows users to ask natural-language questions about uploaded documents and receive context-aware answers using Retrieval-Augmented Generation (RAG).

It connects the uploaded document data stored in ChromaDB with the Gemini LLM.

## 2. Query Workflow

```text
User Question
     |
     v
Query Validation
     |
     v
Query Embedding
     |
     v
ChromaDB Semantic Retrieval
     |
     v
Relevant Document Chunks
     |
     v
Context Preparation
     |
     v
Gemini Answer Generation
     |
     v
Final API Response
```

## 3. Connection with Document Ingestion

The Document Ingestion Pipeline extracts, cleans, chunks and embeds uploaded PDF and DOCX documents.

The resulting chunks, embeddings and metadata are stored in the persistent ChromaDB collection named `documentflow`.

The Query Pipeline uses this stored information to retrieve relevant content.

Both pipelines use the same embedding model: `BAAI/bge-base-en-v1.5`.

## 4. Query Capabilities

DocumentFlow supports:

- Natural-language questions.
- Query embedding generation using FastEmbed.
- Semantic similarity search using ChromaDB.
- Document-specific retrieval using `document_id`.
- Global retrieval across uploaded documents when `document_id` is omitted.
- Context-based answer generation using Google Gemini.
- Returning retrieved chunks, metadata and distances with the generated answer.

## 5. Technologies

| Technology | Responsibility |
|---|---|
| FastAPI | Query API |
| Pydantic | Request and response validation |
| FastEmbed | Query embedding generation |
| BAAI/bge-base-en-v1.5 | Embedding model |
| ChromaDB | Semantic retrieval |
| Google Gemini | Answer generation |

## 6. API Endpoint

`POST /query`

The endpoint accepts a question and an optional document identifier.

## 7. Final Response

The query API returns:

- `question`
- `document_id`
- `answer`
- `total_results`
- `results` containing retrieved text, metadata and distance.

## 8. Implementation Status

The Query Pipeline is integrated with the Document Ingestion Pipeline and Gemini LLM.

The complete query workflow is implemented.
