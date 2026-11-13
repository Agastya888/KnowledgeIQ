
from fastapi import FastAPI

app = FastAPI(
    title="KnowledgeIQ API",
    description="Enterprise Knowledge Intelligence Platform",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to KnowledgeIQ",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "KnowledgeIQ",
        "version": "1.0.0"
    }
