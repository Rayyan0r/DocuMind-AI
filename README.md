# 📚 DocuMind AI
### AI-Powered PDF Question Answering System Using RAG

DocuMind AI is an AI-powered PDF chatbot that allows users to upload PDF documents and ask questions about their content using natural language.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from documents and generate accurate, context-based answers using a Large Language Model (LLM).

## 🚀 Features

- **PDF Upload:** Upload PDF documents through an interactive interface.
- **Text Extraction:** Extract text from PDF documents using PyPDF.
- **Text Chunking:** Divide extracted text into smaller chunks for efficient processing.
- **Semantic Search:** Find relevant information using vector embeddings.
- **Vector Database:** Store and search document embeddings using FAISS.
- **AI-Powered Answers:** Generate answers using the Groq API.
- **Source Citations:** Display PDF filenames and page numbers used to answer questions.
- **FastAPI Backend:** Handle document uploads and question-answering requests.
- **Streamlit Frontend:** Provide a simple and interactive chatbot interface.
- **Persistent Document Recovery:** Rebuild document indexes from previously uploaded PDFs when the backend restarts.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Frontend interface |
| FastAPI | Backend API |
| PyPDF | PDF text extraction |
| LangChain Text Splitters | Text chunking |
| Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| FAISS | Vector database and similarity search |
| Groq API | Large Language Model inference |
| Pydantic | Data validation |
| Uvicorn | ASGI server |

## 🏗️ Project Architecture

The project follows a Retrieval-Augmented Generation (RAG) architecture.

```text
             PDF DOCUMENT
                   |
                   v
             PDF Extraction
                   |
                   v
              Text Chunking
                   |
                   v
             Text Embeddings
                   |
                   v
             FAISS Vector DB
                   |
                   v
              User Question
                   |
                   v
          Question Embedding
                   |
                   v
          Similarity Search
                   |
                   v
          Relevant Text Chunks
                   |
                   v
           Context + Question
                   |
                   v
              Groq LLM
                   |
                   v
             AI Generated
                 Answer
                   |
                   v
             Source Citations
```

## 📁 Project Structure

```text
DOCUMIND.AI/
│
├── data/
│   └── sample.pdf
│
├── uploads/
│
├── src/
│   ├── pdf_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── llm.py
│
├── routers/
│   └── chat.py
│
├── tests/
│   └── test_api.py
│
├── api.py
├── app.py
├── main.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Rayyan0r/DocuMind-AI.git
```

### 2. Navigate to the Project

```bash
cd DocuMind-AI
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```powershell
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace `your_groq_api_key` with your actual API key.

**Important:** Never share or upload your API key to GitHub.

## ▶️ Run the Application

DocuMind AI requires two terminals to run the backend and frontend.

### Terminal 1: Start FastAPI Backend

```bash
uvicorn api:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

### Terminal 2: Start Streamlit Frontend

```bash
streamlit run app.py
```

Frontend URL:

```text
http://localhost:8501
```

## 💬 How to Use

1. Open DocuMind AI in your browser.
2. Upload a PDF document.
3. Wait for document processing to finish.
4. Enter a question related to your PDF.
5. Receive an AI-generated answer.
6. View the source filename and page numbers.

## 🧠 What I Learned

Through this project, I gained practical experience in:

- Building an end-to-end AI application.
- Understanding Retrieval-Augmented Generation (RAG).
- PDF text extraction and preprocessing.
- Text chunking and overlapping.
- Generating semantic embeddings.
- Vector similarity search using FAISS.
- Integrating Large Language Models through APIs.
- Prompt engineering and reducing hallucinations.
- Building REST APIs using FastAPI.
- Developing interactive applications using Streamlit.
- Managing environment variables and API keys.
- Testing APIs using Pytest.

## 🔮 Future Improvements

- Multiple document selection and management.
- Conversation history.
- Advanced retrieval techniques.
- Hybrid search and reranking.
- User authentication.
- Improved document security.
- Cloud deployment.

## 👨‍💻 Developer

**Rayyan Khan**

B.Tech in Computer Science  
Specialization: Data Science and Artificial Intelligence

GitHub: https://github.com/Rayyan0r

---

⭐ If you find this project interesting, feel free to explore the repository!