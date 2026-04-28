# Query Time

```mermaidjs
flowchart TD

    A[User Query] --> B[Query Processor]

    B --> C[Embedding Generator]

    C --> D[Retriever Interface]

    D --> E[Vector Store]

    E --> F[Retrieved Chunks]

    F --> G[Reranker]

    G --> H[Top K Chunks]

    H --> I[Context Builder]

    I --> J[Prompt Builder]

    J --> K[LLM Interface]

    K --> L[Generated Answer]

    %% Observability
    B --> M[Logger]
    D --> M
    G --> M
    K --> M

    %% Evaluation
    L --> N[Evaluation Module]

    %% Storage abstraction link
    D --> O[Storage Abstraction Layer]
```

# Ingestion Time

```mermaidjs
flowchart TD

    A[Raw Data Sources] --> B[Ingestion Orchestrator]

    B --> C[Source Connectors]

    C --> D[Raw Documents]

    D --> E[Document Cleaner]

    E --> F[Chunker]

    F --> G[Chunks]

    G --> H[Embedding Generator]

    H --> I[Vector Store Interface]

    I --> J[Vector Database]

    %% Metadata + storage abstraction
    F --> K[Metadata Enricher]

    K --> I

    %% Observability
    B --> L[Logger]
    E --> L
    F --> L
    H --> L

    %% Storage abstraction
    I --> M[Storage Abstraction Layer]
```
