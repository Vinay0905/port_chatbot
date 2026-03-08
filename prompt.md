# Portfolio Chatbot FastAPI Microservice - Development Prompt

## Project Overview
Build a production-ready FastAPI microservice that serves as an AI-powered chatbot for my personal portfolio website. The chatbot answers questions about my skills, projects, and experience using RAG (Retrieval-Augmented Generation) with Gemma 2B LLM.

## Core Requirements

### Functionality
1. **RAG-based Q&A**: Answer portfolio questions by retrieving relevant context from a JSON knowledge base using vector search
2. **Contact Intent Detection**: Identify when users want to hire/contact me and provide appropriate response
3. **Streaming Responses**: Stream tokens in real-time using Server-Sent Events for better UX
4. **Response Caching**: Cache common questions for instant responses
5. **Dynamic Updates**: Support updating knowledge base by rebuilding vector store

### Technical Specifications
- **Framework**: FastAPI with Python 3.10
- **LLM**: Gemma 2B with 4-bit NF4 quantization (via BitsAndBytes)
- **Embeddings**: sentence-transformers/all-MiniLM-L6-v2 (80MB, CPU-optimized)
- **Vector Database**: ChromaDB with disk persistence
- **RAG**: LangChain for orchestration
- **Performance**: Target 1-3 second response time, streaming starts in <0.5s

### API Endpoints
1. `POST /chat` - Regular chat (returns complete response)
2. `POST /chat/stream` - Streaming chat (SSE)
3. `GET /health` - Health check
4. `GET /` - API info

### Request/Response Models
```python
# Request
{
  "message": "What certifications do you have?",
  "conversation_id": "optional-id"
}

# Response
{
  "response": "I hold Azure AI-900 certification...",
  "intent": "general_qa",  # or "contact_request"
  "sources": ["chunk1...", "chunk2..."]
}
```

## Technical Details

### Model Configuration
- **Quantization**: 4-bit NF4 with double quantization
- **Generation**: max_tokens=75, temperature=0.7, top_k=50
- **RAG**: Retrieve k=2 chunks, chunk_size=300, overlap=50
- **Caching**: LRU cache with 100 entry limit

### Knowledge Base Format (portfolio_data.json)
```json
{
  "personal_info": {"name": "...", "title": "...", "bio": "..."},
  "skills": {"programming_languages": [...], "ml_frameworks": [...]},
  "certifications": [{"name": "...", "issuer": "...", "date_obtained": "...", "status": "..."}],
  "projects": [{"title": "...", "description": "...", "tech_stack": [...], "github_url": "..."}],
  "experience": [{"role": "...", "company": "...", "duration": "...", "responsibilities": "..."}],
  "services_offered": [...]
}
```

### Optimization Requirements
1. **Startup**: Pre-load models and create/load vectors once at startup
2. **Vectors**: Persist ChromaDB to disk, load from disk on restart (no re-embedding)
3. **Inference**: Use 4-bit quantization + KV cache for 2x speedup
4. **Streaming**: Use TextIteratorStreamer with background thread
5. **Caching**: MD5 hash lowercase messages as cache keys

### CORS Configuration
Allow origins:
- `https://your-username.github.io` (production portfolio)
- `http://localhost:3000` (local React dev)
- `http://localhost:5173` (local Vite dev)

## Deployment Target
- **Platform**: Hugging Face Spaces with Docker SDK
- **Port**: 7860 (HF Spaces standard)
- **Hardware**: CPU Basic (free tier) - models optimized for CPU
- **Persistence**: ChromaDB stored in `/app/chroma_db`

## Key Implementation Notes

1. **Startup Flow**: Load embeddings → Create/load vector store → Load quantized LLM → Ready
2. **Query Flow**: Check cache → Detect intent → (if Q&A) Retrieve context → Generate with LLM → Cache response
3. **Streaming Flow**: Same as query but yield tokens as generated via SSE
4. **Contact Intent Keywords**: hire, contact, email, schedule, call, meeting, consultation, project, collaborate
5. **Prompt Template**: "Context: {context}\n\nQuestion: {message}\n\nAnswer:"

## Dependencies (requirements.txt)
```
fastapi==0.109.0
uvicorn[standard]==0.27.0
sse-starlette==1.8.2
transformers==4.37.2
torch==2.1.2
accelerate==0.26.1
bitsandbytes==0.42.0
langchain==0.1.6
langchain-community==0.0.20
langchain-huggingface==0.0.1
sentence-transformers==2.3.1
chromadb==0.4.22
pydantic==2.5.3
python-dotenv==1.0.0
```

## Success Criteria
- API responds within 1-3 seconds (non-streaming) or starts streaming within 0.5s
- Cached responses return in <0.01s
- Handles 10-20 concurrent users
- Models load successfully on CPU-only environment
- Vector store persists across container restarts
- Accurate answers based on portfolio data

Build this as a clean, modular FastAPI microservice ready for production deployment on Hugging Face Spaces.