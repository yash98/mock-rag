from abc import ABC, abstractmethod
from typing import List
from core.types.chunk import Chunk

class Retriever(ABC):
    @abstractmethod
    def retrieve(self, query_embedding: List[float], top_k: int) -> List[Chunk]:
        pass
