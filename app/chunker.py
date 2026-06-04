"""
Шаг 2 — Chunker: режет текст документа на перекрывающиеся чанки.

Каждый чанк хранит:
  chunk_id   — уникальный идентификатор (doc_id + порядковый номер)
  doc_id     — из какого документа
  title      — название динозавра
  text       — текст чанка
  chunk_idx  — порядковый номер чанка в документе
"""

from app.config import CHUNK_SIZE, CHUNK_OVERLAP


def chunk_document(doc: dict, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> list[dict]:
    """Нарезает один документ на чанки с перекрытием."""
    words = doc["text"].split()
    chunks = []
    i = 0
    chunk_idx = 0

    while i < len(words):
        chunk_words = words[i: i + chunk_size]
        chunk_text = " ".join(chunk_words)

        chunks.append({
            "chunk_id": f"{doc['doc_id']}_{chunk_idx}",
            "doc_id": doc["doc_id"],
            "title": doc.get("title", ""),
            "diet": doc.get("diet", ""),
            "period": doc.get("period", ""),
            "lived_in": doc.get("lived_in", ""),
            "text": chunk_text,
            "chunk_idx": chunk_idx,
        })

        # Сдвиг: следующий чанк начинается с отступом (overlap слов назад)
        i += chunk_size - overlap
        chunk_idx += 1

        # Защита от бесконечного цикла на коротких текстах
        if i >= len(words) and chunk_idx == 1:
            break

    return chunks


def chunk_documents(docs: list[dict], **kwargs) -> list[dict]:
    all_chunks = []
    for doc in docs:
        all_chunks.extend(chunk_document(doc, **kwargs))
    return all_chunks
