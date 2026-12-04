from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.generation.generator import generate_answer

from app.database.cache import (
    get_cached_response,
    set_cached_response
)

router = APIRouter()


class ChatRequest(BaseModel):
    question: str


@router.post("/chat")
def chat(request: ChatRequest):
    try:
        # Step 1: Check Redis cache
        cached_result = get_cached_response(
            request.question,
            top_k=3
        )

        if cached_result is not None:
            return {
                "question": request.question,
                "answer": cached_result["answer"],
                "sources": cached_result["sources"],
                "cached": True
            }

        # Step 2: Cache miss - run existing RAG pipeline
        result = generate_answer(
            query=request.question,
            top_k=3
        )

        # Step 3: Save result in Redis
        set_cached_response(
            request.question,
            result,
            top_k=3
        )

        return {
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"],
            "cached": False
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )