# Portfolio Chatbot Logic & Flow Diagrams

This document provides a detailed visual breakdown of how the microservice handles user interaction and the internal RAG process.

## 1. High-Level Request Lifecycle
This diagram shows the path a user's message takes from the frontend to the final streamed response.

```mermaid
graph TD
    A[User Message] --> B{In Cache?}
    B -- Yes --> C[Stream Response from Cache]
    B -- No --> D[Intent Detection Engine]
    
    D1{Is Contact Intent?}
    D --> D1
    
    D1 -- Yes --> E[Fetch Static Contact Response]
    D1 -- No --> F[RAG Pipeline]
    
    F --> G[Generate Answer via LLM]
    G --> H[Update Cache]
    G --> I[Stream Tokens to User]
    E --> I
    C --> I
```

## 2. RAG Pipeline Detail
A deep dive into how `portfolio_data.json` is used to generate context-aware answers.

```mermaid
sequenceDiagram
    participant P as portfolio_data.json
    participant V as ChromaDB (Vector Store)
    participant Q as User Query
    participant L as Gemma-2B (LLM)

    Note over P, V: One-time Startup Process
    P->>V: Load JSON -> Chunk -> Embed -> Persist

    Note over Q, L: Interactive Query Process
    Q->>V: Semantic Search (Query Embedding)
    V-->>Q: Return k=2 Relevant Chunks
    Q->>L: Construct Prompt(Chunks + Query)
    L-->>Q: Generate Human-Like Answer
```

## 3. Tech Stack Interaction
How the different libraries work together inside the FastAPI microservice.

| Layer | Responsibility | Technology |
| :--- | :--- | :--- |
| **API** | Endpoint handling, SSE Streaming | FastAPI, uvicorn |
| **Orchestration** | Managing the chain of events | LangChain |
| **Intelligence** | Intent detection & text generation | Gemma-2B (via Transformers) |
| **Memory** | Efficient data retrieval | ChromaDB |
| **Efficiency** | Rapid response for common questions | LRU Cache |
