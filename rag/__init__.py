"""
RAG-модуль: векторная база знаний для верификации математических доказательств.
Содержит загрузку данных, индексацию и поиск по определениям, аксиомам и теоремам.
"""

from rag.config import RAGConfig
from rag.loader import load_knowledge_from_path
from rag.vector_store import VectorStore
from rag.embedder import Embedder

__all__ = [
    "RAGConfig",
    "load_knowledge_from_path",
    "VectorStore",
    "Embedder",
]
