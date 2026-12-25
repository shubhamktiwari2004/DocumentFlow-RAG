
import re
import unicodedata
from collections import Counter
from math import ceil

from app.schemas.extraction_schema import ExtractedDocument


def clean_text(text: str | None) -> str:

    if not text:
        return ""

    cleaned_text = ""

    for char in text:
        category = unicodedata.category(char)

        if category == "Cc" and char not in ("\n", "\t"):
            continue

        cleaned_text += char

    cleaned_text = re.sub(r"[ \t]+", " ", cleaned_text)
    cleaned_text = re.sub(r"\n{3,}", "\n\n", cleaned_text)

    return cleaned_text.strip()


def is_header_footer_candidate(line: str) -> bool:

    if len(line) > 60:
        return False

    if line.endswith((".", "!", "?", ";")):
        return False

    return True


def find_repeated_headers_footers(content_blocks):

    pages = {}

    for block in content_blocks:

        if block.page_number is None:
            continue

        pages.setdefault(block.page_number, []).append(block.text)

    if len(pages) < 2:
        return set()

    candidates = []

    for page_lines in pages.values():

        lines = [
            line.strip()
            for line in page_lines
            if line.strip()
        ]

        edge_lines = lines[:5] + lines[-5:]

        candidates.extend(
            line
            for line in edge_lines
            if is_header_footer_candidate(line)
        )

    frequency = Counter(candidates)

    threshold = max(2, ceil(len(pages) * 0.6))

    return {
        line
        for line, count in frequency.items()
        if count >= threshold
    }


def clean_content_blocks(content_blocks):

    repeated_lines = find_repeated_headers_footers(content_blocks)

    cleaned_blocks = []

    for block in content_blocks:

        cleaned_text = clean_text(block.text)

        if not cleaned_text:
            continue

        # Remove recurring PDF headers and footers
        if block.page_number is not None:

            if cleaned_text in repeated_lines:
                continue

            if re.fullmatch(
                r"Page\s+\d+(?:\s+of\s+\d+)?",
                cleaned_text,
                re.IGNORECASE
            ):
                continue

        cleaned_blocks.append(
            block.model_copy(
                update={
                    "text": cleaned_text
                }
            )
        )

    return cleaned_blocks


def clean_extracted_document(document: ExtractedDocument):

    cleaned_content_blocks = clean_content_blocks(
        document.content_blocks
    )

    return document.model_copy(
        update={
            "content_blocks": cleaned_content_blocks
        }
    )
