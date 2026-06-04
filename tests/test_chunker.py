import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.chunker import chunk_document, chunk_documents


SAMPLE_DOC = {
    "doc_id": "1",
    "title": "Tyrannosaurus",
    "diet": "Carnivore",
    "period": "Late Cretaceous",
    "lived_in": "USA",
    "text": " ".join([f"word{i}" for i in range(120)]),
}


def test_chunk_produces_multiple_chunks():
    """Длинный текст должен давать несколько чанков."""
    chunks = chunk_document(SAMPLE_DOC, chunk_size=40, overlap=10)
    assert len(chunks) > 1


def test_chunk_ids_are_unique():
    """chunk_id должны быть уникальны."""
    chunks = chunk_document(SAMPLE_DOC, chunk_size=40, overlap=10)
    ids = [c["chunk_id"] for c in chunks]
    assert len(ids) == len(set(ids))


def test_chunk_inherits_metadata():
    """Каждый чанк должен наследовать doc_id, title, diet."""
    chunks = chunk_document(SAMPLE_DOC)
    for chunk in chunks:
        assert chunk["doc_id"] == SAMPLE_DOC["doc_id"]
        assert chunk["title"] == SAMPLE_DOC["title"]
        assert chunk["diet"] == SAMPLE_DOC["diet"]


def test_short_text_gives_one_chunk():
    """Текст короче chunk_size → один чанк."""
    doc = {**SAMPLE_DOC, "text": "short text only five words"}
    chunks = chunk_document(doc, chunk_size=40, overlap=10)
    assert len(chunks) == 1


def test_chunk_text_not_empty():
    """Ни один чанк не должен быть пустым."""
    chunks = chunk_document(SAMPLE_DOC)
    for chunk in chunks:
        assert chunk["text"].strip() != ""


def test_chunk_documents_multiple():
    """chunk_documents обрабатывает список документов."""
    doc2 = {**SAMPLE_DOC, "doc_id": "2", "title": "Triceratops"}
    all_chunks = chunk_documents([SAMPLE_DOC, doc2])
    doc_ids = {c["doc_id"] for c in all_chunks}
    assert "1" in doc_ids and "2" in doc_ids
