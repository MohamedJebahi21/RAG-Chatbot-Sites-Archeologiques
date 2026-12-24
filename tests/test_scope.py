import pytest

from rag import RAGSystem


@pytest.fixture
def rag():
    # Skip __init__, which loads the embedding model and connects to ChromaDB and Ollama.
    return RAGSystem.__new__(RAGSystem)


@pytest.mark.parametrize("question", ["bonjour", "Salut, ça va ?", "hello"])
def test_greetings(rag, question):
    assert rag.is_in_scope(question) == "greeting"


@pytest.mark.parametrize(
    "question",
    ["Quand Carthage a-t-elle été fondée ?", "Décris l'amphithéâtre d'El Jem", "Parle-moi de Kerkouane"],
)
def test_archaeology_questions_are_in_scope(rag, question):
    assert rag.is_in_scope(question) is True


def test_off_topic_question_is_rejected(rag):
    assert rag.is_in_scope("Quel est le prix du bitcoin ?") is False
