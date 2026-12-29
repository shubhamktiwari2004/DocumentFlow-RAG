# DocumentFlow – Query Pipeline

## 1. Overview

The Query Pipeline is responsible for retrieving relevant information from previously uploaded documents and generating context-aware answers using a Large Language Model (LLM).

It represents the Retrieval-Augmented Generation (RAG) component of DocumentFlow.

Unlike traditional keyword-based searching, the query pipeline uses vector embeddings and semantic similarity to identify document content relevant to a user's question.

The pipeline connects user queries with the knowledge already processed and stored by the Document Ingestion Pipeline.

## 2. Objectives

- Accept natural-language questions from users.
- Convert questions into numerical embeddings.
- Retrieve relevant document chunks from ChromaDB.
- Prepare contextual information from retrieved chunks.
- Pass the question and retrieved context to an LLM.
- Generate answers grounded in uploaded documents.
- Return relevant source information alongside answers.

## 3. Pipeline Architecture

```text
              USER QUESTION
                    |
                    v
             QUERY INPUT
                    |
                    v
            QUERY EMBEDDING
                    |
                    v
              FASTEMBED
                    |
                    v
          QUERY VECTOR (768D)
                    |
                    v
          SEMANTIC RETRIEVAL
                    |
                    v
                CHROMADB
                    |
                    v
          RELEVANT DOCUMENT CHUNKS
                    |
                    v
           CONTEXT PREPARATION
                    |
                    v
          LLM ANSWER GENERATION
                    |
                    v
              FINAL RESPONSE
```

## 4. Connection with Document Ingestion Pipeline

The Query Pipeline depends on the data prepared by the Document Ingestion Pipeline.

During document ingestion:

1. Users upload PDF or DOCX documents.
2. Document content is extracted and organized into sections.
3. Extracted content is cleaned.
4. Sections are divided into smaller chunks.
5. FastEmbed generates embeddings using the selected model.
6. ChromaDB stores chunk text, embeddings and metadata.

During querying:

1. Receive a user's question.
2. Generate its embedding using the same embedding model.
3. Search the stored document embeddings.
4. Retrieve relevant chunks.
5. Supply retrieved context to the LLM.
6. Generate the final answer.

Both pipelines share the same ChromaDB collection.

## 5. Technologies

| Technology | Responsibility |
|---|---|
| FastAPI | Exposes query endpoints |
| FastEmbed | Generates query embeddings |
| BAAI/bge-base-en-v1.5 | Converts questions into 768-dimensional vectors |
| ChromaDB | Performs vector similarity search |
| LLM | Generates natural-language answers |
| Pydantic | Validates query requests and responses |

The LLM provider and model will be selected during implementation.

## 6. Phase 1 – Query Input

### Objective

Accept natural-language questions from users through the FastAPI backend.

### Expected Functionality

- Receive a question through an API request.
- Validate the question using Pydantic.
- Reject empty or invalid questions.
- Ensure searchable document content is available before processing queries.
- Pass valid questions to the query embedding service.

### Expected API

`POST /query`

### Example Request

```json
{
  "question": "What technologies are mentioned in my resume?"
}
```

### Output

A validated query object ready for embedding generation.

## 7. Phase 2 – Query Embedding

### Objective

Convert the user's question into a numerical vector representation compatible with the document embeddings stored in ChromaDB.

### Model

`BAAI/bge-base-en-v1.5`

### Embedding Dimensions

768

### Processing Flow

1. Receive the validated question.
2. Apply the query formatting or instruction recommended by the BGE model.
3. Pass the formatted question to FastEmbed.
4. Generate the numerical embedding.
5. Convert the embedding into the format expected by ChromaDB.
6. Pass the query vector to the retrieval service.

### Important Consideration

The same embedding model must be used for document chunks and user queries.

Using incompatible embedding models or dimensions would make similarity comparisons invalid.

## 8. Phase 3 – Semantic Retrieval

### Objective

Identify and retrieve the most relevant document chunks from ChromaDB based on the user's question.

### Technology

ChromaDB

### Processing Flow

1. Receive the query embedding.
2. Access the existing `documentflow` collection.
3. Execute a similarity search against stored document embeddings.
4. Retrieve the most relevant matching chunks.
5. Retrieve their associated metadata.
6. Return the results in relevance order.

