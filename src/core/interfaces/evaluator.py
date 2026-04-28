from abc import ABC, abstractmethod
from typing import Dict, Any

class Evaluator(ABC):
    @abstractmethod
    def evaluate(self, predictions: Any, ground_truth: Any) -> Dict[str, float]:
        pass
