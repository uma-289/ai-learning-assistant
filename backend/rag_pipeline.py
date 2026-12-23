"""Connects all the steps: process, store, retrieve and answer."""

from backend import config, llm, prompts
from backend.chunker import make_chunks
from backend.embeddings import embed_documents, embed_question
from backend.errors import AppError
from backend.pdf_processor import extract_pages
from backend.vector_store import get_store


def add_document(session_id: str, filename: str, data: bytes) -> int:
    store = get_store(session_id)

    if filename in store.document_names():
        raise AppError(f"{filename} is already uploaded.")

    chunks = make_chunks(filename, extract_pages(filename, data))

    if len(store.chunks) + len(chunks) > config.MAX_CHUNKS:
        raise AppError("Too much text. Remove documents and try again.")

    store.add(chunks, embed_documents(chunks))

    return len(chunks)


def _require_documents(session_id: str):
    store = get_store(session_id)

    if not store.chunks:
        raise AppError("No documents found. Please upload a PDF first.", 404)

    return store


def _format_sources(chunks: list[dict]) -> str:
    return "\n\n".join(
        f"[{n}] ({c['document']}, page {c['page']})\n{c['text']}"
        for n, c in enumerate(chunks, start=1)
    )


def answer_question(
    session_id: str,
    question: str,
    history: list[dict],
    style: str,
) -> dict:
    store = _require_documents(session_id)

    # Rewrite follow-up questions using conversation history.
    if history:
        talk = "\n".join(
            f"{m['role']}: {m['content'][:500]}"
            for m in history[-6:]
        )

        question = llm.generate(
            f"History:\n{talk}\n\nLast question: {question}",
            prompts.REWRITE_SYSTEM,
        )

    found = store.search(embed_question(question), config.TOP_K)

    prompt = (
        f"Sources:\n{_format_sources(found)}\n\n"
        f"Question: {question}\n"
        f"Style: {prompts.STYLES.get(style, prompts.STYLES['Simple'])}"
    )

    answer = llm.generate(prompt, prompts.CHAT_SYSTEM)

    sources = []

    if prompts.NOT_FOUND not in answer:
        sources = [
            {
                "number": n,
                "document": c["document"],
                "page": c["page"],
                "preview": c["text"][:200],
            }
            for n, c in enumerate(found, start=1)
        ]

    return {"answer": answer, "sources": sources}


def study_task(
    session_id: str,
    task: str,
    document: str,
    topic: str,
    count: int,
    first_page: int,
    last_page: int,
) -> str:
    store = _require_documents(session_id)

    if task not in prompts.STUDY_TASKS:
        raise AppError("Unknown study task.")

    if task == "explain":
        if not topic.strip():
            raise AppError("Please type a topic to explain.")

        chunks = store.search(embed_question(topic), config.TOP_K)

        chunks = [
            c for c in chunks if c["document"] == document
        ] or chunks

    else:
        chunks = [
            c for c in store.chunks
            if c["document"] == document
            and first_page <= c["page"] <= last_page
        ]

    if not chunks:
        raise AppError("No text found for that document and page range.")

    material = _format_sources(chunks)

    if len(material) > config.MAX_CONTEXT_CHARS:
        raise AppError("This part is too long. Choose a smaller page range.")

    instruction = prompts.STUDY_TASKS[task].format(count=count)

    prompt = (
        f"Material:\n{material}\n\n"
        f"Task: {instruction}\n"
        f"Topic: {topic}"
    )

    return llm.generate(prompt, prompts.STUDY_SYSTEM)