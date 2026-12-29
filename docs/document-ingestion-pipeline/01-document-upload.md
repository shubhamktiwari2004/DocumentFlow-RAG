# Phase 1 – Document Upload and Validation

## Objective

Accept PDF and DOCX documents through the FastAPI backend, validate uploaded files, assign unique document identifiers, and store valid documents locally for subsequent processing.

This phase establishes the entry point of the DocumentFlow document ingestion pipeline.

## Technologies

- **FastAPI** – exposes the document upload endpoint.
- **Python pathlib** – manages file paths and directories.
- **Python uuid** – generates unique document and stored-file identifiers.
- **Pydantic** – defines structured API response schemas.

## Endpoint

`POST /upload`

Accepts a document using `multipart/form-data`.

## Configuration

Application settings are maintained in `app/core/config.py`.

| Configuration | Description |
|---|---|
| `UPLOAD_DIR` | Project-level `uploads/` directory |
| `MAX_FILE_SIZE` | Maximum upload size of 10 MB |
| `ALLOWED_EXTENSIONS` | `.pdf` and `.docx` |

## Processing Flow

1. Receive the uploaded document through the FastAPI endpoint.
2. Validate the file extension against the supported formats.
3. Check the uploaded file size against the 10 MB limit.
4. Validate the actual file content rather than trusting the filename extension alone.
5. Generate a unique UUID for the document.
6. Generate a UUID-based stored filename while retaining the original extension.
7. Save the uploaded document in the configured `uploads/` directory.
8. Preserve the original filename and upload-related information for subsequent processing.
9. Return a structured API response.

## Document Identification and Duplicate Handling

Each upload is treated as a separate document instance.

- Every upload receives a new UUID-based document identifier.
- Original filenames are retained for identification and display.
- Stored filenames are generated using UUIDs to avoid filename collisions.
- Upload timestamps are maintained.
- Uploading the same file multiple times is permitted.

**Important:** Duplicate uploads are not automatically rejected. Each upload represents a separate document version, allowing multiple instances of the same original file to be processed independently.

The latest-uploaded document can subsequently be presented first using its upload timestamp.

## Output

A validated document stored locally with its associated identification and upload information.

The resulting document information provides the foundation for the extraction stage.

## Verification Performed

- Tested valid PDF uploads.
- Tested valid DOCX uploads.
- Tested unsupported file formats.
- Tested file-content validation rather than relying exclusively on extensions.
- Established the 10 MB upload restriction.
- Verified UUID-based filename generation.
- Verified that original filenames are retained.
- Established support for repeated uploads without filename collisions.

## Current Scope and Limitations

- Only PDF and DOCX documents are supported.
- Files are stored locally in the `uploads/` directory.
- Uploaded files are excluded from Git using `.gitignore`.
- `uploads/.gitkeep` preserves the directory in the repository.
- Duplicate uploads are accepted as separate document instances.
- Authentication and authorization are not implemented.
- Cloud object storage is not implemented.
- Asynchronous background processing is not part of this upload phase.

## Role in the DocumentFlow Pipeline

Document upload and validation provide the input required by the subsequent processing stages.

The uploaded document is passed into the document extraction workflow, where its content and available metadata are extracted before cleaning, section-based chunking, embedding generation and vector storage.
