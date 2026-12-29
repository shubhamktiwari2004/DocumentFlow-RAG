# Phase 2 – Query Input and Validation

## 1. Overview

This phase handles incoming user questions through the FastAPI query endpoint.

The request contains the user's question and an optional `document_id` to control the retrieval scope.

## 2. API Endpoint

`POST /query`

Content-Type: `application/json`

## 3. Request Structure

```json
{
    "question": "What topics are discussed in this document?",
    "document_id": "uploaded-document-uuid"
}
```

The `document_id` field is optional.

- When provided, retrieval is restricted to the selected uploaded document.
- When omitted, retrieval can search across all uploaded documents.

The frontend can obtain the document ID from the upload API response and include it automatically in subsequent queries.

## 4. Request Validation

The query request is validated using the application's Pydantic schema.

Validation covers:

- Question must be provided.
- Question must be a valid string.
- Empty or whitespace-only questions are not accepted.
- `document_id` is optional and identifies the document when supplied.

## 5. Document Identification

Every uploaded document instance receives a unique UUID.

For example:

| Uploaded Document | Document ID |
|---|---|
| resume.pdf | UUID-001 |
| report.pdf | UUID-002 |
| resume.pdf uploaded again | UUID-003 |

This allows DocumentFlow to distinguish between repeated uploads of the same file.

## 6. Processing Workflow

```text
       User Question
             |
             v
        POST /query
             |
             v
      Request Validation
             |
             v
       Check document_id
             |
       +-----+-----+
       |           |
    Provided     Omitted
       |           |
       v           v
 Document-Specific  Global
    Retrieval     Retrieval
       |           |
       +-----+-----+
             |
             v
      Query Embedding
```

## 7. Implementation Status

| Component | Status |
|---|---|
| Query API endpoint | Implemented |
| Query request schema | Implemented |
| Question validation | Implemented |
| Optional document ID | Implemented |
| Document-specific querying | Implemented |
| Global querying | Implemented |

## 8. Next Phase

**Phase 3 – Query Embedding Generation**

The validated question is converted into a numerical vector using the existing FastEmbed model.
