
def build_context(retrieved_chunks):

    context_parts = []

    for i, point in enumerate(retrieved_chunks, start=1):

        payload = point.payload

        document_name = payload.get(
            "document_name", "Unknown Document"
        )

        chunk_index = payload.get(
            "chunk_index", "Unknown"
        )

        content = payload.get("text")

        if not content:
            raise ValueError(
                f"Missing text in retrieved chunk {point.id}. "
                "Check the Qdrant payload structure."
            )

        context_part = f"""
[SOURCE {i}]
Document: {document_name}
Chunk: {chunk_index}

Content:
{content}
"""

        context_parts.append(context_part)

    return "\n\n".join(context_parts)
