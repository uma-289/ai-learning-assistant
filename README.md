
<div align="center">

<img src="docs/banner.png" alt="AI Learning Assistant Banner" width="100%">

# AI Learning Assistant

### Your Personal AI Tutor — Powered by RAG and Gemini

**Transform your study PDFs into an interactive AI-powered learning experience.**

Ask questions, understand difficult concepts, generate summaries, practice MCQs, and prepare revision notes using your own study materials.

<br>

<img src="https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white">
<img src="https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white">
<img src="https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white">
<img src="https://img.shields.io/badge/Google-Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white">
<img src="https://img.shields.io/badge/RAG-Architecture-6C63FF?style=for-the-badge">

<br><br>

**Ask • Understand • Practice • Learn**

</div>

---

## 📌 About the Project

AI Learning Assistant is an intelligent PDF-based learning application built using **Retrieval-Augmented Generation (RAG)** and Google's Gemini AI.

Students often spend considerable time searching through lengthy PDFs to find answers, understand concepts, and prepare for examinations.

This application simplifies that process.

Users can upload their study materials and interact with an AI tutor that retrieves relevant information from the uploaded documents before generating answers.

Instead of simply generating general AI responses, the system uses the user's study material as its knowledge source.

## ✨ Key Features

<table>
<tr>
<td width="50%">

### 📄 Intelligent PDF Processing

- Upload PDF study materials.
- Extract text using PyMuPDF.
- Split content into overlapping chunks.
- Preserve document and page references.

</td>
<td width="50%">

### 💬 AI-Powered PDF Chat

- Ask questions about uploaded documents.
- Get context-aware answers.
- Ask follow-up questions.
- View source references and page numbers.

</td>
</tr>
<tr>
<td width="50%">

### 🧠 AI Study Tools

- Generate document summaries.
- Create multiple-choice questions.
- Generate short-answer questions.
- Prepare revision notes.
- Explain topics in simple English.

</td>
<td width="50%">

### ⚙️ Learning Customization

- Simple explanation mode.
- Detailed explanation mode.
- Exam-answer mode.
- Download generated study material.

</td>
</tr>
</table>

## 🖥️ Application Screenshots

Screenshots of the application will be added here.

<!--
After adding screenshots to docs/screenshots/, uncomment:

### Home Page
<p align="center">
  <img src="docs/screenshots/home.png" width="90%" alt="Application home page">
</p>

### AI PDF Chat
<p align="center">
  <img src="docs/screenshots/chat.png" width="90%" alt="AI PDF chat">
</p>

### AI Study Tools
<p align="center">
  <img src="docs/screenshots/study-tools.png" width="90%" alt="AI study tools">
</p>
-->

## 🏗️ System Architecture

The application uses a Retrieval-Augmented Generation pipeline to retrieve relevant document content and generate answers.

```mermaid
flowchart TD
    A[PDF Upload] --> B[FastAPI Backend]
    B --> C[PDF Text Extraction]
    C --> D[Text Chunking]
    D --> E[Gemini Embeddings]
    E --> F[FAISS Vector Store]

    G[User Question] --> H[Question Embedding]
    H --> I[Similarity Search]
    F --> I

    I --> J[Relevant Document Chunks]
    J --> K[Gemini LLM]
    K --> L[Answer with Source References]
    L --> M[Streamlit Frontend]
```

### 🔍 How the RAG Pipeline Works

| Step | Process | Description |
|---|---|---|
| 1 | PDF Upload | User uploads a study PDF. |
| 2 | Text Extraction | PyMuPDF extracts text from PDF pages. |
| 3 | Chunking | Text is divided into smaller overlapping chunks. |
| 4 | Embeddings | Gemini converts text chunks into numerical vectors. |
| 5 | Vector Storage | FAISS stores the generated embeddings. |
| 6 | Retrieval | Relevant chunks are retrieved using similarity search. |
| 7 | Generation | Gemini generates an answer using retrieved context. |
| 8 | Source References | The application returns document and page references. |

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python 3.13 |
| Frontend | Streamlit |
| Backend | FastAPI |
| LLM | Google Gemini |
| Embedding Model | Gemini Embedding Model |
| Vector Store | FAISS |
| PDF Processing | PyMuPDF |
| Numerical Computing | NumPy |
| API Communication | REST API, Requests |
| Environment Configuration | Python Dotenv |
| Testing | Pytest |

## 📂 Project Structure

```text
ai-learning-assistant/
│
├── backend/
│   ├── __init__.py
│   ├── config.py
│   ├── errors.py
│   ├── pdf_processor.py
│   ├── chunker.py
│   ├── gemini_client.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── llm.py
│   ├── prompts.py
│   ├── rag_pipeline.py
│   ├── schemas.py
│   ├── routes.py
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── app.py
│   ├── api_client.py
│   └── requirements.txt
│
├── tests/
│   └── test_basic.py
│
├── docs/
│   └── banner.png
│
├── .env.example
├── .gitignore
├── .python-version
├── conftest.py
├── requirements.txt
└── README.md
```

## ⚡ Installation and Setup

Follow these instructions to run the application locally.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-learning-assistant.git
cd ai-learning-assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

Use `.env.example` as a reference:

```env
GEMINI_API_KEY=your_gemini_api_key
APP_SECRET=your_long_random_secret
BACKEND_URL=http://127.0.0.1:8000
```

Get your Gemini API key from:

**[Google AI Studio](https://aistudio.google.com/apikey)**

> Never commit your `.env` file or expose your API key publicly.

### 5. Start the Backend

Open the first terminal and execute:

```bash
uvicorn backend.main:app --reload
```

Backend runs at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 6. Start the Frontend

Open a second terminal, activate the virtual environment, and execute:

```bash
python -m streamlit run frontend/app.py
```

Open the application:

`http://localhost:8501`

## 🔌 API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check backend health |
| POST | `/api/documents` | Upload PDF documents |
| GET | `/api/documents` | Retrieve uploaded document names |
| DELETE | `/api/documents` | Remove uploaded documents |
| POST | `/api/chat` | Ask questions about documents |
| POST | `/api/study` | Generate AI study materials |

The `/api` endpoints use an application-secret header and a session ID.

## 🧪 Running Tests

Run the automated tests from the project root:

```bash
pytest -q
```

The tests cover:

- PDF text cleaning.
- Text chunking.
- Document chunk creation.

## 🔐 Current Limitations

- Supports text-based PDFs. OCR for scanned PDFs is not implemented.
- Maximum PDF file size: 10 MB per file.
- Maximum PDF length: 80 pages.
- FAISS vector stores are maintained in memory and are lost when the backend restarts.
- Gemini API quotas and rate limits apply.
- No persistent database or full user authentication system is currently implemented.

## 🔮 Future Improvements

- [ ] Add OCR support for scanned PDFs.
- [ ] Implement persistent vector storage.
- [ ] Support additional document formats.
- [ ] Add user authentication.
- [ ] Store conversation history.
- [ ] Improve multi-document retrieval.
- [ ] Add personalized learning recommendations.
- [ ] Improve study-material generation and evaluation.

## 🎓 Concepts Demonstrated

This project demonstrates practical implementation of:

- Retrieval-Augmented Generation (RAG).
- Large Language Model integration.
- Text embeddings.
- Semantic search.
- Vector similarity search using FAISS.
- REST API development using FastAPI.
- Interactive frontend development using Streamlit.
- PDF processing and text chunking.
- Automated testing using Pytest.

---

<div align="center">

## Built with Python, RAG & Gemini AI

*Turning static study materials into an interactive learning experience.*

**AI Learning Assistant**

</div>
