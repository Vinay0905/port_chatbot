# Specification: Portfolio Chatbot FastAPI Microservice

## 1. Project Overview
The **Portfolio Chatbot** is a specialized microservice designed to provide intelligent, context-aware responses to visitor inquiries on a personal portfolio website. It leverages Retrieval-Augmented Generation (RAG) to ensure accuracy and maintains a premium, fast user experience through streaming and caching.

## 2. Core Features
- **Intelligent Q&A:** Answers questions about skills, experience, and projects using a curated knowledge base.
- **Intent Detection:** Specifically identifies "contact" or "hire" intents to provide direct call-to-action responses.
- **Real-time Streaming:** Uses Server-Sent Events (SSE) to deliver tokens as they are generated, reducing perceived latency.
- **High-Performance Caching:** MD5-hashed LRU cache for immediate responses to repeated queries.
- **Resource Optimized:** Quantized LLM (Gemma 2B) and optimized embeddings for CPU-only environments (like HF Spaces Free Tier).

## 3. Architecture & Data Flow

### 3.1. System Architecture
```mermaid
graph TD
    User((User)) -->|POST /chat/stream| API[FastAPI Microservice]
    API -->|Check| Cache{LRU Cache}
    Cache -->|Hit| User
    Cache -->|Miss| Intent[Intent Detector]
    
    Intent -->|Contact| ContactRes[Contact Info Response]
    Intent -->|Q&A| RAG[RAG Pipeline]
    
    subgraph RAG_System [RAG Orchestration]
        RAG -->|Search| VectorDB[(ChromaDB)]
        VectorDB -->|Context| LLM[Gemma 2B - 4bit]
        LLM -->|Stream| User
    end
    
    ContactRes --> User
```

### 3.2. Data Pipeline
- **Input:** JSON data (`portfolio_data.json`) extracted from Gatsby content.
- **Embeddings:** `all-MiniLM-L6-v2` (Sentence Transformers).
- **Storage:** Persistent ChromaDB instance on disk.

## 4. Technical Stack
| Component | Technology |
| :--- | :--- |
| **Backend Framework** | FastAPI |
| **Orchestration** | LangChain |
| **LLM** | Gemma 2B (4-bit NF4 Quantization) |
| **Vector DB** | ChromaDB |
| **Embeddings** | sentence-transformers/all-MiniLM-L6-v2 |
| **Deployment** | Docker on Hugging Face Spaces |

## 5. API Enpoints
- `GET /health`: System heartbeat.
- `GET /`: API metadata and status.
- `POST /chat`: Synchronous response (JSON).
- `POST /chat/stream`: Asynchronous token streaming (SSE).

## 6. Constraints & Targets
- **Response Start (Streaming):** < 500ms.
- **Total Response Time (Non-Cached):** 1-3 seconds.
- **Memory Footprint:** < 4GB (to fit HF Spaces Free Tier).
- **Persistence:** Local disk persistence for vector store to avoid re-embedding on restart.
