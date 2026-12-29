# Phase 6 – Vector Storage (ChromaDB)

## Objective

Store generated document embeddings, their corresponding chunk text and associated metadata in a persistent vector database.

This phase completes the core document ingestion and vector storage workflow of DocumentFlow.

ChromaDB acts as the storage layer for the numerical embeddings and the original textual content required during future retrieval.

## Technology

**ChromaDB**

ChromaDB is used as the vector database to store and retrieve document chunks based on vector similarity.

## Configuration

The application uses ChromaDB's local persistent client.

Configured in `app/core/config.py`:

- `CHROMA_DB_DIR`: Project-level `chroma_db/` directory.

**Collection Configuration:**

| Property | Value |
|---|---|
| Database | ChromaDB |
| Collection Name | `documentflow` |
| Distance Space | `cosine` |
| Storage | Local persistent storage |
| Embedding Dimensions | 768 |

The collection is created or reused using `get_or_create_collection()`.

The cosine distance metric allows ChromaDB to compare vectors based on their directional similarity.

## Implementation

Vector storage functionality is implemented in:

`app/services/vector_store.py`

The service is responsible for:

- Initializing the ChromaDB persistent client.
- Creating or retrieving the `documentflow` collection.
- Receiving document chunks and their embeddings.
- Associating embeddings with their corresponding chunk information.
- Persisting records in the collection.

## Stored Data Structure

Each document chunk is stored as a ChromaDB record containing four important components.

| ChromaDB Field | Stored Information |
|---|---|
| `ids` | Unique chunk UUID |
| `embeddings` | 768-dimensional numerical vector |
| `documents` | Original chunk text |
| `metadatas` | Document and chunk-related metadata |

### 1. IDs

Every chunk uses its unique `chunk_id` as the ChromaDB record identifier.

This allows individual chunks to be identified within the collection.

### 2. Embeddings

The numerical vectors generated during Phase 5 are stored alongside their corresponding chunk IDs.

Each embedding contains 768 floating-point values.

### 3. Documents

The original text of each chunk is stored in ChromaDB.

This is important because embeddings represent text numerically, while retrieval must eventually return readable document content.

### 4. Metadata

Metadata maintains the relationship between a stored chunk and its source document.

It includes document identification, chunk indexing, source filename and available source-section references supported by the current chunk representation.

This information is useful for identifying which document and section a retrieved chunk belongs to.

## Processing Flow

1. Receive the generated `DocumentChunk` objects from Phase 4.
2. Receive their corresponding embeddings from Phase 5.
3. Validate that the number of chunks matches the number of embeddings.
4. Extract each chunk's unique UUID.
5. Prepare the original chunk text.
6. Prepare the associated document and chunk metadata.
7. Pass IDs, embeddings, documents and metadata to ChromaDB.
8. Store the records in the `documentflow` collection.
9. Return the updated collection record count.

## Persistence

DocumentFlow uses `chromadb.PersistentClient` rather than an in-memory collection.

The database is maintained inside the configured `chroma_db/` directory.

This means stored records remain available after the application is restarted.

The collection can be reopened using a new persistent client pointing to the same database directory.

## Verification Performed

The storage implementation was tested using generated document chunks and their corresponding embeddings.

Verification included:

- Checking that chunk and embedding counts match.
- Storing chunk UUIDs as record IDs.
- Storing original chunk text.
- Storing numerical embeddings.
- Storing document and chunk metadata.
- Checking the collection record count.
- Reinitializing a persistent client.
- Retrieving the collection again to verify persistence.

Observed test output:

```text
TOTAL CHUNKS: 2
TOTAL EMBEDDINGS: 2
TOTAL RECORDS STORED: 2
```

The records remained accessible after reconnecting to the persistent collection.

## Important Design Considerations

### Embeddings and Original Text

ChromaDB stores both the numerical embedding and the original chunk text.

The embedding supports similarity-based searching, while the original text provides readable content that can later be supplied to an LLM.

### Document and Chunk Identification

Each chunk has its own unique identifier and retains its association with the source document.

This is important when multiple documents contain similar content or when the same original file is uploaded more than once.

### Duplicate Handling

ChromaDB record IDs must be unique within a collection.

The current storage implementation uses chunk UUIDs as record IDs. Therefore, separate uploads with newly generated chunk UUIDs can be stored as separate records, even when their source files contain identical content.

A complete document-level deletion, replacement and reprocessing strategy remains a separate document-management concern.

## Current Scope and Limitations

- Storage uses a local persistent ChromaDB instance.
- The collection is named `documentflow`.
- Cosine distance is configured for similarity comparisons.
- Duplicate uploads can produce separate stored records.
- Document-level deletion and version-management operations are not yet implemented.
- Semantic retrieval and query filtering are part of the next phase.
- Cloud-hosted vector database deployment is not implemented.

## Role in the DocumentFlow Pipeline

Vector storage completes the ingestion workflow by persisting the processed document content in a searchable vector database.

```text
Document Upload
       |
       v
Text Extraction
       |
       v
Text Cleaning
       |
       v
Section-Based Chunking
       |
       v
Embedding Generation
       |
       v
Vector Storage
       |
       v
    ChromaDB
       |
       v
Stored Chunks
+ Embeddings
+ Metadata
```

## Outcome

At the end of this phase, DocumentFlow has a persistent collection containing document chunk text, numerical embeddings and associated metadata.

The stored information provides the foundation for the next major stage: semantic retrieval, where a user's question will be converted into an embedding and compared against the stored document vectors.
