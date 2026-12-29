# Phase 4 – Semantic Retrieval

## 1. Overview

This phase retrieves relevant chunks from ChromaDB and uses the Gemini LLM to generate an answer based on the uploaded document.

## 2. Retrieval Workflow

```text
User Question + document_id
          |
          v
   Query Validation
          |
          v
  Query Embedding
          |
          v
  ChromaDB Retrieval
          |
          v
 Relevant Chunk Retrieval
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

DocumentFlow uses the existing persistent ChromaDB collection:

- **Collection:** `documentflow`
- **Embedding Model:** `BAAI/bge-base-en-v1.5`
- **Dimensions:** 768
- **Distance Metric:** Cosine

Each stored chunk contains its text, embedding, and associated metadata, including its `document_id` and section information.

## 4. Document-Specific Retrieval

The query pipeline uses the supplied `document_id` to retrieve chunks belonging only to the selected uploaded document.

ChromaDB returns the relevant chunk text, associated metadata, and similarity distances.

Lower cosine distance indicates greater similarity.

## 5. LLM Integration

The retrieved chunks are prepared as context and passed along with the original question to `llm_service.py`.

The service uses Google's Gemini model to generate an answer based on the provided document context.

## 6. Query API Response

The final API response contains:

- `question` – Original user question.
- `document_id` – Selected document identifier.
- `answer` – Gemini-generated answer.
- `total_results` – Number of retrieved chunks.
- `results` – Retrieved chunk text, metadata, and distance.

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
| `vector_store.py` | Manages ChromaDB operations |
| `llm_service.py` | Generates answers using Gemini |

## 8. Implementation Status

| Component | Status |
|---|---|
| Persistent ChromaDB collection | Implemented |
| Document chunk storage | Implemented |
| Document ID metadata | Implemented |
| Cosine distance configuration | Implemented |
| Query embedding generation | Implemented |
| Semantic retrieval | Implemented |
| Document-specific retrieval | Implemented |
| Retrieved context preparation | Implemented |
| Gemini LLM integration | Implemented |
| Complete query API response | Implemented |

## 9. Next Phase

**Phase 5 – Context Preparation and Optimization**

Further improvements to retrieved context organization and preparation for LLM answer generation.
