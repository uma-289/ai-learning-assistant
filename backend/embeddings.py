"""Turns text into embeddings (lists of numbers that hold the meaning)."""

import numpy as np
from google.genai import types

from backend import config
from backend.gemini_client import call_with_retry, get_client

BATCH_SIZE = 20


def _embed(texts: list[str]) -> np.ndarray:
    client = get_client()
    vectors = []

    for start in range(0, len(texts), BATCH_SIZE):
        batch = texts[start:start + BATCH_SIZE]

        # One Content object per text gives one embedding per text.
        contents = [
            types.Content(parts=[types.Part.from_text(text=text)])
            for text in batch
        ]

        result = call_with_retry(
            lambda: client.models.embed_content(
                model=config.EMBED_MODEL,
                contents=contents,
                config=types.EmbedContentConfig(
                    output_dimensionality=config.EMBED_DIM
                ),
            )
        )

        vectors.extend(item.values for item in result.embeddings)

    array = np.array(vectors, dtype="float32")

    # Make every vector length 1, so inner product = cosine similarity.
    array /= np.linalg.norm(array, axis=1, keepdims=True)

    return array


def embed_documents(chunks: list[dict]) -> np.ndarray:
    return _embed(
        [
            f"title: {c['document']} | text: {c['text']}"
            for c in chunks
        ]
    )


def embed_question(question: str) -> np.ndarray:
    return _embed(
        [f"task: question answering | query: {question}"]
    )