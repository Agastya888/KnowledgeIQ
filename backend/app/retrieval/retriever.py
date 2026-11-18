
from app.ingestion.embeddings import generate_query_embedding
from app.database.qdrant_store import search_similar_chunks


def retrieve_chunks(query: str, top_k: int = 3):

    # Generate query embedding
    query_embedding = generate_query_embedding(query)

    # Search Qdrant
    results = search_similar_chunks(
        query_embedding,
        limit=top_k
    )

    return results
