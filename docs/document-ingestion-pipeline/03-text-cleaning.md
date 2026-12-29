# Phase 3 – Section-Based Text Cleaning

## Objective

Clean the extracted document content before chunking while preserving its original structure and meaningful information.

This phase processes the sections produced by Phase 2, removes unwanted text artifacts, normalizes formatting and prepares cleaner content for section-based chunking.

## Implementation

Cleaning functionality is implemented in:

`app/services/text_cleaner.py`

The cleaning service is responsible for processing extracted document content and producing a separate cleaned document representation.

## Cleaning Operations

The cleaning process handles the following:

1. **Empty Content Handling:** Handles `None`, empty strings and whitespace-only content.
2. **Control Character Removal:** Removes unwanted control characters that can interfere with text processing.
3. **Whitespace Normalization:** Normalizes repeated spaces and tabs.
4. **Line Break Normalization:** Handles unnecessary line breaks while retaining meaningful text structure.
5. **Text Normalization:** Removes unnecessary formatting artifacts from extracted content.
6. **Section Content Cleaning:** Applies cleaning to extracted sections while retaining their association with the document.
7. **Meaningful Character Preservation:** Retains useful symbols, punctuation and special characters required for accurate document understanding.

## Section-Based Cleaning

DocumentFlow uses section-oriented content processing.

Instead of independently cleaning PDF pages, DOCX paragraphs or table collections, the cleaner works with the extracted section content.

The objective is to:

- Maintain the association between each section and its source document.
- Clean section text before chunking.
- Preserve meaningful content and section boundaries.
- Prepare consistent text for the subsequent chunking stage.

This ensures that the cleaning stage follows the same content representation established during extraction.

## Important Design Decision – Original Document Preservation

The original extracted document must remain unchanged during cleaning.

The cleaning service produces a separate cleaned representation rather than modifying the original extraction object.

This provides several advantages:

- Original extracted content remains available.
- Cleaned content can be compared with the original.
- Cleaning issues can be debugged.
- Documents can be reprocessed without losing the original extraction output.

## Processing Flow

1. Receive the structured extracted document from Phase 2.
2. Access its extracted sections.
3. Process the section text using the cleaning logic.
4. Remove unwanted characters and unnecessary whitespace.
5. Normalize text formatting.
6. Preserve meaningful content and section associations.
7. Construct a separate cleaned document representation.
8. Pass the cleaned sections to Phase 4 – Section-Based Text Chunking.

## Output

A cleaned document representation containing normalized section content while retaining its document-level information and section associations.

This output becomes the input for section-based chunking.

## Verification Performed

The cleaning implementation was tested for:

- Handling empty and whitespace-only content.
- Removing unwanted control characters.
- Normalizing unnecessary whitespace.
- Preserving meaningful symbols such as `@`, `#`, `+`, `-`, `%` and currency symbols.
- Keeping the original extracted document unchanged.
- Returning a separate cleaned document representation.
- Preparing cleaned content for subsequent processing.

## Current Scope and Limitations

- Cleaning is rule-based.
- It does not use an LLM to understand or rewrite document content.
- It cannot reliably correct every extraction artifact.
- It does not reconstruct missing characters or text incorrectly extracted from source documents.
- Cleaning quality depends on the quality of the extracted content.

## Role in the DocumentFlow Pipeline

Text cleaning acts as the preparation stage between extraction and chunking.

```text
Extracted Document
        |
        v
Extracted Sections
        |
        v
Text Normalization
        |
        v
Unwanted Character Removal
        |
        v
Whitespace & Formatting Cleanup
        |
        v
Cleaned Sections
        |
        v
Section-Based Chunking
```

The cleaned sections are passed to Phase 4, where they are divided into manageable chunks while retaining their section-level context and source information.
