"""
Шаг 4 — Retriever: TF-IDF + cosine similarity поиск top-k чанков.
"""

import json
import pickle

import numpy as np
import scipy.sparse as sp
from sklearn.metrics.pairwise import cosine_similarity

from app.config import (
    VECTORIZER_PATH, MATRIX_PATH, CHUNKS_PATH, TOP_K
)


class Retriever:
    def __init__(self):
        with open(VECTORIZER_PATH, "rb") as f:
            self.vectorizer = pickle.load(f)

        self.matrix = sp.load_npz(str(MATRIX_PATH))

        self.chunks: list[dict] = []
        with open(CHUNKS_PATH, encoding="utf-8") as f:
            for line in f:
                self.chunks.append(json.loads(line))

    def search(self, query: str, top_k: int = TOP_K) -> list[dict]:
        """Возвращает top_k чанков, отсортированных по cosine score."""
        if not query.strip():
            return []

        query_vec = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vec, self.matrix)[0]

        top_indices = np.argsort(scores)[::-1][:top_k]

        results = []
        for idx in top_indices:
            chunk = dict(self.chunks[idx])
            chunk["score"] = float(scores[idx])
            results.append(chunk)

        return results
