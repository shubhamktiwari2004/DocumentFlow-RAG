# Phase 4 – Section-Based Text Chunking

## Objective

Divide cleaned document content into smaller, manageable text chunks while preserving meaningful section context and document references.

This phase prepares document content for embedding generation and vector storage.

Unlike the earlier page-based and paragraph-based approach, DocumentFlow uses section-based chunking to maintain the logical organization of extracted documents.

## Implementation

Chunking functionality is implemented in:

- `app/services/text_chunker.py`
- `app/utils/tokenizer.py`
- `app/schemas/chunk_schema.py`

The chunking service receives cleaned document content and produces structured chunks for the embedding stage.

## Section-Based Chunking

The chunking process operates on the sections generated during document extraction and cleaning.

Each section is processed independently so that its content and association with the source document can be retained.

The approach provides:

- Section-aware content processing.
- Preservation of document and section references.
- Smaller text units suitable for embedding generation.
- Structured chunk output for downstream vector storage.

## Tokenization

The project uses tokenization to measure text size and control chunk boundaries.

The tokenizer is responsible for converting text into tokens and reconstructing text from token sequences when required.

Tokenization helps ensure that chunks remain within the configured size constraints.

## Chunk Configuration

Chunk size and overlap are controlled through application configuration.

These settings determine how much text is included in each chunk and how much contextual text is shared between consecutive chunks.

The chunking configuration is applied during the splitting process.

## Processing Flow

1. Receive the cleaned document from Phase 3.
2. Access its cleaned sections.
3. Process each section independently.
4. Measure section content using tokenization.
5. Split content that exceeds the configured chunk size.
6. Apply the configured overlap where required.
7. Generate structured chunk objects.
8. Preserve document identification and section references.
9. Return the generated chunks for embedding generation.

## Chunk Schema

The chunk schema is defined in:

`app/schemas/chunk_schema.py`

Each chunk maintains the information required for identification and downstream processing, including:

- Unique chunk identifier.
- Source document identifier.
- Chunk index.
- Chunk text.
- Source document information.
- Section association.

This metadata allows generated embeddings and stored vector records to remain associated with their original document content.

## Output

A list of structured document chunks.

Each chunk contains text suitable for embedding generation along with the relevant document and section identification information.

The resulting chunks are passed to Phase 5 – Embedding Generation.

## Verification

Chunking should be verified against:

- Short sections that fit within a single chunk.
- Long sections that require multiple chunks.
- Token-based chunk size constraints.
- Overlap between consecutive chunks.
- Chunk identifier generation.
- Sequential chunk indexing.
- Preservation of document and section references.
- Correct handling of multiple sections.

## Current Scope and Limitations

- Chunking operates on section-oriented document content.
- Very long sections require splitting into smaller chunks.
- Token boundaries may not always align with natural language boundaries.
- Section-based chunking depends on the quality of the preceding extraction stage.
- Chunking does not generate embeddings or perform semantic retrieval.

## Role in the DocumentFlow Pipeline

Chunking transforms cleaned document sections into smaller units that can be independently embedded and retrieved.

```text
Cleaned Document
       |
       v
Extracted Sections
       |
       v
Section Processing
       |
       v
Tokenization
       |
       v
Chunk Splitting
       |
       v
Overlap Handling
       |
       v
Structured Document Chunks
       |
       v
Embedding Generation
```

The generated chunks become the input for Phase 5, where FastEmbed converts each chunk into a numerical vector representation.
