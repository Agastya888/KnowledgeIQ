
from app.retrieval.retriever import retrieve_chunks

from app.generation.context_builder import build_context

from app.generation.prompts import (
    SYSTEM_PROMPT,
    build_user_prompt
)

from app.generation.llm import generate_response


def generate_answer(query: str, top_k: int = 3):

    # Step 1: Retrieve relevant chunks
    retrieved_chunks = retrieve_chunks(
        query,
        top_k=top_k
    )

    if not retrieved_chunks:
        return {
            "answer": "I couldn't find relevant information in the uploaded documents.",
            "sources": []
        }

    # Step 2: Build context
    context = build_context(retrieved_chunks)

    # Step 3: Build complete prompt
    user_prompt = build_user_prompt(
        query=query,
        context=context
    )

    full_prompt = f"""
{SYSTEM_PROMPT}

{user_prompt}
"""

    # Step 4: Generate answer using Gemini
    answer = generate_response(full_prompt)

    # Step 5: Collect source information
    sources = []

    for point in retrieved_chunks:

        payload = point.payload

        sources.append({
            "document_name": payload.get("document_name"),
            "chunk_index": payload.get("chunk_index"),
            "score": point.score
        })

    return {
        "answer": answer,
        "sources": sources
    }
