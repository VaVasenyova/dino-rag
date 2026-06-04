"""
Проверка retriever из консоли.

Запуск:
    python scripts/check_retrieval.py
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.retriever import Retriever

QUERIES = [
    "carnivore dinosaur largest predator",
    "herbivore sauropod long neck",
    "feathered dinosaur China",
    "dinosaurs lived in Argentina",
    "armored dinosaur with tail club",
    "how to cook pasta",                  # negative
]


def main():
    print("🦕 DinoRAG — Проверка Retriever")
    print("=" * 60)

    r = Retriever()

    for query in QUERIES:
        print(f"\n🔍 Запрос: '{query}'")
        results = r.search(query, top_k=3)
        if not results or results[0]["score"] < 0.05:
            print("   → нет релевантных результатов")
            continue
        for i, res in enumerate(results, 1):
            print(f"  {i}. [{res['doc_id']}] {res['title']:<25} score={res['score']:.4f}")
            print(f"     {res['text'][:100]}...")


if __name__ == "__main__":
    main()