### Retrieval Parameters

The retrieval service will support configurable parameters such as:

- `top_k`: Maximum number of chunks to retrieve.
- Similarity or distance threshold.
- Optional document metadata filters.

These parameters will be evaluated and finalized during implementation.

### Retrieved Information

Each result is expected to contain:

- Chunk ID.
- Document ID.
- Original chunk text.
- Source filename.
- Section information.
- Similarity distance.

## 9. Phase 4 – Context Preparation and LLM Answer Generation

### Objective

Generate meaningful answers using the user's question and the relevant document chunks retrieved from ChromaDB.

This is the generation stage of the RAG workflow.

### Processing Flow

1. Receive the user's original question.
2. Receive the relevant chunks from semantic retrieval.
3. Prepare the retrieved content as contextual information.
4. Construct a prompt containing the question and retrieved context.
5. Send the prompt to the configured LLM.
6. Generate an answer grounded in the supplied document content.
7. Return the generated answer with relevant source information.

### Context-Based Generation

The LLM should answer using retrieved document context rather than relying entirely on its general training knowledge.

If retrieved information is insufficient to answer the question, the application should communicate that limitation instead of inventing information.

### Example Response

```json
{
  "question": "What technologies are mentioned in my resume?",
  "answer": "Your resume mentions Java, Spring Boot, Python, React.js and MySQL.",
  "sources": [
    {
      "document_id": "document-uuid",
      "filename": "resume.pdf",
      "section": "Technical Skills"
    }
  ]
}
```

This is an illustrative response structure, not an implemented API response.

## 10. Complete Query Workflow

```text
User
 |
 | Natural-language question
 v
FastAPI Query Endpoint
 |
 v
Request Validation
 |
 v
Query Embedding Service
 |
 v
FastEmbed
 |
 | 768-dimensional vector
 v
Retrieval Service
 |
 v
ChromaDB
 |
 | Similarity Search
 v
Relevant Document Chunks
 |
 v
Context Preparation
 |
 v
LLM
 |
 | Context-grounded answer
 v
Response Formatting
 |
 v
User
```

## 11. Important Design Considerations

### Document Availability

Queries should only be processed when searchable document content is available in ChromaDB.

### Multiple Documents

The retrieval system should support searching across multiple uploaded documents.

Document metadata can subsequently support document-specific filtering.

### Duplicate Uploads

The ingestion pipeline allows repeated uploads of the same original file as separate document instances.

The query pipeline should preserve this distinction through document IDs and source metadata.

### Source Attribution

Retrieved chunks should retain their document and section references so that generated answers can identify their sources.

### Hallucination Prevention

The LLM should receive relevant retrieved context and be instructed to avoid unsupported claims.

### Retrieval Quality

The number of retrieved chunks and relevance thresholds should be evaluated against actual questions and documents.

## 12. Planned Project Structure

```text
app/
├── api/
│   └── routes/
│       └── query.py
│
├── schemas/
│   └── query_schema.py
│
└── services/
    ├── query_embedding.py
    ├── retrieval_service.py
    ├── context_builder.py
    └── llm_service.py
```

These modules represent planned responsibilities and may change during implementation.

## 13. Implementation Status

The Query Pipeline is the next development stage following document ingestion and vector storage.

| Component | Status |
|---|---|
| Query Input API | Planned |
| Query Validation | Planned |
| Query Embedding | Planned |
| Semantic Retrieval | Planned |
| Context Preparation | Planned |
| LLM Integration | Planned |
| Answer Generation | Planned |
| Source Attribution | Planned |

## 14. Future Enhancements

- Document-specific querying.
- Multiple-document retrieval.
- Improved retrieval ranking.
- Metadata-based filtering.
- Relevance thresholds.
- Context optimization.
- Conversation history and multi-turn question answering.
- Streaming LLM responses.
- Retrieval evaluation and optimization.
- Response citations and source references.

## 15. Final Outcome

Once implemented, the Query Pipeline will transform DocumentFlow from a document ingestion and vector storage system into a complete Retrieval-Augmented Generation application.

The Document Ingestion Pipeline prepares and stores knowledge, while the Query Pipeline retrieves that knowledge and uses it to generate meaningful, context-aware answers.

Together, both pipelines form the complete DocumentFlow RAG architecture.
