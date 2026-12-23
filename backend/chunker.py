"""Cuts long page text into small overlapping pieces called chunks."""

from backend import config


def split_text(text: str, size: int, overlap: int) -> list[str]:
    pieces = []
    start = 0

    while start < len(text):
        end = min(start + size, len(text))

        if end < len(text):
            # Try to stop at the end of a sentence.
            cut = text.rfind(". ", start + size // 2, end)

            if cut != -1:
                end = cut + 1

        pieces.append(text[start:end].strip())

        if end == len(text):
            break

        start = end - overlap

    return [piece for piece in pieces if piece]


def make_chunks(document: str, pages: list[dict]) -> list[dict]:
    chunks = []

    for page in pages:
        for piece in split_text(
            page["text"],
            config.CHUNK_SIZE,
            config.CHUNK_OVERLAP
        ):
            chunks.append({
                "document": document,
                "page": page["page"],
                "text": piece
            })

    return chunks