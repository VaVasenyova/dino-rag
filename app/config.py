from pathlib import Path

# Пути
DATA_DIR = Path("data")
RAW_PATH = DATA_DIR / "raw/datasets.json"
PROCESSED_DIR = DATA_DIR / "processed"
INDEX_DIR = DATA_DIR / "index"

DOCUMENTS_PATH = PROCESSED_DIR / "documents.jsonl"
CHUNKS_PATH = PROCESSED_DIR / "chunks.jsonl"
VECTORIZER_PATH = INDEX_DIR / "vectorizer.pkl"
MATRIX_PATH = INDEX_DIR / "matrix.npz"

# Параметры чанкинга
CHUNK_SIZE = 40      # слов в чанке
CHUNK_OVERLAP = 10   # перекрытие

# Поиск
TOP_K = 3

# Порог релевантности (ниже = отказ)
RELEVANCE_THRESHOLD = 0.05
