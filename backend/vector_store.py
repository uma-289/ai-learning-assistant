"""Keeps the chunks and their embeddings in a FAISS index, one per user."""

from collections import OrderedDict
from threading import Lock

import faiss
import numpy as np

from backend import config
from backend.errors import AppError


class VectorStore:
    def __init__(self):
        self.index = faiss.IndexFlatIP(config.EMBED_DIM)
        self.chunks: list[dict] = []

    def add(self, chunks: list[dict], vectors: np.ndarray) -> None:
        if len(self.chunks) + len(chunks) > config.MAX_CHUNKS:
            raise AppError("Too much text. Remove documents and try again.")

        self.index.add(vectors)
        self.chunks.extend(chunks)

    def search(self, vector: np.ndarray, top_k: int) -> list[dict]:
        if not self.chunks:
            return []

        scores, positions = self.index.search(
            vector, min(top_k, len(self.chunks))
        )

        return [
            {**self.chunks[i], "score": float(score)}
            for score, i in zip(scores[0], positions[0])
        ]

    def document_names(self) -> list[str]:
        return list(dict.fromkeys(c["document"] for c in self.chunks))


_stores: "OrderedDict[str, VectorStore]" = OrderedDict()
_lock = Lock()


def get_store(session_id: str) -> VectorStore:
    with _lock:
        if session_id not in _stores:
            _stores[session_id] = VectorStore()

            if len(_stores) > config.MAX_SESSIONS:
                _stores.popitem(last=False)

        _stores.move_to_end(session_id)

        return _stores[session_id]
def delete_store(session_id: str) -> None:
    with _lock:
        _stores.pop(session_id, None)