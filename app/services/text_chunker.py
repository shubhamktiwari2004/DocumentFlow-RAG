
from app.schemas.extraction_schema import ExtractedDocument
from app.schemas.chunk_schema import DocumentChunk
from app.core.config import CHUNK_SIZE, CHUNK_OVERLAP
from app.utils.tokenizer import encode_text, decode_tokens


def chunk_document(document: ExtractedDocument) -> list[DocumentChunk]:

    chunks = []
    text_units = extract_text_units(document)

    chunk_index = 0

    for unit in text_units:

        text = unit["text"]

        if not text or not text.strip():
            continue

        text_chunks = split_text_into_chunks(text)

        for chunk_text in text_chunks:

            chunk = DocumentChunk(
                document_id=document.metadata.document_id,
                chunk_index=chunk_index,
                text=chunk_text,
                source_filename=document.metadata.filename,
                section=unit["section"],
                page_number=unit["page_number"],
                paragraph_number=unit["paragraph_number"],
                table_number=unit["table_number"]
            )

            chunks.append(chunk)
            chunk_index += 1

    return chunks


def extract_text_units(document: ExtractedDocument):

    text_units = []
    current_unit = None

    for block in document.content_blocks:

        text = block.text.strip()

        if not text:
            continue

        # Start a new group when the section changes
        if current_unit is None or current_unit["section"] != block.section:

            if current_unit is not None:
                text_units.append(current_unit)

            current_unit = {
                "text": text,
                "section": block.section,
                "page_number": block.page_number,
                "paragraph_number": block.paragraph_number,
                "table_number": block.table_number
            }

        else:
            # Combine consecutive blocks belonging to the same section
            current_unit["text"] += "\n\n" + text

    if current_unit is not None:
        text_units.append(current_unit)

    return text_units


def split_text_into_chunks(text: str) -> list[str]:

    tokens = encode_text(text)

    chunks = []
    start = 0

    while start < len(tokens):

        end = start + CHUNK_SIZE

        chunk_tokens = tokens[start:end]

        chunk_text = decode_tokens(chunk_tokens)

        if chunk_text.strip():
            chunks.append(chunk_text)

        start += CHUNK_SIZE - CHUNK_OVERLAP

    return chunks
