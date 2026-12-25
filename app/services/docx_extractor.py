
from docx import Document
from docx.text.paragraph import Paragraph
from docx.table import Table
from docx.oxml.text.paragraph import CT_P
from docx.oxml.table import CT_Tbl

from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4

from app.schemas.extraction_schema import (
    DocumentMetadata,
    DocumentContentBlock,
    ExtractedDocument
)


def extract_docx(file_path: str):

    file_path = Path(file_path)

    docx_document = Document(file_path)

    core_properties = docx_document.core_properties

    metadata = DocumentMetadata(
        document_id=uuid4(),
        filename=file_path.name,
        file_type="docx",
        file_size=file_path.stat().st_size,
        total_pages=None,
        title=core_properties.title,
        author=core_properties.author,
        subject=core_properties.subject,
        creator=core_properties.author,
        creation_date=core_properties.created,
        modification_date=core_properties.modified,
        uploaded_at=datetime.now(timezone.utc),
        extracted_at=datetime.now(timezone.utc)
    )

    content_blocks = []

    paragraph_index = 0
    table_index = 0
    block_index = 0

    # Traverse paragraphs and tables in original document order
    for element in docx_document.element.body.iterchildren():

        # Paragraph
        if isinstance(element, CT_P):

            paragraph = Paragraph(element, docx_document)

            paragraph_text = paragraph.text.strip()

            if not paragraph_text:
                continue

            paragraph_index += 1

            style_name = (
                paragraph.style.name
                if paragraph.style else None
            )

            font_sizes = [
                run.font.size.pt
                for run in paragraph.runs
                if run.font.size is not None
            ]

            bold_values = [
                run.bold
                for run in paragraph.runs
                if run.bold is not None
            ]

            content_blocks.append(
                DocumentContentBlock(
                    block_index=block_index,
                    block_type="paragraph",
                    text=paragraph_text,
                    paragraph_number=paragraph_index,
                    style=style_name,
                    font_size=max(font_sizes) if font_sizes else None,
                    is_bold=any(bold_values) if bold_values else None
                )
            )

            block_index += 1

        # Table
        elif isinstance(element, CT_Tbl):

            table = Table(element, docx_document)

            table_index += 1

            table_data = []
            table_text = []

            for row in table.rows:

                row_data = []

                for cell in row.cells:
                    row_data.append(cell.text.strip())

                table_data.append(row_data)
                table_text.append(" | ".join(row_data))

            content_blocks.append(
                DocumentContentBlock(
                    block_index=block_index,
                    block_type="table",
                    text="\n".join(table_text),
                    table_number=table_index,
                    style="Table"
                )
            )

            block_index += 1

    return ExtractedDocument(
        metadata=metadata,
        content_blocks=content_blocks
    )
