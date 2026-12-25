from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.text_extraction import extract_document
from app.utils.file_validator import (
    validate_file_extension,
    validate_file_size,
    validate_file_content
)

from app.services.file_service import save_uploaded_file
from app.services.text_cleaner import clean_extracted_document
from app.services.text_chunker import chunk_document
from app.services.embedding_service import generate_embeddings
from app.services.vector_store import store_embeddings
from app.services.section_detector import detect_sections

router = APIRouter()


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    # Step 1: Validate extension
    validate_file_extension(file)

    # Step 2: Validate file size
    validate_file_size(file)

    # Step 3: Validate actual file content
    await validate_file_content(file)

    # Step 4: Save the document
    try:
        result = await save_uploaded_file(file)

    except ValueError as error:
        raise HTTPException(
            status_code=413,
            detail=str(error)
        )

    try:
        extracted_document = extract_document(result["file_path"])

        extracted_document.content_blocks = detect_sections(
            extracted_document.content_blocks
        )


    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Document extraction failed: {str(error)}"
        )

    try:
        cleaned_document = clean_extracted_document(extracted_document)
        chunks = chunk_document(cleaned_document)
        embeddings = generate_embeddings(chunks)
        stored_records = store_embeddings(chunks, embeddings)

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(error)}"
        )

    return {
        "message": "Document processed and indexed successfully",
        "document_id": str(cleaned_document.metadata.document_id),
        "filename": cleaned_document.metadata.filename,
        "total_chunks": len(chunks)
    }
