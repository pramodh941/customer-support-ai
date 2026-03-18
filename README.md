# Customer Support AI Agent (RAG + LangGraph)

## 🚀 Overview

This project implements a **Customer Support AI Agent** that combines:

* Retrieval-Augmented Generation (RAG)
* Tool-based ticket lookup (mock Jira system)
* Agent orchestration using LangGraph
* Local LLM inference (Ollama)

The agent can:

* Answer customer queries
* Retrieve relevant knowledge base articles
* Fetch ticket details using a reference ID
* Generate grounded, context-aware responses

---

## 🧠 Architecture

```
User Query
   ↓
FastAPI (/chat)
   ↓
LangGraph Agent
   ├── Extract Ticket ID
   ├── Fetch Ticket (Tool)
   ├── Retrieve KB (Chroma)
   └── Generate Response (LLM)
   ↓
Response + Sources
```

---

## 🧱 Tech Stack

* **LLM**: Ollama (Phi / Mistral)
* **Embeddings**: sentence-transformers (MiniLM)
* **Vector DB**: Chroma
* **Agent Framework**: LangGraph
* **Backend**: FastAPI
* **Language**: Python

---

## 📂 Project Structure

```
app/
  ├── agent/        # LangGraph workflow
  ├── api/          # FastAPI routes
  ├── rag/          # RAG pipeline (Chroma)
  ├── tools/        # Ticket retrieval
  ├── llm/          # LLM wrapper
data/
  ├── kb/           # Knowledge base
  ├── tickets/      # Mock ticket system
```

---

## ⚙️ Setup Instructions

### 1. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Ollama (Local LLM)

```bash
ollama run phi
```

---

### 4. Ingest Knowledge Base

```bash
python -m scripts.ingest_kb
```

---

### 5. Start API

```bash
uvicorn app.main:app --reload
```

---

## 🧪 Usage

### Swagger UI

```
http://127.0.0.1:8000/docs
```

### Sample Request

```json
{
  "query": "Payment failed for ticket TCKT-123"
}
```

### Sample Response

```json
{
  "response": "Payment failed but amount deducted will be refunded within 5-7 days...",
  "sources": ["payment_failures.txt", "refund_policy.txt"]
}
```

---

## 🧪 Local Testing Scripts

- `notebooks/rag_test.py` → Used to validate RAG retrieval
- `notebooks/agent_test.py` → Used to test end-to-end agent flow before API integration

---

## 🧠 Key Features

### ✅ RAG (Retrieval-Augmented Generation)

* Semantic search using embeddings
* Context grounding to reduce hallucination

### ✅ Tool Integration

* Fetch ticket details via mock system
* Combines structured + unstructured data

### ✅ Agentic Workflow (LangGraph)

* Deterministic execution pipeline
* Modular and debuggable nodes

### ✅ Local LLM

* Runs fully offline via Ollama
* Optimized for low-resource environments

### ✅ Caching

* In-memory LRU cache for LLM responses
* Reduces repeated inference latency

### ✅ Observability

* Logs:

  * Retrieved documents
  * Ticket data
  * Query inputs

---

## 📊 Assumptions

* Ticket system is mocked via JSON
* Knowledge base is static text documents
* No authentication or multi-user support
* Single-turn interaction (no long memory)

---

## 🔮 Future Improvements

* Redis-based caching (persistent)
* Streaming responses
* UI (chat interface)
* Multi-turn conversation memory
* Re-ranking for better retrieval
* Deployment with Docker

---

## 🎥 Demo

A demo video is included in the `/demo` folder showing:

* Query without ticket
* Query with ticket
* Grounded response with sources

---

## 💡 Design Rationale

* Used **LangGraph** for deterministic control over agent flow
* Combined **RAG + tools** for hybrid reasoning
* Chose **lightweight LLM (Phi)** for performance on limited hardware
* Focused on **grounded responses over generative creativity**

---

## 🧑‍💻 Author

Pramodh Reddy