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

    if document_exists(document_name,document_hash):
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
        limit=limit * 2,
        with_payload=True
    )

    unique_results = []
    seen_chunks = set()

    for point in results.points:

        key = (
            point.payload["document_name"],
            point.payload["chunk_index"]
        )

        if key not in seen_chunks:
            seen_chunks.add(key)
            unique_results.append(point)

        if len(unique_results) == limit:
            break

    return unique_results

#DUPLICATE EMBEDDINGS HANDLING

def document_exists(document_name: str, document_hash: str) -> bool:
    client = get_qdrant_client()

    results = client.scroll(
        collection_name=COLLECTION_NAME,
        scroll_filter=Filter(
            must=[
                FieldCondition(
                    key="document_name",
                    match=MatchValue(value=document_name)
                ),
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


# SAME DOC WITH DIFFERENT CONTENTS UPDATE HANDLING


def document_name_exists(document_name: str) -> bool:

    client = get_qdrant_client()

    results = client.scroll(
        collection_name=COLLECTION_NAME,
        scroll_filter=Filter(
            must=[
                FieldCondition(
                    key="document_name",
                    match=MatchValue(value=document_name)
                )
            ]
        ),
        limit=1,
        with_payload=False,
        with_vectors=False
    )

    points, _ = results

    return len(points) > 0


def delete_document(document_name: str):

    client = get_qdrant_client()

    client.delete(
        collection_name=COLLECTION_NAME,
        points_selector=Filter(
            must=[
                FieldCondition(
                    key="document_name",
                    match=MatchValue(value=document_name)
                )
            ]
        ),
        wait=True
    )

    print(f"Deleted old chunks for: {document_name}")


#This reads the stored chunk metadata and groups chunks into documents. It returns the filename, hash, and chunk count.

def list_documents():
    client = get_qdrant_client()

    if not client.collection_exists(COLLECTION_NAME):
        return []

    documents = {}
    offset = None

    while True:
        points, next_offset = client.scroll(
            collection_name=COLLECTION_NAME,
            limit=100,
            offset=offset,
            with_payload=True,
            with_vectors=False
        )

        for point in points:
            payload = point.payload or {}

            name = payload.get("document_name")
            document_hash = payload.get("document_hash")

            if not name:
                continue

            key = (name, document_hash)

            if key not in documents:
                documents[key] = {
                    "filename": name,
                    "document_hash": document_hash,
                    "chunks": 0
                }

            documents[key]["chunks"] += 1

        if next_offset is None:
            break

        offset = next_offset

    return list(documents.values())
