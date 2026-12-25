import pymupdf
from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4
from app.schemas.extraction_schema import (
    DocumentMetadata,
    DocumentContentBlock,
    ExtractedDocument
)



def parse_pdf_date(pdf_date: str):
    if not pdf_date:
        return None

    pdf_date = pdf_date.replace("D:", "")

    try:
        return datetime.strptime(
            pdf_date,
            "%Y%m%d%H%M%S%z"
        )

    except ValueError:
        return None


def extract_pdf(file_path: str):
    file_path = Path(file_path)

    with pymupdf.open(file_path) as pdf_document:

        document_metadata = pdf_document.metadata

        metadata = DocumentMetadata(
            document_id=uuid4(),
            filename=file_path.name,
            file_type="pdf",
            file_size=file_path.stat().st_size,
            total_pages=pdf_document.page_count,
            title=document_metadata.get("title"),
            author=document_metadata.get("author"),
            subject=document_metadata.get("subject"),
            creator=document_metadata.get("creator"),
            producer=document_metadata.get("producer"),
            creation_date=parse_pdf_date(
                document_metadata.get("creationDate")
            ),
            modification_date=parse_pdf_date(
                document_metadata.get("modDate")
            ),
            uploaded_at=datetime.now(timezone.utc),
            extracted_at=datetime.now(timezone.utc)
        )

        content_blocks = []

        block_index = 0

        for page_number, page in enumerate(
                pdf_document,
                start=1
        ):

            # Formatting-aware extraction
            page_data = page.get_text("dict")

            for block in page_data["blocks"]:

                if block.get("type") != 0:
                    continue

                # Process each line separately
                for line in block["lines"]:

                    line_text = ""
                    font_sizes = []
                    bold_values = []

                    for span in line["spans"]:
                        line_text += span["text"]

                        font_sizes.append(span["size"])

                        is_bold = (
                                bool(span["flags"] & 16)
                                or "bold" in span["font"].lower()
                        )

                        bold_values.append(is_bold)

                    text = line_text.strip()

                    if not text:
                        continue

                    content_blocks.append(
                        DocumentContentBlock(
                            block_index=block_index,
                            block_type="text",
                            text=text,
                            page_number=page_number,
                            font_size=max(font_sizes) if font_sizes else None,
                            is_bold=any(bold_values) if bold_values else None
                        )
                    )

                    block_index += 1

        return ExtractedDocument(
            metadata=metadata,
            content_blocks=content_blocks
        )
