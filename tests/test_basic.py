from backend.chunker import split_text, make_chunks
from backend.pdf_processor import clean_text


def test_clean_text():
    text = "Hello\n\nWorld"
    result = clean_text(text)

    assert result == "Hello World"


def test_split_text():
    text = "A" * 2500

    chunks = split_text(text, size=1000, overlap=200)

    assert len(chunks) > 1
    assert all(len(chunk) <= 1000 for chunk in chunks)


def test_make_chunks():
    pages = [
        {"page": 1, "text": "Artificial Intelligence"},
        {"page": 2, "text": "Machine Learning"}
    ]

    chunks = make_chunks("sample.pdf", pages)

    assert len(chunks) == 2
    assert chunks[0]["document"] == "sample.pdf"
    assert chunks[0]["page"] == 1