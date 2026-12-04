
import os
import tempfile
from pathlib import Path
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.database.cache import clear_chat_cache
from app.ingestion.document_loader import process_document
from app.ingestion.text_chunker import chunk_text
from app.ingestion.embeddings import generate_embeddings
from app.ingestion.file_utils import calculate_file_hash
from app.database.qdrant_store import (
    create_collection,
    document_exists,
    document_name_exists,
    delete_document,
    insert_chunks,
    list_documents,
)

router = APIRouter()

ALLOWED_EXTENSIONS = {".pdf", ".docx"}
MAX_FILE_SIZE = 20 * 1024 * 1024  # 20 MB


@router.post("/upload")
def upload_document(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="Filename is missing")

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are supported"
        )

    file_bytes = file.file.read()

    if not file_bytes:
        raise HTTPException(status_code=400, detail="Uploaded file is empty")

    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="File size exceeds 20 MB")

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            suffix=extension,
            delete=False
        ) as temp_file:
            temp_file.write(file_bytes)
            temp_path = temp_file.name

        document_hash = calculate_file_hash(temp_path)

        # Ensure the Qdrant collection exists.
        create_collection()
        
        # Avoid processing an identical document twice.
        if document_exists(file.filename, document_hash):
            return {
                "message": "Document already exists",
                "filename": file.filename,
                "status": "duplicate"
            }

        # Process and prepare the document.
        text = process_document(temp_path)

        if not text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in the document"
            )

        chunks = chunk_text(text)

        if not chunks:
            raise HTTPException(
                status_code=400,
                detail="Could not generate text chunks from the document"
            )

        embeddings = generate_embeddings(chunks)


        # Replace an older document if the filename is already in use.
        if document_name_exists(file.filename):
            delete_document(file.filename)

        insert_chunks(
            chunks=chunks,
            embeddings=embeddings,
            document_name=file.filename,
            document_hash=document_hash
        )
        clear_chat_cache()

        return {
            "message": "Document uploaded and processed successfully",
            "filename": file.filename,
            "chunks": len(chunks),
            "status": "success"
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)


@router.get("/")
def get_documents():
    try:
        return {
            "documents": list_documents()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{document_name}")
def remove_document(document_name: str):
    try:
        if not document_name_exists(document_name):
            raise HTTPException(
                status_code=404,
                detail="Document not found"
            )

        delete_document(document_name)
        clear_chat_cache()

        return {
            "message": "Document deleted successfully",
            "filename": document_name
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
