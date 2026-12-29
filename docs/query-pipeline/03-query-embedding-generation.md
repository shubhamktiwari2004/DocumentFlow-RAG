# Phase 3 – Query Embedding Generation

## 1. Overview

Query Embedding Generation is responsible for converting a validated user question into a numerical vector representation.

After the query request passes validation and the selected document is confirmed to contain searchable chunks, the question is passed to the embedding service.

DocumentFlow uses the same embedding model for document chunks and user queries to ensure compatibility during semantic retrieval.

---

## 2. Objective

- Convert natural-language questions into vector embeddings.
- Reuse the existing embedding model from the ingestion pipeline.
- Generate 768-dimensional query vectors.
- Maintain compatibility between document and query embeddings.
- Prepare query vectors for document-specific semantic retrieval.

---

## 3. Embedding Model

DocumentFlow uses:

```text
BAAI/bge-base-en-v1.5
```

The model is integrated through FastEmbed and runs locally.

| Property | Value |
|---|---|
| Model | BAAI/bge-base-en-v1.5 |
| Provider | BAAI |
| Integration | FastEmbed |
| Dimensions | 768 |
| Execution | Local |
| Input | User question |
| Output | Numerical vector |

The model is already used by the Document Ingestion Pipeline to generate embeddings for document chunks.

The Query Pipeline reuses the same model rather than introducing a separate embedding model.

---

## 4. Query Embedding Workflow

```text
       Validated Query
              |
              v
       Extract Question
              |
              v
       Embedding Service
              |
              v
    BAAI/bge-base-en-v1.5
              |
              v
     768-Dimensional Vector
              |
              v
      Semantic Retrieval
```

The `document_id` is retained throughout the query workflow. It is not embedded as part of the question.

It will be used separately during ChromaDB retrieval to filter results belonging to the selected document.

---

## 5. Embedding Generation Process

The embedding generation process follows these steps:

1. Receive the validated query.
2. Extract the question text.
3. Pass the question to the existing FastEmbed model.
4. Generate its vector representation.
5. Validate that the embedding has the expected dimensionality.
6. Forward the embedding and associated `document_id` to the retrieval service.

**Example:**

Input:

```text
What technologies are mentioned in my resume?
```

Processing:

```text
User Question
      |
      v
Embedding Model
      |
      v
Numerical Vector
```

The actual embedding consists of 768 numerical values.

The vector is not intended to be displayed to the user. It is used internally for similarity calculations.

---

## 6. Compatibility with Document Embeddings

An important requirement of a vector search system is that document embeddings and query embeddings must be generated using compatible models and vector dimensions.

DocumentFlow uses the same model for both operations.

| Document Ingestion | Query Pipeline |
|---|---|
| Extracted document chunks | User question |
| FastEmbed | FastEmbed |
| BAAI/bge-base-en-v1.5 | BAAI/bge-base-en-v1.5 |
| 768-dimensional vector | 768-dimensional vector |
| Stored in ChromaDB | Used for retrieval |

This allows ChromaDB to compare the query vector against the stored document vectors.

---

## 7. Document ID Association

The query embedding represents only the user's question.

The `document_id` remains separate from the embedding and is passed to the retrieval service.

**Example internal query data:**

```json
{
    "document_id": "uploaded-document-uuid",
    "question": "What technologies are mentioned in my resume?",
    "query_embedding": [
        0.0123,
        -0.0456,
        0.0789
    ]
}
```

The vector shown above is illustrative and shortened. An actual embedding contains 768 values.

Keeping document identification separate from the vector allows retrieval to be restricted to the selected document.

---

## 8. Important Design Considerations

### Model Consistency

The same embedding model must be used for document chunks and user questions.

### Vector Dimensions

The generated query vector must contain 768 dimensions to match the stored document embeddings.

### Local Processing

FastEmbed performs embedding generation locally, avoiding the need for an external embedding API.

### Query Text Preservation

The original question should remain available for context preparation and LLM answer generation.

### Document Filtering

The `document_id` must be passed separately to the retrieval service. It should not be included in the embedding input.

---

## 9. Planned Project Structure

The query embedding functionality can reuse the existing embedding service from the ingestion pipeline.

A separate query-specific wrapper may be introduced if needed to keep responsibilities clear.

```text
app/
│
├── services/
│   ├── embedding_service.py
│   └── retrieval_service.py
│
└── schemas/
    └── query_schema.py
```

The existing embedding implementation should be reused wherever possible instead of duplicating model initialization and embedding logic.

---

## 10. Implementation Status

| Component | Status |
|---|---|
| FastEmbed integration for document embeddings | Implemented |
| BAAI/bge-base-en-v1.5 model | Implemented |
| 768-dimensional document embeddings | Implemented |
| Query embedding workflow | Planned |
| Query vector dimensionality validation | Planned |
| Query forwarding to retrieval service | Planned |

---

## 11. Next Phase

**Phase 4 – Semantic Retrieval**

The next phase will use the generated query embedding to search the existing ChromaDB collection.

Retrieval will use the supplied `document_id` as a metadata filter so that only chunks belonging to the selected document are considered.

The most relevant chunks will then be forwarded to the context preparation stage.
