from abc import ABC, abstractmethod
from typing import List
from core.types.chunk import Chunk

class VectorStore(ABC):
    @abstractmethod
    def add(self, embeddings: List[List[float]], chunks: List[Chunk]) -> None:
        pass

    @abstractmethod
    def search(self, query_embedding: List[float], top_k: int) -> List[Chunk]:
        pass
