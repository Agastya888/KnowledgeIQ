
from fastapi import FastAPI
from app.api.routes.chat import router as chat_router

# Create FastAPI application
app = FastAPI(
    title="KnowledgeIQ API",
    description="Enterprise Knowledge Intelligence Platform",
    version="1.0.0"
)

# Register chat routes
app.include_router(chat_router, prefix="/api")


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
