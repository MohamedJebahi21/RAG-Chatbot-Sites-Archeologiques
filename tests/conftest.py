"""Stub the heavy libraries so tests run without models, ChromaDB or Ollama."""
import sys
import types
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

for name in ("chromadb", "sentence_transformers", "ollama"):
    if name not in sys.modules:
        mod = types.ModuleType(name)
        mod.PersistentClient = object
        mod.SentenceTransformer = object
        mod.list = lambda: {"models": []}
        sys.modules[name] = mod
