from abc import ABC, abstractmethod
from typing import List
from core.types.chunk import Chunk

class Reranker(ABC):
    @abstractmethod
    def rerank(self, query: str, chunks: List[Chunk]) -> List[Chunk]:
        pass
