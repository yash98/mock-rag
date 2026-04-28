from dataclasses import dataclass
from typing import Dict, Any

@dataclass
class Query:
    text: str
    metadata: Dict[str, Any] = None
