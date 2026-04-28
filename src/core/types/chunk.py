from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class Chunk:
    id: str
    text: str
    metadata: Dict[str, Any]
    score: float = 0.0
