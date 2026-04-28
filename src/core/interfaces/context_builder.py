from abc import ABC, abstractmethod
from typing import List
from core.types.chunk import Chunk

class ContextBuilder(ABC):
    @abstractmethod
    def build(self, chunks: List[Chunk]) -> str:
        pass
