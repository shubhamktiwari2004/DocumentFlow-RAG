# Phase 2 – Query Input and Validation

## 1. Overview

Query Input and Validation is the entry point of the DocumentFlow Query Pipeline.

Its responsibility is to accept natural-language questions from users along with the unique identifier of the uploaded document they want to query.

Each uploaded document instance receives a unique `document_id` during the Document Ingestion Pipeline.

The Query Pipeline uses this identifier to retrieve information from the selected document instead of searching through unrelated documents.

Before proceeding to embedding generation, the application validates the incoming request and checks whether the specified document has searchable content available in ChromaDB.

---

## 2. Objective

- Accept questions through a REST API.
- Identify the selected document using its `document_id`.
- Validate incoming query data.
- Reject empty or invalid questions.
- Verify that the requested document exists in the vector database.
- Ensure that the selected document has searchable chunks.
- Prepare validated queries for embedding generation.

---

## 3. API Endpoint

**Endpoint:**

```http
POST /query
```

**Content-Type:**

```http
application/json
```

---

## 4. Request Structure

The endpoint accepts a JSON request containing two fields:

- `document_id`: Unique identifier generated when the document was uploaded.
- `question`: Natural-language question submitted by the user.

**Example request:**

```json
{
    "document_id": "uploaded-document-uuid",
    "question": "What technologies are mentioned in my resume?"
}
```

The `document_id` connects the query to a particular uploaded document instance.

The user does not need to remember or manually enter this identifier. The frontend receives it from the upload API response and sends it with subsequent queries.

---

## 5. Document Identification

DocumentFlow assigns a unique UUID to every uploaded document instance.

For example:

| Uploaded Document | Document ID |
|---|---|
| resume.pdf | UUID-001 |
| project-report.pdf | UUID-002 |
| resume.pdf (uploaded again) | UUID-003 |

Even when the same file is uploaded multiple times, each upload receives a separate identifier.

This allows the application to maintain independent document instances.

The frontend should associate the returned `document_id` with the selected uploaded document.

When a user selects a document and submits a question, the frontend sends the corresponding ID to the backend.

---

## 6. Request Validation

The application validates the incoming request before processing it.

### Document ID Validation

- `document_id` must be provided.
- It must follow the expected UUID format.
- It must identify an uploaded document.
- The document must have searchable chunks stored in ChromaDB.

### Question Validation

- `question` must be provided.
- It must not be empty.
- Whitespace-only questions must be rejected.
- It must contain a valid string value.

Invalid requests should return appropriate HTTP error responses.

---

## 7. Document Availability Check

After request validation, the application verifies whether the specified document has searchable content in ChromaDB.

The existing ingestion pipeline stores document chunks with their associated metadata.

Each chunk must retain its parent `document_id`.

The query pipeline uses this metadata to filter the ChromaDB collection.

**Example metadata:**

```json
{
    "document_id": "uploaded-document-uuid",
    "chunk_index": 0,
    "source_filename": "resume.pdf"
}
```

The availability check should distinguish between:

- Document ID not found.
- Document exists but has no searchable chunks.
- Document exists and has searchable chunks.

Only when searchable chunks are available should the query proceed.

---

## 8. Processing Workflow

```text
             User Selects Document
                       |
                       v
              Frontend Gets document_id
                       |
                       v
                User Enters Question
                       |
                       v
                  POST /query
                       |
                       v
                 Request Validation
                       |
             +---------+---------+
             |                   |
             v                   v
        Valid Request       Invalid Request
             |                   |
             v                   v
      Document ID Check     Error Response
             |
       +-----+-----+
       |           |
       v           v
    Available   Unavailable
       |           |
       v           v
  Query Ready   Error Response
       |
       v
  Query Embedding
```

---

## 9. Expected Response

At this stage, the primary responsibility is accepting and validating the query.

**Illustrative successful response:**

```json
{
    "message": "Query received successfully.",
    "document_id": "uploaded-document-uuid"
}
```

**Illustrative error response when the document is unavailable:**

```json
{
    "detail": "No searchable content found for the provided document ID."
}
```

The final response structure will be defined as the remaining query-processing phases are implemented.

---

## 10. Important Design Considerations

### Document-Specific Querying

Every query should be associated with the selected document through its `document_id`.

### Frontend Responsibility

The frontend should retain the `document_id` returned by the upload API and automatically include it in query requests.

### Duplicate Uploads

Uploading the same file multiple times creates separate document instances with different IDs.

Queries must retrieve chunks belonging only to the selected instance.

### Metadata Filtering

ChromaDB retrieval must filter by `document_id` to prevent unrelated document chunks from being included in the search.

### Separation of Responsibilities

Query validation and document availability checks should remain separate from embedding generation and semantic retrieval.

---

## 11. Implementation Status

| Component | Status |
|---|---|
| Document UUID generation during upload | Implemented |
| Document ID in stored chunk metadata | Implemented |
| Query request schema | Planned |
| `document_id` validation | Planned |
| Question validation | Planned |
| Document availability check | Planned |
| Document-specific query filtering | Planned |
| Query forwarding to embedding service | Planned |

---

## 12. Next Phase

**Phase 3 – Query Embedding Generation**

After the request has been validated and the selected document has been confirmed to contain searchable chunks, the query pipeline will convert the user's question into a 768-dimensional vector.

It will reuse the existing `BAAI/bge-base-en-v1.5` model through FastEmbed.

The generated query embedding will then be used for document-specific semantic retrieval from ChromaDB.
