# 🤖 Agentic AI Document Processing Pipeline

An intelligent **Agentic AI Document Processing Pipeline** built using Python, Streamlit, ChromaDB, and open-source Large Language Models (Llama, Mistral, and Qwen).

The system uses multiple autonomous AI agents that collaborate to automatically ingest, validate, extract, index, retrieve, and summarize information from different document formats.

---

# 🚀 Features

✅ Multi-Agent Architecture

- Ingestion Agent
- Extraction Agent
- Routing Agent
- Validation Agent
- RAG Agent

✅ Supports Multiple Document Types

- PDF
- DOCX
- TXT
- CSV
- Images (OCR Ready)

✅ Retrieval-Augmented Generation (RAG)

✅ Chroma Vector Database

✅ Semantic Search

✅ Open Source LLM Support

- Llama
- Mistral
- Qwen

✅ Prompt Engineering

✅ Streamlit User Interface

✅ Modular Project Structure

---

# 📂 Project Structure

```
AGENTIC-AI-DOC-PIPELINE
│
├── agents/
│   ├── ingestion_agent.py
│   ├── extraction_agent.py
│   ├── rag_agent.py
│   ├── routing_agent.py
│   └── validation_agent.py
│
├── benchmark/
│   └── model_evaluator.py
│
├── data/
│   └── uploads/
│
├── llms/
│   ├── llama.py
│   ├── mistral.py
│   └── qwen.py
│
├── prompts/
│   ├── extraction_prompt.py
│   ├── summary_prompt.py
│   └── validation_prompt.py
│
├── utils/
│   ├── file_loader.py
│   └── text_chunker.py
│
├── vector_db/
│   └── chroma_store.py
│
├── app.py
├── requirements.txt
├── .env
└── README.md
```

---

# 🏗️ System Architecture

```
             User Uploads Document
                     │
                     ▼
          Ingestion Agent
                     │
                     ▼
          Routing Agent
                     │
       ┌─────────────┴─────────────┐
       ▼                           ▼
Extraction Agent          Validation Agent
       │                           │
       └─────────────┬─────────────┘
                     ▼
              Text Chunking
                     │
                     ▼
           Embedding Generation
                     │
                     ▼
             Chroma Vector Store
                     │
                     ▼
                 RAG Agent
                     │
                     ▼
              Open Source LLM
                     │
                     ▼
          AI Generated Response
```

---

# 🧠 AI Agents

## 📥 Ingestion Agent

Responsible for:

- Detecting uploaded files
- Loading documents
- Preparing documents for processing

---

## 📄 Extraction Agent

Extracts textual information from

- PDF
- DOCX
- TXT
- Images (OCR)

---

## 🧭 Routing Agent

Determines

- File type
- Processing workflow
- Appropriate extraction strategy

---

## ✅ Validation Agent

Ensures

- Successful extraction
- Document integrity
- Quality checks
- Missing content detection

---

## 🔍 RAG Agent

Responsible for

- Embedding generation
- Semantic retrieval
- Context creation
- Sending retrieved context to the LLM

---

# 🤖 Supported LLMs

The application supports interchangeable open-source models.

- Llama
- Mistral
- Qwen

Each model is isolated in the **llms/** directory for easy extension.

---

# 🗂️ Vector Database

The project uses

**ChromaDB**

Features

- Stores embeddings
- Semantic similarity search
- Fast retrieval
- Persistent storage

---

# 📦 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend |
| Streamlit | Web Application |
| ChromaDB | Vector Database |
| Sentence Transformers | Embeddings |
| LangChain | RAG Components |
| Hugging Face | Embedding Models |
| Groq API | LLM Inference |
| PyPDF | PDF Parsing |
| python-docx | DOCX Parsing |
| Pillow | Image Processing |
| pytesseract | OCR |
| Pandas | Data Processing |

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/Agentic-AI-Doc-Pipeline.git

cd Agentic-AI-Doc-Pipeline
```

---

## Create Virtual Environment

Mac/Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file

```env
GROQ_API_KEY=your_api_key
```

---

## Run

```bash
streamlit run app.py
```

---

# 🔄 Workflow

```
Upload Document

↓

Ingestion Agent

↓

Routing Agent

↓

Extraction Agent

↓

Validation Agent

↓

Chunk Text

↓

Generate Embeddings

↓

Store in ChromaDB

↓

Retrieve Relevant Context

↓

LLM Processing

↓

Final Response
```

---

# 💬 Example Questions

- Summarize this document.
- Extract key information.
- List important dates.
- Find contact details.
- Generate a concise summary.
- Explain this document.
- What are the main findings?
- Retrieve specific sections.

---

# 📊 Benchmarking

The project includes a benchmarking module for evaluating different LLMs.

Current supported evaluation:

- Response Quality
- Accuracy
- Latency
- Model Comparison

---

# 📈 Future Improvements

- Multi-document chat
- Hybrid Search (BM25 + Vector Search)
- Agent Memory
- Citation Generation
- PDF Highlighting
- FastAPI Backend
- Docker Deployment
- Kubernetes Deployment
- Multi-modal LLM Support
- Knowledge Graph Generation

---

# 🎯 Applications

- Resume Analysis
- Enterprise Search
- Healthcare Records
- Legal Documents
- Financial Reports
- Research Papers
- HR Documents
- Insurance Claims
- Invoice Processing
- Contract Analysis

---
