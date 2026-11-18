
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.chat import router as chat_router
from app.api.routes.documents import router as documents_router

app = FastAPI(
    title="KnowledgeIQ API",
    description="Enterprise Knowledge Intelligence Platform",
    version="1.0.0"
)

# Allow requests from the Vite frontend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router, prefix="/api")
app.include_router(documents_router, prefix="/api/documents", tags=["Documents"])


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
