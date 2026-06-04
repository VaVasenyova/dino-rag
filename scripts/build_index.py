"""
Шаг 3 — Build Index: ingest → chunking → TF-IDF векторизация → сохранение.

Запуск:
    python scripts/build_index.py
"""

import json
import pickle
import sys
from pathlib import Path

import numpy as np
import scipy.sparse as sp
from sklearn.feature_extraction.text import TfidfVectorizer

sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.ingest import ingest
from app.chunker import chunk_documents
from app.config import (
    DOCUMENTS_PATH, CHUNKS_PATH, PROCESSED_DIR,
    VECTORIZER_PATH, MATRIX_PATH, INDEX_DIR,
)


def build_index():
    print("=" * 50)
    print("🦕 DinoRAG — сборка индекса")
    print("=" * 50)

    # ── 1. Ingest ─────────────────────────────────────
    n_docs = ingest()

    # ── 2. Загрузка документов ────────────────────────
    docs = []
    with open(DOCUMENTS_PATH, encoding="utf-8") as f:
        for line in f:
            docs.append(json.loads(line))

    # ── 3. Chunking ───────────────────────────────────
    chunks = chunk_documents(docs)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    with open(CHUNKS_PATH, "w", encoding="utf-8") as f:
        for chunk in chunks:
            f.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    print(f"[chunk]  {len(chunks)} чанков из {n_docs} документов → {CHUNKS_PATH}")

    # ── 4. TF-IDF векторизация ────────────────────────
    texts = [c["text"] for c in chunks]

    vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),   # уни- и биграммы
        min_df=1,
        sublinear_tf=True,    # log-масштабирование TF
    )
    matrix = vectorizer.fit_transform(texts)

    INDEX_DIR.mkdir(parents=True, exist_ok=True)

    with open(VECTORIZER_PATH, "wb") as f:
        pickle.dump(vectorizer, f)

    sp.save_npz(str(MATRIX_PATH), matrix)

    print(f"[index]  {matrix.shape[0]} чанков × {matrix.shape[1]} признаков")
    print(f"[index]  Сохранено → {VECTORIZER_PATH}, {MATRIX_PATH}")
    print()
    print("✅ Индекс готов! Запустите UI:")
    print("   python -m streamlit run app/main.py")
    print("   (или: uv run streamlit run app/main.py)")


if __name__ == "__main__":
    build_index()
