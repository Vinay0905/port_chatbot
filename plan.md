# Master Plan: Portfolio Chatbot Microservice

This document serves as the "source of truth" for the development of the AI-powered Portfolio Chatbot. It tracks our vision, technical stack, and step-by-step implementation roadmap.

---

## 🚀 Project Vision
To build a high-performance, production-ready FastAPI microservice that answers questions about Vinay's professional experience using **Retrieval-Augmented Generation (RAG)**. The service is optimized for CPU-only environments (Hugging Face Spaces) and focuses on a "premium feel" through real-time streaming and instant response caching.

### Key Technical Specs
- **LLM**: Google Gemma-2B-it (Instruction Tuned).
- **Quantization**: 4-bit NF4 (via `bitsandbytes`) for low memory footprint (~2.5GB).
- **Orchestration**: LangChain + FastAPI.
- **Vector Search**: ChromaDB (on-disk persistence) + `all-MiniLM-L6-v2` embeddings.
- **Streaming**: Server-Sent Events (SSE) for token-by-token response.

---

## 🛠 Project Roadmap (6 Phases)

### Phase 1: Environment & Project Setup ⏳ (NEXT STEP)
- [ ] Initialize Python 3.10 environment.
- [ ] Install dependencies from the updated `requirements.txt`.
- [ ] Implement foundational API structure (`/health`, `/`).

### Phase 2: Knowledge Base & Vector Store
- [ ] Finalize `portfolio_data.json` (Manually curated info).
- [ ] Implement ChromaDB manager with semantic chunking and persistence.

### Phase 3: Core LLM & Intent Detection
- [ ] Integrate quantized LLM loader.
- [ ] Build intent detection (differentiate between "how to hire" vs "what is your tech stack").
- [ ] Construct the RAG prompt template.

### Phase 4: API & Streaming Integration
- [ ] Implement `POST /chat` and `POST /chat/stream`.
- [ ] Integrate `TextIteratorStreamer` with background threading for non-blocking UI.

### Phase 5: Caching & Performance
- [ ] Implement MD5-hashed LRU Cache for recurring questions.
- [ ] Optimize response latency (target <500ms for first token).

### Phase 6: Docker & Deployment
- [ ] Containerize for Hugging Face Spaces (Port 7860).
- [ ] Final production testing.

---

## 📂 Reference Artifacts
I have generated detailed blueprints which you can find in your brain directory:
- [**System Specification**](file:///Users/mast/.gemini/antigravity/brain/3bdb4377-6b7e-4c4f-ae65-692c2b720022/portfolio_chatbot_spec.md) - Deep dive into tech specs.
- [**Visual Logic Flows**](file:///Users/mast/.gemini/antigravity/brain/3bdb4377-6b7e-4c4f-ae65-692c2b720022/visual_flows.md) - Sequence and architecture diagrams.
- [**Preparation Guide**](file:///Users/mast/.gemini/antigravity/brain/3bdb4377-6b7e-4c4f-ae65-692c2b720022/prep_guide.md) - Data schema and model download guide.

---

## 🏁 Current State of Play
- **Completed**: Architecture design, Tech stack selection, Prep scripts ready.
- **Next Action**: Execute Phase 1 (Setup & Base API).

---

## 📝 Integration Notes
- **UI Integration**: The microservice is backend-only. It will be integrated into the portfolio website via the SSE endpoint.
- **Data Source**: `portfolio_data.json` is the **only** source of knowledge. To update the chatbot's brain, simply edit this file and restart the vector storage.
