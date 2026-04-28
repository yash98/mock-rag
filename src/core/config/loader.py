import json
from core.config.schema import PipelineConfig


def load_config(path: str) -> PipelineConfig:
    with open(path, "r") as f:
        data = json.load(f)

    return PipelineConfig(**data)