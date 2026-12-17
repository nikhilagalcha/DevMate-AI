# 🤖 DevMate AI – Multi-Agent Software Development Assistant

DevMate AI is an AI-powered software development assistant that uses multiple specialized AI agents to analyze source code, detect potential bugs, suggest fixes, review code quality, retrieve programming knowledge, and generate AI-powered explanations.

Built with **Python, LangGraph, FastAPI, Google Gemini, RAG, and Streamlit**.

## 🚀 Features

- **Code Analyzer Agent:** Analyzes Python source code, functions, classes, imports, and risky patterns.
- **Bug Detection Agent:** Identifies common coding issues, including mutable default arguments, unsafe `eval()` usage, and bare exception handling.
- **Code Fix Agent:** Provides suggestions to improve problematic code.
- **Code Review Agent:** Reviews coding practices, naming conventions, documentation, and code quality.
- **Research Agent (RAG):** Retrieves relevant information from a programming knowledge base.
- **AI Explanation Agent:** Uses Google Gemini to generate detailed explanations and improvement recommendations.
- **LangGraph Orchestration:** Coordinates multiple agents through an integrated workflow.
- **FastAPI Backend:** Provides REST API endpoints for code analysis and workflow execution.
- **Streamlit Dashboard:** Provides an interactive interface with agent progress and analysis results.

## 🏗️ Architecture

```text
                 User
                  |
                  v
          Streamlit Dashboard
                  |
                  v
             FastAPI
                  |
                  v
          LangGraph Orchestrator
                  |
       +----------+----------+
       |          |          |
       v          v          v
  Code Analyzer Bug Detector Code Fix
       |          |          |
       +----------+----------+
                  |
                  v
            Code Reviewer
                  |
                  v
             Research Agent
                  |
                  v
          RAG Knowledge Base
                  |
                  v
          AI Explanation Agent
                  |
                  v
           Analysis Results
```

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| Agent Orchestration | LangGraph |
| AI Model | Google Gemini |
| RAG | Sentence Transformers, ChromaDB |
| Embeddings | all-MiniLM-L6-v2 |
| Frontend | Streamlit |
| Code Analysis | Python AST |
| Testing | Pytest |
| Version Control | Git, GitHub |

## 📂 Project Structure

```text
DevMate-AI/
│
├── app/
│   ├── agents/
│   ├── core/
│   ├── main.py
│   ├── models/
│   ├── rag/
│   └── services/
│
├── data/
│   └── documents/
│
├── frontend/
│   └── streamlit_app.py
│
├── tests/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/nikhilagalcha/DevMate-AI.git
cd DevMate-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

Keep your `.env` file private. Never upload API keys to GitHub.

### 5. Run the FastAPI backend

```bash
uvicorn app.main:app --reload
```

API URL: http://127.0.0.1:8000

API documentation: http://127.0.0.1:8000/docs

### 6. Run the Streamlit dashboard

Open another terminal:

```powershell
streamlit run frontend/streamlit_app.py
```

## 🔍 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Health check |
| POST | `/analyze-code` | Analyze source code |
| POST | `/detect-bugs` | Detect potential bugs |
| POST | `/run-workflow` | Execute the multi-agent workflow |
| POST | `/run-workflow-stream` | Execute workflow with streaming progress |

## 🧠 RAG Implementation

DevMate AI includes a Retrieval-Augmented Generation pipeline:

1. Load programming documentation from PDF files.
2. Extract and split document text into chunks.
3. Generate vector embeddings using Sentence Transformers.
4. Store embeddings in ChromaDB.
5. Retrieve relevant context based on user questions.
6. Provide retrieved context to the AI explanation workflow.

## 🔐 Safety Considerations

- Code analysis uses Python AST.
- Fix suggestions do not automatically overwrite original source code.
- Testing functionality is intended for trusted local code.
- API keys are stored in environment variables.

## 🎯 Project Objective

The objective of DevMate AI is to demonstrate how multiple specialized AI agents can collaborate to support software development through code analysis, bug detection, code review, knowledge retrieval, and AI-generated explanations.

## 👨‍💻 Author

**Nikhil Agalcha**

GitHub: https://github.com/nikhilagalcha

---

*Developed as an AI-powered software development assistant project.*