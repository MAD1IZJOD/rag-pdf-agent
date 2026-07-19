from fastapi import FastAPI

app = FastAPI(
    title="RAG PDF Agent",
    version="0.1.0",
)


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