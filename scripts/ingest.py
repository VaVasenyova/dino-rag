"""
Шаг 1 — Ingest: читает data/raw/datasets.json, нормализует и сохраняет
в data/processed/documents.jsonl (один документ на строку).
"""

import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent))
from app.config import RAW_PATH, DOCUMENTS_PATH, PROCESSED_DIR


def ingest() -> int:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    with open(RAW_PATH, encoding="utf-8") as f:
        records = json.load(f)

    count = 0
    with open(DOCUMENTS_PATH, "w", encoding="utf-8") as out:
        for rec in records:
            doc = {
                "doc_id": str(rec["id"]),
                "title": rec.get("title", ""),
                "diet": rec.get("diet", ""),
                "period": rec.get("period", ""),
                "lived_in": rec.get("lived_in", ""),
                "length_m": rec.get("length_m", 0),
                "taxonomy": rec.get("taxonomy", ""),
                "named_by": rec.get("named_by", ""),
                "year_named": rec.get("year_named", ""),
                "text": rec["text"].strip(),
            }
            out.write(json.dumps(doc, ensure_ascii=False) + "\n")
            count += 1

    print(f"[ingest] {count} документов → {DOCUMENTS_PATH}")
    return count


if __name__ == "__main__":
    ingest()
