# RAG Framework Design – Key Questions

## Scope of Abstraction
- What layer are you building? (pipeline, retrieval, full-stack, SDK) - pipeline
- Smallest useful abstraction without limiting flexibility - swap out components change configs of components

## Modularity
- Can users swap embeddings, retrievers, rerankers, LLMs? - yes
- Are components true interfaces or just configs? - true interface with support for making pipeline using json
- Can custom logic be injected easily? - No, not for now

## Retrieval Strategy
- Dense vs sparse vs hybrid retrieval - Abstracted out interface. Start with Dense
- Chunking strategy - Start with sliding window chunking with window size and chunk size as config
- Support for query expansion, rewriting, multi-hop - None right now
- Trade-off: recall vs precision vs latency - driven by choices made and config set by end user

## Ingestion
- Document format - raw text files
- Chunking strategy

## Evaluation
- Retrieval metrics (precision@k, recall@k)
- Answer quality (exact match)
- Built-in or pluggable evaluation tools - Built in

## Observability
- Logging (retrieval results, scores, prompts, outputs)
- Tracing pipeline steps
- Debuggability of failures

## Storage & Infrastructure
- Vector DB support (local vs managed) - abstracted out
- Storage abstraction vs tight coupling - Storage abstraction through function interface

## Target Use Cases
- Define strengths (QA, search, research, etc.)
  - Quick prototyping
  - Reusable & extendible
  - Reliable - thoroughly tested
- Be explicit about limitations
  - Implementing all possible RAG techniques and components
  - SoTA Latency or Performance