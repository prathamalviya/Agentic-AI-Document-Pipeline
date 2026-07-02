# 🤖 Agentic AI Document Processing Pipeline
An end-to-end **Agentic AI Document Processing Pipeline** that automates document ingestion, text extraction, semantic retrieval, and question answering using a multi-agent architecture, Retrieval-Augmented Generation (RAG), ChromaDB, and multiple Large Language Models (Llama, Mistral, and Qwen).

## Features
- Multi-Agent Architecture
- Universal Document Processing
- Supports PDF, DOCX, TXT, CSV, Excel, PPT, and Images
- OCR for image-based documents
- Automatic document chunking
- Embedding generation
- ChromaDB vector database
- Retrieval-Augmented Generation (RAG)
- Multi-LLM Routing (Llama, Mistral, Qwen)
- Prompt Management
- Response Validation
- Streamlit Web Interface

# 📸 Application Screenshots

## 1. Home Page
The application starts with a clean interface where users can upload documents for processing.
![Home Page](assets/home_page.png)

## 2. Document Upload & Processing
The pipeline automatically performs:
- Document upload
- Text extraction
- Document chunking
- Embedding generation
- ChromaDB storage
![Upload Pipeline](assets/upload_pipeline.png)

## 3. Document Preview
After extraction, the document content is displayed for verification before querying.
![Document Preview](assets/document_preview.png)

## 4. Question Answering
Users can ask natural language questions about the uploaded document.
![Question Answering](assets/qa_response.png)

## 5. Structured JSON Output
The system extracts structured information from documents such as:
- Name
- Email
- Phone Number
- Skills
- Organizations
- Dates

and returns it as JSON.
![Structured Output](assets/structured_output.png)

## Project Architecture

```
                    User
                      │
                      ▼
              Streamlit Interface
                      │
                      ▼
             Supervisor Agent
                      │
 ┌────────────┬──────────────┬──────────────┐
 ▼            ▼              ▼              ▼
Routing   Retrieval     Prompt Manager  Validation
Agent      Agent             │            Agent
                │             ▼
                │      Llama / Mistral / Qwen
                └─────────────┬──────────────
                              ▼
                         Final Response
```

## Folder Structure

Agentic-AI-Document-Pipeline/
│
├── agents/
├── llms/
├── prompts/
├── utils/
├── vector_db/
├── tests/
├── data/
│   └── uploads/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env.example
```

## Technologies Used

- Python
- Streamlit
- Groq API
- Llama 3
- Mistral
- Qwen
- ChromaDB
- Sentence Transformers
- LangChain
- OCR (Tesseract)
- Pandas
- OpenPyXL

---

## Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Agentic-AI-Document-Pipeline.git
```

Move into the project

```bash
cd Agentic-AI-Document-Pipeline
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

Mac/Linux

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```text
GROQ_API_KEY=your_api_key
```

Run the application

```bash
streamlit run app.py
```


## Supported File Types
- PDF
- DOCX
- TXT
- CSV
- XLSX
- PPTX
- PNG
- JPG
- JPEG



## Future Improvements
- LangGraph-based multi-agent orchestration
- Hybrid Search (BM25 + Vector Search)
- Conversation Memory
- Document Classification
- Metadata Extraction
- Report Generation (PDF/DOCX)
- Docker Support
- GitHub Actions CI/CD
- Evaluation Dashboard

