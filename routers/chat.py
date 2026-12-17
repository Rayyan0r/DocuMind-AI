from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel, Field, ConfigDict

import os
import uuid
import traceback

from src.llm import generate_response
from src.pdf_loaders import extract_text, extract_pages
from src.text_splitter import split_text
from src.embeddings import generate_embeddings
from src.vector_store import create_vector_store, search_vector_store


router = APIRouter()

# Document storage
documents = {}

# Upload folder
UPLOAD_DIR = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "uploads"
)

os.makedirs(UPLOAD_DIR, exist_ok=True)

# Maximum PDF size: 10 MB
MAX_FILE_SIZE = 10 * 1024 * 1024


# Create chunks while preserving PDF page numbers
def create_document_chunks(pdf_path):

    pages = extract_pages(pdf_path)

    all_chunks = []
    chunk_metadata = []

    for page in pages:

        page_number = page["page_number"]
        page_text = page["text"]

        page_chunks = split_text(page_text)

        for chunk in page_chunks:

            all_chunks.append(chunk)

            chunk_metadata.append({
                "page_number": page_number
            })

    return all_chunks, chunk_metadata


# Recover previously uploaded documents
def load_existing_documents():

    for filename in os.listdir(UPLOAD_DIR):

        if not filename.lower().endswith(".pdf"):
            continue

        file_path = os.path.join(UPLOAD_DIR, filename)

        try:
            # Recover document ID
            document_id = os.path.splitext(filename)[0]

            # Extract PDF text
            pdf_text, total_pages = extract_text(file_path)

            if not pdf_text.strip():
                continue

            # Create page-aware chunks
            chunks, chunk_metadata = create_document_chunks(file_path)

            if not chunks:
                continue

            # Generate embeddings
            embeddings = generate_embeddings(chunks)

            # Rebuild FAISS index
            vector_db = create_vector_store(embeddings)

            # Restore document information
            documents[document_id] = {
                "filename": filename,
                "chunks": chunks,
                "chunk_metadata": chunk_metadata,
                "vector_db": vector_db,
                "total_pages": total_pages
            }

            print(f"Recovered document: {filename}")

        except Exception as e:
            print(f"Could not recover {filename}: {e}")


# Question request model
class QuestionRequest(BaseModel):

    model_config = ConfigDict(str_strip_whitespace=True)

    question: str = Field(min_length=1)
    document_id: str


# Source response model
class SourceResponse(BaseModel):

    filename: str
    page_number: int


# Answer response model
class AnswerResponse(BaseModel):

    answer: str
    sources: list[SourceResponse]


# PDF upload endpoint
@router.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    document_id = str(uuid.uuid4())

    file_content = await file.read(MAX_FILE_SIZE + 1)

    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="PDF must be smaller than 10 MB."
        )

    if not file_content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file."
        )

    file_path = os.path.join(
        UPLOAD_DIR,
        f"{document_id}.pdf"
    )

    try:
        # Save PDF
        with open(file_path, "wb") as buffer:
            buffer.write(file_content)

        # Extract PDF text
        pdf_text, total_pages = extract_text(file_path)

        if not pdf_text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in this PDF."
            )

        # Create page-aware chunks
        chunks, chunk_metadata = create_document_chunks(file_path)

        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="Could not process this document."
            )

        # Generate embeddings
        embeddings = generate_embeddings(chunks)

        # Create FAISS database
        vector_db = create_vector_store(embeddings)

        # Store document information
        documents[document_id] = {
            "filename": os.path.basename(file.filename),
            "chunks": chunks,
            "chunk_metadata": chunk_metadata,
            "vector_db": vector_db,
            "total_pages": total_pages
        }

        return {
            "message": "Document uploaded and processed successfully!",
            "document_id": document_id,
            "filename": os.path.basename(file.filename),
            "total_pages": total_pages,
            "total_chunks": len(chunks)
        }

    except HTTPException:
        if os.path.exists(file_path):
            os.remove(file_path)
        raise

    except Exception as e:
        print("UPLOAD PROCESSING FAILED:")
        traceback.print_exc()

        if os.path.exists(file_path):
           os.remove(file_path)

        raise HTTPException(
        status_code=500,
        detail="Document processing failed."
        )

# Ask question endpoint
@router.post("/ask", response_model=AnswerResponse)
def ask_question(data: QuestionRequest):

    # Find requested document
    document = documents.get(data.document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found. Please upload it again."
        )

    try:
        chunks = document["chunks"]
        chunk_metadata = document["chunk_metadata"]
        vector_db = document["vector_db"]

        # Generate question embedding
        query_embeddings = generate_embeddings([data.question])

        # Retrieve relevant chunks
        k = min(3, len(chunks))

        distances, indices = search_vector_store(
            vector_db,
            query_embeddings,
            k=k
        )

        # Get relevant chunks
        valid_indices = [
            int(index)
            for index in indices[0]
            if index >= 0
        ]

        relevant_chunks = [
            chunks[index]
            for index in valid_indices
        ]

        # Build context
        context = "\n".join(relevant_chunks)

        # Collect source pages
        source_pages = set()

        for index in valid_indices:

            page_number = chunk_metadata[index]["page_number"]

            source_pages.add(page_number)

        sources = [
            {
                "filename": document["filename"],
                "page_number": page
            }
            for page in sorted(source_pages)
        ]

        # Generate AI answer
        answer = generate_response(
            data.question,
            context
        )

        # Return answer and sources
        return {
            "answer": answer,
            "sources": sources
        }

    except Exception as e:

        print("Question processing error:", e)

        raise HTTPException(
            status_code=500,
            detail="Something went wrong while generating the answer."
        )