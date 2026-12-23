
"""Checks a PDF file, reads its text and cleans the text."""
import re

import pymupdf

from backend import config
from backend.errors import AppError


def validate_pdf(filename: str, data: bytes) -> None:
    if not filename.lower().endswith(".pdf"):
        raise AppError(f"{filename}: only PDF files are allowed.")
    if not data:
        raise AppError(f"{filename}: the file is empty.")
    if len(data) > config.MAX_FILE_MB * 1024 * 1024:
        raise AppError(f"{filename}: larger than {config.MAX_FILE_MB} MB.")
    if not data.startswith(b"%PDF"):
        raise AppError(f"{filename}: this is not a real PDF file.")


def clean_text(text: str) -> str:
    text = text.replace("\x00", " ")
    text = re.sub(r"-\n(?=[a-z])", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def extract_pages(filename: str, data: bytes) -> list[dict]:
    """Returns a list like [{"page": 1, "text": "..."}, ...]."""
    validate_pdf(filename, data)
    try:
        document = pymupdf.open(stream=data, filetype="pdf")
    except Exception:
        raise AppError(f"{filename}: the PDF is damaged and cannot be opened.")

    with document:
        if document.needs_pass:
            raise AppError(f"{filename}: the PDF is password protected.")
        if document.page_count > config.MAX_PAGES:
            raise AppError(f"{filename}: more than {config.MAX_PAGES} pages.")
        pages = []
        for number, page in enumerate(document, start=1):
            text = clean_text(page.get_text())
            if text:
                pages.append({"page": number, "text": text})

    if not pages:
        raise AppError(f"{filename}: no text found. It may be a scanned PDF.")
    return pages
