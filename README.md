# DocuMind AI 📄🤖
### AI-Powered PDF Question Answering System Using Retrieval-Augmented Generation (RAG)

DocuMind AI is an AI-powered PDF chatbot that allows users to upload PDF documents and ask questions about their contents using natural language.

It uses **Retrieval-Augmented Generation (RAG)** to retrieve relevant information from uploaded documents and generate context-aware answers with source page references.

Instead of manually searching through lengthy PDF files, users can simply ask questions and receive relevant answers.

---

## 🚀 Live Application

**Backend API:**  
https://documind-ai-zc06.onrender.com/

**API Documentation:**  
https://documind-ai-zc06.onrender.com/docs

The frontend is built with Streamlit and communicates with the deployed FastAPI backend.

---

## ✨ Key Features

- **PDF Upload:** Upload PDF documents through the application.
- **Multiple Document Support:** Upload and work with multiple documents.
- **Text Extraction:** Extract text from PDF documents using PyPDF.
- **Intelligent Text Chunking:** Divide extracted text into smaller, manageable chunks.
- **Text Embeddings:** Generate semantic embeddings using Google's Gemini Embedding API.
- **Vector Database:** Store and search document embeddings using FAISS.
- **AI-Powered Question Answering:** Generate answers using the Groq API and an LLM.
- **Semantic Search:** Retrieve document sections relevant to the user's question.
- **Source Citations:** Display relevant source page references with generated answers.
- **Context-Aware Responses:** Generate answers using retrieved document information.
- **Fallback Responses:** Indicate when the requested information cannot be found in the document.
- **Interactive Interface:** Chat with uploaded documents through a Streamlit frontend.

## 📸 Application Screenshots

### Application Interface
![DocuMind AI Application](screenshots/Application%20Interface.png)

### PDF Document Upload
![PDF Upload](screenshots/PDF%20Document%20Upload.png)

### AI-Powered Question Answering
![AI Question Answering](screenshots/AI-Powered%20Question%20Answering.png)

---

## 🛠️ Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Backend | FastAPI |
| PDF Processing | PyPDF |
| Text Splitting | LangChain Text Splitters |
| Embedding Model | Gemini Embedding API (`gemini-embedding-001`) |
| Vector Database | FAISS |
| LLM Integration | Groq API |
| LLM Model | `openai/gpt-oss-120b` |
| Numerical Processing | NumPy |
| API Communication | REST API |
| Testing | Pytest |
| Version Control | Git & GitHub |
| Backend Deployment | Render |
| Frontend Deployment | Streamlit Community Cloud |

---

## 🧠 How It Works

DocuMind AI follows a Retrieval-Augmented Generation (RAG) architecture.

### Document Processing Workflow

1. The user uploads a PDF document.
2. PyPDF extracts text from the document.
3. The extracted text is divided into smaller chunks using LangChain's Recursive Character Text Splitter.
4. Gemini generates numerical embeddings for the text chunks.
5. FAISS stores the embeddings in a vector index.

### Question Answering Workflow

1. The user enters a question through the Streamlit interface.
2. The question is converted into an embedding using Gemini.
3. FAISS searches for the most relevant document chunks.
4. The retrieved chunks are passed as context to the Groq LLM.
5. The LLM generates an answer based on the retrieved context.
6. The application displays the answer along with relevant source page references.

### RAG Architecture

```text
             USER
               |
               v
       Upload PDF Document
               |
               v
        PDF Text Extraction
               |
               v
          Text Chunking
               |
               v
       Gemini Embeddings
               |
               v
        FAISS Vector Store
               |
               |
         USER QUESTION
               |
               v
       Question Embedding
               |
               v
       FAISS Similarity Search
               |
               v
       Retrieve Relevant Chunks
               |
               v
          Groq LLM
               |
               v
       Context-Based Answer
               |
               v
       Answer + Source Pages
```

---

## 📁 Project Structure

