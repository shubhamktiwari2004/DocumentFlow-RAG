
import re

from app.schemas.extraction_schema import DocumentContentBlock


def detect_sections(
    content_blocks: list[DocumentContentBlock]
) -> list[DocumentContentBlock]:

    sectioned_blocks = []
    current_section = None

    for block in content_blocks:

        text = block.text.strip()

        if not text:
            continue

        if is_section_heading(block):

            current_section = text

        sectioned_block = block.model_copy(
            update={
                "section": current_section
            }
        )

        sectioned_blocks.append(sectioned_block)

    return sectioned_blocks


def is_section_heading(
    block: DocumentContentBlock
) -> bool:

    text = block.text.strip()

    if not text:
        return False

    # DOCX: use paragraph heading styles
    if block.style:

        style_name = block.style.lower().strip()

        if re.match(r"heading\s*[1-9]", style_name):
            return True

    # Common structural checks for PDF and DOCX
    if len(text) > 60:
        return False

    if len(text.split()) > 6:
        return False

    # Avoid contact details, dates, bullet points and combined labels
    if any(char in text for char in ["|", "@", "•", "●"]):
        return False

    if re.search(r"\d{4}", text):
        return False

    if text.endswith((".", ":", ";", ",")):
        return False

    # Ignore the first block as a document title
    if block.block_index == 0:
        return False

    # PDF: short, bold lines are potential headings
    if block.is_bold is True:
        return True

    return False
