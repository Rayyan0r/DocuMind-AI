
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from routers.chat import router as chat_router,load_existing_documents
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):

    # Recover previously uploaded PDFs
    load_existing_documents()

    yield


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



app.include_router(chat_router,prefix="/chat",tags=["chat"])




@app.get("/")
def home():
    return {"message": "Welcome to DocuMind AI"}

@app.get("/about")
def about():
    return {"message": "This is DocuMind AI"}

@app.get("/contact")
def contact():
    return {"email": "documind@example.com"}