
"""Small check: reads sample.pdf and counts its pages and chunks."""
from backend.chunker import make_chunks
from backend.pdf_processor import extract_pages

with open("sample.pdf", "rb") as file:
    pages = extract_pages("sample.pdf", file.read())

print(len(pages), "pages,", len(make_chunks("sample.pdf", pages)), "chunks")
