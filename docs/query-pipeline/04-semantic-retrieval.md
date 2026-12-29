# Phase 4 – Semantic Retrieval and Answer Generation

## 1. Overview

This phase retrieves relevant document chunks from ChromaDB and passes their content to the Gemini LLM to generate a context-aware answer.

## 2. Retrieval Workflow

```text
 User Question
       |
       v
 Query Embedding
       |
       v
 ChromaDB Collection
       |
       v
 Semantic Similarity Search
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

## 3. Vector Database

DocumentFlow uses the persistent ChromaDB collection:

- **Collection:** `documentflow`
- **Embedding Model:** `BAAI/bge-base-en-v1.5`
- **Dimensions:** 768
- **Distance Metric:** Cosine

The collection stores document chunks, embeddings and associated metadata.

## 4. Retrieval Scope

DocumentFlow supports two retrieval modes:

- **Document-Specific Retrieval:** Uses `document_id` to retrieve chunks belonging to a selected upload.
- **Global Retrieval:** Searches across uploaded documents when `document_id` is omitted.

ChromaDB returns the retrieved text, metadata and similarity distances.

## 5. LLM Integration

The retrieved chunks are prepared as context and passed with the original question to `llm_service.py`.

Google Gemini generates an answer using the supplied document context.

## 6. Query API Response

The final API response contains:

- `question` – Original user question.
- `document_id` – Selected document ID, if supplied.
- `answer` – Gemini-generated answer.
- `total_results` – Number of retrieved chunks.
- `results` – Retrieved text, metadata and distance.

## 7. Service Organization

```text
app/
└── services/
    ├── embedding_service.py
    ├── vector_store.py
    └── llm_service.py
```

| Service | Responsibility |
|---|---|
| `embedding_service.py` | Generates embeddings |
| `vector_store.py` | Handles ChromaDB operations |
| `llm_service.py` | Generates answers using Gemini |

## 8. Implementation Status

| Component | Status |
|---|---|
| Persistent ChromaDB collection | Implemented |
| Document chunk storage | Implemented |
| Query embedding generation | Implemented |
| Semantic retrieval | Implemented |
| Document-specific retrieval | Implemented |
| Global retrieval | Implemented |
| Context preparation | Implemented |
| Gemini integration | Implemented |
| Complete query API response | Implemented |
