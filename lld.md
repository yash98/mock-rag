# Folder Structure

```
src/
│
├── core/
│   ├── interfaces/
│   │   ├── embedder.py
│   │   ├── retriever.py
│   │   ├── reranker.py
│   │   ├── llm.py
│   │   ├── vector_store.py
│   │   ├── chunker.py
│   │   ├── logger.py
│   │   ├── evaluator.py
│   │   └── context_builder.py
│   │
│   ├── types/
│   │   ├── document.py
│   │   ├── chunk.py
│   │   ├── query.py
│   │   ├── result.py
│   │   └── metadata.py
│   │
│   └── config/
│       ├── schema.py
│       └── loader.py
│
├── implementations/
│   ├── embedders/
│   │   └── openai_embedder.py
│   ├── retrievers/
│   │   └── dense_retriever.py
│   ├── rerankers/
│   │   └── basic_reranker.py
│   ├── llms/
│   │   └── openai_llm.py
│   ├── vector_stores/
│   │   ├── faiss_store.py
│   │   └── in_memory_store.py
│   ├── chunkers/
│   │   └── sliding_window.py
│   ├── evaluators/
│   │   ├── retrieval_metrics.py
│   │   └── answer_metrics.py
│   └── logging/
│       └── basic_logger.py
│
├── pipelines/
│   ├── query_pipeline.py
│   └── ingestion_pipeline.py
│
├── builders/
│   └── pipeline_builder.py
│
├── observability/
│   ├── tracing.py
│   └── debug_tools.py
│
├── utils/
│   └── text_utils.py
│
├── examples/
│   └── basic_rag.json
│
└── tests/
    ├── unit/
    └── integration/
```