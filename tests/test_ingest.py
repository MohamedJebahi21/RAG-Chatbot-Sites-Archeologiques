import pytest

from ingest import DocumentIngester


@pytest.fixture
def ingester():
    # Skip __init__, which loads the embedding model and opens ChromaDB.
    ing = DocumentIngester.__new__(DocumentIngester)
    ing.chunk_size = 600
    ing.chunk_overlap = 150
    return ing


def test_chunks_respect_size_and_keep_metadata(ingester):
    text = ("Carthage fut fondée par les Phéniciens. " * 80).strip()
    chunks = ingester.chunk_text(text, {"site": "Carthage"})
    assert len(chunks) > 1
    for i, chunk in enumerate(chunks):
        assert 100 <= len(chunk["text"]) <= 600
        assert chunk["metadata"]["site"] == "Carthage"
        assert chunk["metadata"]["chunk_id"] == i


def test_chunks_end_on_sentence_boundary(ingester):
    text = ("Dougga est un site romain. " * 60).strip()
    for chunk in ingester.chunk_text(text, {})[:-1]:
        assert chunk["text"].endswith(".")


def test_short_text_is_skipped(ingester):
    assert ingester.chunk_text("Trop court.", {}) == []


@pytest.mark.parametrize(
    "filename,site",
    [
        ("doc_001_Carthage.txt", "Carthage"),
        ("doc_004_Dougga.txt", "Dougga"),
        ("doc_009_El_Djem.txt", "El Jem"),
        ("doc_016_Sbeitla.txt", "Sbeitla"),
        ("doc_099_unknown.txt", None),
    ],
)
def test_site_from_filename(ingester, filename, site):
    assert ingester._guess_site_from_filename(filename) == site


def test_source_and_period_guesses(ingester):
    assert ingester._guess_source_from_filename("doc_002_Wikidata_Carthage.txt") == "Wikipédia"
    assert ingester._guess_period_from_content("Une ville punique") == "Époque punique"
    assert ingester._guess_period_from_content("Rien de précis") is None