```text
DOCUMIND.AI/
│
├── data/
│   └── sample.pdf
│
├── uploads/
│   └── .gitkeep
│
├── routers/
│   ├── __init__.py
│   └── chat.py
│
├── src/
│   ├── __init__.py
│   ├── pdf_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── llm.py
│
├── tests/
│   └── test_api.py
│
├── api.py
├── app.py
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

### Folder and File Description

| File / Folder | Description |
|---|---|
| `data/` | Contains sample PDF documents. |
| `uploads/` | Stores uploaded PDF documents. |
| `routers/` | Contains FastAPI chat and document upload routes. |
| `src/pdf_loader.py` | Extracts text and page information from PDFs. |
| `src/text_splitter.py` | Splits extracted text into smaller chunks. |
| `src/embeddings.py` | Generates embeddings using Gemini. |
| `src/vector_store.py` | Creates and searches the FAISS vector index. |
| `src/llm.py` | Handles LLM integration and answer generation. |
| `api.py` | Initializes the FastAPI backend. |
| `app.py` | Contains the Streamlit frontend. |
| `main.py` | Provides a script for testing the RAG pipeline. |
| `tests/` | Contains API tests. |
| `requirements.txt` | Lists project dependencies. |
| `.env` | Stores API keys and environment variables. |

---

## ⚙️ Installation and Setup

Follow these steps to run DocuMind AI locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Rayyan0r/DocuMind-AI.git
```

### 2. Navigate to the Project Directory

```bash
cd DocuMind-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your API keys:

```env
GEMINI_API_KEY=your_gemini_api_key
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder values with your own API keys.

**Important:** Never upload your `.env` file or expose your API keys on GitHub.

### 6. Run the FastAPI Backend

Open the first terminal and execute:

```bash
uvicorn api:app --reload
```

The backend will run at:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 7. Run the Streamlit Frontend

Open a second terminal, activate the virtual environment and execute:

```bash
streamlit run app.py
```

The Streamlit application will open in your browser.

You can now upload PDF documents and start asking questions.

---

## 🔌 API Endpoints

The FastAPI backend provides the following endpoints:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome endpoint |
| GET | `/about` | About endpoint |
| GET | `/contact` | Contact endpoint |
| POST | `/chat/documents/upload` | Upload and process a PDF document |
| POST | `/chat/ask` | Ask questions about an uploaded document |

### Document Upload

The upload endpoint accepts a PDF document and processes it through the document ingestion pipeline.

It returns information including:

- Document ID
- Filename
- Total pages
- Total chunks

### Ask Questions

The question-answering endpoint accepts a question and its associated document ID.

It returns:

- AI-generated answer
- Relevant source page references

---

## 🧪 Testing

The project uses Pytest for API testing.

Run the following command from the project root:

```bash
pytest
```

---

## ☁️ Deployment

DocuMind AI uses separate services for its frontend and backend.

| Component | Platform |
|---|---|
| Frontend | Streamlit Community Cloud |
| Backend API | Render |
| Source Code | GitHub |

The Streamlit frontend communicates with the FastAPI backend through HTTP requests.

---

## ⚠️ Current Limitations

- Gemini embedding API usage is subject to API rate limits and quotas.
- Processing large PDF documents may require considerable time and API quota.
- Render's free-tier filesystem is ephemeral, so uploaded files may not survive service restarts or redeployments.
- The current version does not include user authentication or access control.
- Large-scale document processing and production-level storage have not yet been implemented.

---

## 🔮 Future Improvements

Some planned improvements include:

- Integrating local embedding models using FastEmbed.
- Improving processing speed for large PDF documents.
- Implementing persistent cloud storage.
- Adding user authentication and document access control.
- Improving error handling and API testing.
- Optimizing retrieval accuracy.
- Adding document management features.

---

## 👨‍💻 Author

**Rayyan Khan**

B.Tech in Computer Science  
Specialization: Data Science and Artificial Intelligence

GitHub: [Rayyan0r](https://github.com/Rayyan0r)

---

## 📌 Project Summary

DocuMind AI demonstrates the practical implementation of Retrieval-Augmented Generation (RAG) by combining document processing, semantic embeddings, vector search and Large Language Models.

The project provides an interactive way to retrieve information from PDF documents and generate context-aware answers with source page references.

