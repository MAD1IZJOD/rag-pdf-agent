from pathlib import Path

import fitz
from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="RAG PDF Agent",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


@app.get("/")
def root():
    return {"message": "RAG PDF Agent Backend is running"}


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "service": "RAG PDF Agent",
        "version": "0.1.0",
    }


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        return {
            "success": False,
            "message": "Only PDF files are allowed",
        }

    file_path = UPLOAD_DIR / file.filename

    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    # ---------- Extract text ----------
    document = fitz.open(file_path)

    extracted_text = ""

    for page in document:
        extracted_text += page.get_text()

    document.close()

    return {
        "success": True,
        "filename": file.filename,
        "pages": len(fitz.open(file_path)),
        "characters": len(extracted_text),
        "preview": extracted_text[:500],
        "text": extracted_text,
    }