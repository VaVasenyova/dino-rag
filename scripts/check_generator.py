"""
Проверка генератора (demo-ответы) из консоли.

Запуск:
    python scripts/check_generator.py
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.generator import generate_answer

DEMO_QUERIES = [
    # Позитивные
    ("What did T. rex eat?",                   False),
    ("Which dinosaurs lived in Argentina?",    False),
    ("Feathered dinosaur with large claws",    False),
    # Negative
    ("How to make a pizza",                    True),
    ("Bitcoin price today",                    True),
]


def main():
    print("🦕 DinoRAG — Проверка Generator")
    print("=" * 60)

    for query, expect_refusal in DEMO_QUERIES:
        print(f"\n{'─'*60}")
        print(f"❓ {query}")
        result = generate_answer(query)

        status = "✅" if result["refused"] == expect_refusal else "❌ UNEXPECTED"
        if result["refused"]:
            print(f"{status} [ОТКАЗ] {result['answer']}")
        else:
            print(f"{status} [ОТВЕТ]")
            for src in result["sources"]:
                print(f"   • {src['title']} (doc#{src['doc_id']}, score={src['score']:.3f})")
            print(f"\n{result['answer'][:300]}...")


if __name__ == "__main__":
    main()
