import pymupdf
from docx import Document
from pathlib import Path

from app.ingestion.text_preprocessor import clean_text


def load_pdf(file_path: str) -> str:
    """Extract text from PDF."""

    extracted_text = ""

    with pymupdf.open(file_path) as doc:
        for page in doc:
            extracted_text += page.get_text() + "\n"

    return extracted_text


def load_docx(file_path: str) -> str:
    """Extract text from DOCX."""

    doc = Document(file_path)

    extracted_text = ""

    for paragraph in doc.paragraphs:
        extracted_text += paragraph.text + "\n"

    return extracted_text


def load_document(file_path: str) -> str:
    """Automatically load PDF or DOCX."""

    extension = Path(file_path).suffix.lower()

    if extension == ".pdf":
        return load_pdf(file_path)

    elif extension == ".docx":
        return load_docx(file_path)

    else:
        raise ValueError(f"Unsupported file format: {extension}")

# PIPELINE

def process_document(file_path: str) -> str:
    """Load and preprocess a document."""

    raw_text = load_document(file_path)

    cleaned_text = clean_text(raw_text)

    return cleaned_text