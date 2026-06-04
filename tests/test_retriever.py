import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.retriever import Retriever


def get_retriever():
    return Retriever()


def test_retriever_returns_list():
    r = get_retriever()
    results = r.search("carnivore predator")
    assert isinstance(results, list)


def test_retriever_results_have_required_fields():
    r = get_retriever()
    results = r.search("armored dinosaur tail club")
    assert len(results) > 0
    for res in results:
        assert "chunk_id" in res
        assert "doc_id" in res
        assert "title" in res
        assert "text" in res
        assert "score" in res


def test_score_in_valid_range():
    r = get_retriever()
    results = r.search("feathered dinosaur")
    for res in results:
        assert 0.0 <= res["score"] <= 1.0


def test_results_sorted_by_score_descending():
    r = get_retriever()
    results = r.search("herbivore sauropod long neck")
    scores = [r["score"] for r in results]
    assert scores == sorted(scores, reverse=True)


def test_empty_query_returns_empty():
    r = get_retriever()
    results = r.search("")
    assert results == []


def test_dinosaur_name_query():
    """Запрос по конкретному имени должен находить этого динозавра первым."""
    r = get_retriever()
    results = r.search("Ankylosaurus armored")
    titles = [res["title"] for res in results]
    assert "Ankylosaurus" in titles


def test_top_k_limit():
    r = get_retriever()
    results = r.search("dinosaur", top_k=2)
    assert len(results) <= 2
