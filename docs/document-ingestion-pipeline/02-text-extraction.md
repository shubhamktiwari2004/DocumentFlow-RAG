# Phase 2 – Section-Based Text Extraction

## Objective

Extract meaningful text and available metadata from uploaded PDF and DOCX documents and organize the extracted content into structured sections.

Unlike simple page-based or paragraph-based extraction, DocumentFlow uses a section-oriented approach to prepare document content for subsequent cleaning and chunking.

## Technologies

- **PyMuPDF (`pymupdf`)** – extracts text and metadata from PDF documents.
- **python-docx** – extracts text and document content from DOCX files.
- **Pydantic** – defines structured extraction schemas.

## Service Structure

The extraction functionality is organized into dedicated services:

- `app/services/pdf_extractor.py`
- `app/services/docx_extractor.py`
- `app/services/text_extraction.py`

The extraction dispatcher identifies the uploaded document format and invokes the corresponding extractor.

## PDF Extraction

The PDF extractor uses PyMuPDF to:

- Open and read PDF documents.
- Retrieve available document metadata.
- Extract text from PDF pages.
- Identify meaningful content sections.
- Organize extracted text into structured sections.
- Preserve relevant document information for subsequent processing.

PDF metadata can include title, author, subject, creator and producer, depending on the source document.

## DOCX Extraction

The DOCX extractor uses `python-docx` to:

- Open Word documents.
- Extract available document metadata.
- Read document text and structural content.
- Identify meaningful content sections.
- Organize extracted content into the same section-oriented representation used by the PDF extraction workflow.

This allows PDF and DOCX documents to follow a common downstream processing structure.

## Section-Based Extraction

A central design decision in DocumentFlow is to organize extracted content around meaningful document sections rather than treating every page or paragraph as an independent processing unit.

The extracted content is represented in a structured format that can be passed to the cleaning and chunking stages.

This approach provides a consistent representation across supported document formats.

## Extraction Schemas

Pydantic schemas are used to represent extracted document information.

The extraction structure maintains document-level information and extracted content, including the association between the source document and its extracted sections.

The document metadata includes information such as:

- Document UUID.
- Original filename.
- File type.
- File size.
- Available document metadata.
- Upload timestamp.
- Extraction timestamp.

## Processing Flow

1. Receive the validated document from Phase 1.
2. Identify the document format.
3. Dispatch the document to the appropriate extractor.
4. Extract available document metadata.
5. Read the document's textual content.
6. Identify and organize meaningful content into sections.
7. Represent the extracted information using structured Pydantic models.
8. Pass the extracted document to the text-cleaning stage.

## Output

A structured extracted document containing:

- Document identification and metadata.
- Extracted textual content.
- Section-oriented content representation.

This output becomes the input for Phase 3 – Text Cleaning.

## Verification Performed

- Tested extraction using PDF documents.
- Tested extraction using DOCX documents.
- Inspected extracted document metadata.
- Verified extracted textual content.
- Checked the structured extraction output.
- Evaluated the section-oriented representation for downstream processing.

## Current Scope and Limitations

- Only PDF and DOCX documents are supported.
- OCR for scanned and image-based documents is not implemented.
- Extraction quality depends on the structure and readability of the source document.
- Some document metadata fields may be unavailable.
- Complex layouts may require additional extraction improvements.

## Role in the DocumentFlow Pipeline

The extraction stage converts uploaded files into structured document content.

The extracted sections are passed to the cleaning stage, where unnecessary content and formatting artifacts are handled before section-based chunking and embedding generation.
