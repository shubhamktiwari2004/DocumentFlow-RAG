from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from uuid import UUID


class DocumentMetadata(BaseModel):
    document_id: UUID
    filename: str
    file_type: str
    file_size: int

    total_pages: Optional[int] = None

    title: Optional[str] = None
    author: Optional[str] = None
    subject: Optional[str] = None
    creator: Optional[str] = None
    producer: Optional[str] = None

    creation_date: Optional[datetime] = None
    modification_date: Optional[datetime] = None

    uploaded_at: datetime
    extracted_at: datetime


class DocumentContentBlock(BaseModel):
    block_index: int
    block_type: str
    text: str

    page_number: Optional[int] = None
    paragraph_number: Optional[int] = None
    table_number: Optional[int] = None

    style: Optional[str] = None
    font_size: Optional[float] = None
    is_bold: Optional[bool] = None

    section: Optional[str] = None


class ExtractedDocument(BaseModel):
    metadata: DocumentMetadata

    content_blocks: list[DocumentContentBlock] = Field(
        default_factory=list
    )
