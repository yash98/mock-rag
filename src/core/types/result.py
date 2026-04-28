from dataclasses import dataclass
from typing import List
from core.types.chunk import Chunk

@dataclass
class Result:
    query: str
    chunks: List[Chunk]
    answer: str
