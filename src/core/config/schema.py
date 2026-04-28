from pydantic import BaseModel, Field
from typing import Dict, Any, Optional


class BaseComponentConfig(BaseModel):
    type: str = Field(..., description="Implementation type identifier")
    params: Dict[str, Any] = Field(default_factory=dict)


# You *could* specialize these later if needed
class EmbedderConfig(BaseComponentConfig):
    pass


class RetrieverConfig(BaseComponentConfig):
    top_k: Optional[int] = 5


class RerankerConfig(BaseComponentConfig):
    pass


class LLMConfig(BaseComponentConfig):
    temperature: Optional[float] = 0.0
    max_tokens: Optional[int] = 512


class VectorStoreConfig(BaseComponentConfig):
    pass


class ChunkerConfig(BaseComponentConfig):
    chunk_size: int = 512
    overlap: int = 50


class LoggerConfig(BaseComponentConfig):
    level: Optional[str] = "INFO"


class EvaluatorConfig(BaseComponentConfig):
    pass


class ContextBuilderConfig(BaseComponentConfig):
    max_context_length: Optional[int] = 4096


class PipelineConfig(BaseModel):
    embedder: EmbedderConfig
    retriever: RetrieverConfig
    reranker: RerankerConfig
    llm: LLMConfig
    vector_store: VectorStoreConfig
    chunker: ChunkerConfig
    logger: LoggerConfig
    evaluator: EvaluatorConfig
    context_builder: ContextBuilderConfig