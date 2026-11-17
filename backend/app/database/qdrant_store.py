from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
from uuid import uuid4
from qdrant_client.models import Filter, FieldCondition, MatchValue
from qdrant_client.models import Distance, VectorParams

'''Think of a Qdrant collection as a table in PostgreSQL,
 but designed specifically to store and search vectors.'''

QDRANT_URL = "http://localhost:6333"

COLLECTION_NAME = "knowledgeiq_documents"

VECTOR_SIZE = 384


def get_qdrant_client():

    client = QdrantClient(url=QDRANT_URL)

    return client


def create_collection():

    client = get_qdrant_client()

    # Check whether collection already exists
    if client.collection_exists(COLLECTION_NAME):
        print("Collection already exists!")
        return

    # Create collection
    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=VECTOR_SIZE,
            distance=Distance.COSINE
        )
    )

    print("Collection created successfully!")

'''uuid4()	Generates a unique ID for each point
payload	Stores the original text and metadata
upsert()	Inserts points or updates existing points with matching IDs
'''
def insert_chunks(chunks, embeddings, document_name, document_hash):

    if document_exists(document_hash):
        print(f"Document already exists: {document_name}")
        return

    client = get_qdrant_client()

    points = []

    for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):

        point = PointStruct(
            id=str(uuid4()),
            vector=embedding.tolist(),
            payload={
                "text": chunk,
                "document_name": document_name,
                "document_hash": document_hash,
                "chunk_index": i
            }
        )

        points.append(point)

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    print(f"Successfully inserted {len(points)} chunks!")

    
#SEMANTIC SEARCH

def search_similar_chunks(query_embedding, limit=3):

    client = get_qdrant_client()

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_embedding.tolist(),
        limit=limit,
        with_payload=True
    )

    return results.points

#DUPLICATE EMBEDDINGS HANDLING

def document_exists(document_hash: str) -> bool:

    client = get_qdrant_client()

    results = client.scroll(
        collection_name=COLLECTION_NAME,
        scroll_filter=Filter(
            must=[
                FieldCondition(
                    key="document_hash",
                    match=MatchValue(value=document_hash)
                )
            ]
        ),
        limit=1,
        with_payload=False,
        with_vectors=False
    )

    points, _ = results

    return len(points) > 0