import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.generator import generate_answer


def test_positive_query_returns_answer():
    result = generate_answer("carnivore theropod predator")
    assert result["refused"] is False
    assert len(result["sources"]) > 0
    assert result["answer"] != ""


def test_negative_query_is_refused():
    result = generate_answer("how to cook spaghetti carbonara")
    assert result["refused"] is True
    assert result["sources"] == []


def test_answer_has_required_keys():
    result = generate_answer("armored dinosaur")
    assert "answer" in result
    assert "sources" in result
    assert "refused" in result


def test_sources_have_score():
    result = generate_answer("herbivore sauropod")
    if not result["refused"]:
        for src in result["sources"]:
            assert "score" in src
            assert src["score"] > 0


def test_negative_cooking_query():
    result = generate_answer("recipe pasta bolognese")
    assert result["refused"] is True
