# Phase 3 – Query Embedding Generation

## 1. Overview

Query embedding generation converts the user's question into a numerical vector so ChromaDB can identify semantically relevant document chunks.

DocumentFlow reuses the same embedding model used during document ingestion.

## 2. Embedding Model

`BAAI/bge-base-en-v1.5`

| Property | Value |
|---|---|
| Integration | FastEmbed |
| Execution | Local |
| Dimensions | 768 |
| Input | User question |
| Output | Numerical embedding |

## 3. Processing Workflow

```text
   User Question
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
  ChromaDB Retrieval
```

## 4. Embedding Compatibility

The same model is used for both document chunks and user questions.

| Document Ingestion | Query Pipeline |
|---|---|
| Document chunks | User question |
| FastEmbed | FastEmbed |
| BAAI/bge-base-en-v1.5 | BAAI/bge-base-en-v1.5 |
| 768 dimensions | 768 dimensions |

This ensures compatibility when comparing query embeddings with stored document embeddings.

## 5. Document ID

The `document_id` is not included in the embedding input.

It remains separate and is used during retrieval to optionally restrict the search to a particular uploaded document.

## 6. Implementation Status

| Component | Status |
|---|---|
| FastEmbed integration | Implemented |
| BAAI/bge-base-en-v1.5 | Implemented |
| 768-dimensional embeddings | Implemented |
| Query embedding generation | Implemented |
| Integration with retrieval | Implemented |

## 7. Next Phase

**Phase 4 – Semantic Retrieval**

The generated query embedding is used to retrieve relevant document chunks from ChromaDB.
