from src.rag import generate_answer
from pydantic import BaseModel
from fastapi import FastAPI, UploadFile, File
from pathlib import Path
import shutil
from src.ingest import main as ingest_document
from utils import load_document
from sentence_transformers import SentenceTransformer
import chromadb
from src.config import (
    DB_PATH,
    COLLECTION_NAME,
    EMBEDDING_MODEL
)

class QueryRequest(BaseModel):
    query: str

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Cost Efficient RAG API"}


@app.post("/query")
def query_rag(request: QueryRequest):

    answer, _, sources = generate_answer(
        request.query
    )

    return {
        "query": request.query,
        "answer": answer,
        "sources": sources
    }

@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...)
):

    save_dir = Path("data/docs")

    save_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    file_path = save_dir / file.filename

    with open(
        file_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    doc = load_document(
        file_path
    )

    client = chromadb.PersistentClient(
        path=DB_PATH
    )

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME
    )

    model = SentenceTransformer(
        EMBEDDING_MODEL
    )

    result = ingest_document(
        doc,
        collection,
        model
    )

    return result