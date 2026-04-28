from abc import ABC, abstractmethod
from typing import Any, Dict

class Logger(ABC):
    @abstractmethod
    def log(self, event: str, data: Dict[str, Any]) -> None:
        pass
