"""
Шаг 5 — Generator: формирует структурированный ответ из найденных чанков.

Demo-режим: без внешней LLM, ответ собирается из retrieved чанков.
"""

from app.retriever import Retriever
from app.prompts import RELEVANCE_THRESHOLD, no_answer_text

_retriever: Retriever | None = None


def get_retriever() -> Retriever:
    global _retriever
    if _retriever is None:
        _retriever = Retriever()
    return _retriever


def generate_answer(query: str) -> dict:
    """
    Возвращает dict:
      answer   — строка ответа
      sources  — список чанков с полями doc_id, title, score, text
      refused  — True если отказ
    """
    retriever = get_retriever()
    results = retriever.search(query)

    # Нет результатов или все нерелевантные — отказ
    if not results or results[0]["score"] < RELEVANCE_THRESHOLD:
        return {
            "answer": no_answer_text(),
            "sources": [],
            "refused": True,
        }

    # Формируем ответ из топ-чанков
    seen_docs: set[str] = set()
    unique_results = []
    for r in results:
        if r["doc_id"] not in seen_docs:
            seen_docs.add(r["doc_id"])
            unique_results.append(r)

    lines = []
    for r in unique_results:
        score_bar = "█" * int(r["score"] * 20)
        lines.append(
            f"**{r['title']}** (score: {r['score']:.3f} {score_bar})\n"
            f"{r['text']}"
        )

    answer = "\n\n---\n\n".join(lines)
    sources_str = ", ".join(f"{r['title']} (doc#{r['doc_id']})" for r in unique_results)

    return {
        "answer": answer,
        "sources": unique_results,
        "sources_str": sources_str,
        "refused": False,
    }
