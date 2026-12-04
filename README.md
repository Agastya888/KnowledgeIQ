# KnowledgeIQ

**An AI-powered document question-answering system built using Retrieval-Augmented Generation (RAG).**

KnowledgeIQ allows users to upload documents and ask questions about their contents. It retrieves relevant information from uploaded documents and uses an LLM to generate context-aware answers.

The project combines semantic search, vector embeddings, document processing, and LLM-based generation to build an end-to-end RAG application.

## Features

- **Document Upload:** Supports PDF and DOCX documents.
- **Text Extraction:** Extracts and cleans text from uploaded files.
- **Text Chunking:** Splits documents into smaller overlapping chunks.
- **Semantic Search:** Retrieves relevant document chunks using vector embeddings.
- **Vector Storage:** Stores embeddings and document metadata in Qdrant.
- **AI-Powered Responses:** Uses Groq AI for LLM-based answer generation.
- **Source References:** Returns document names, chunk indices, and retrieval scores.
- **Duplicate Detection:** Uses SHA-256 hashing to identify duplicate documents.
- **Document Management:** Supports listing and deleting uploaded documents.
- **Response Caching:** Uses Redis to cache chat responses.
- **Automated Testing:** Backend components and API endpoints are tested using pytest.

## Tech Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | Vite |
| LLM Provider | Groq AI |
| Embedding Model | Sentence Transformers |
| Embedding Model Name | all-MiniLM-L6-v2 |
| Vector Database | Qdrant |
| Cache | Redis |
| Database Service | PostgreSQL (included in Docker Compose) |
| Document Processing | PyMuPDF, python-docx |
| Text Chunking | LangChain Text Splitters |
| Testing | Pytest |
| Containerization | Docker, Docker Compose |
| Version Control | Git, GitHub |

## Architecture

KnowledgeIQ follows a Retrieval-Augmented Generation pipeline.

```text
             DOCUMENT UPLOAD
                    |
                    v
             TEXT EXTRACTION
                    |
                    v
              TEXT CLEANING
                    |
                    v
              TEXT CHUNKING
                    |
                    v
            EMBEDDING GENERATION
                    |
                    v
             QDRANT VECTOR DB


              USER QUESTION
                    |
                    v
             QUERY EMBEDDING
                    |
                    v
              REDIS CACHE
                    |
              Cache Miss
                    |
                    v
             QDRANT RETRIEVAL
                    |
                    v
             RETRIEVED CHUNKS
                    |
                    v
              CONTEXT BUILDER
                    |
                    v
                GROQ AI
                    |
                    v
             GENERATED ANSWER
                    |
                    v
               USER RESPONSE
```

## Project Structure

```text
KnowledgeIQ/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/
│   │   │       ├── chat.py
│   │   │       └── documents.py
│   │   │
│   │   ├── database/
│   │   │   ├── qdrant_store.py
│   │   │   ├── redis_client.py
│   │   │   └── cache.py
│   │   │
│   │   ├── generation/
│   │   ├── ingestion/
│   │   ├── rag/
│   │   ├── retrieval/
│   │   └── main.py
│   │
│   ├── tests/
│   └── requirements.txt
│
├── frontend/
│
├── docker/
│   └── compose.yaml
│
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or later
- Node.js and npm
- Docker and Docker Compose
- Groq API key

### 1. Clone the repository

```bash
git clone https://github.com/Agastya888/KnowledgeIQ.git
cd KnowledgeIQ
```

### 2. Set up the backend

Create and activate a Python virtual environment.

**Windows:**

```powershell
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r backend/requirements.txt
```

### 3. Configure environment variables

Configure the Groq API credentials and any other required environment variables according to the backend configuration.

Keep API keys and secrets out of version control. Do not commit your `.env` file.

### 4. Start supporting services

Make sure Docker is running.

```bash
docker compose -f docker/compose.yaml up -d
```

### 5. Run the backend

From the project root:

```bash
python -m uvicorn app.main:app --reload --app-dir backend
```

Backend:

`http://localhost:8000`

Interactive API documentation:

`http://localhost:8000/docs`

### 6. Run the frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend:

`http://localhost:5173`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Root endpoint |
| GET | `/health` | Health check |
| POST | `/api/documents/upload` | Upload a document |
| GET | `/api/documents/` | Retrieve uploaded documents |
| DELETE | `/api/documents/{document_name}` | Delete a document |
| POST | `/api/chat` | Ask questions about uploaded documents |

## Running Tests

KnowledgeIQ uses pytest for backend testing.

From the backend directory, run:

```bash
python -m pytest -v
```

For concise output:

```bash
python -m pytest -q
```

Integration tests that require external services or API credentials are separated from the regular test run.

## How It Works

1. Users upload PDF or DOCX documents.
2. The backend extracts and cleans document text.
3. The extracted text is split into overlapping chunks.
4. Sentence Transformers converts the chunks into vector embeddings.
5. Embeddings and metadata are stored in Qdrant.
6. A user submits a question through the application.
7. The system checks Redis for a cached response.
8. If there is no cache hit, the question is converted into an embedding.
9. Qdrant retrieves semantically relevant document chunks.
10. The retrieved information is assembled into context.
11. Groq AI generates an answer using the retrieved context.
12. The answer and source references are returned to the user and cached.

## Future Improvements

Potential improvements include:

- More advanced retrieval and reranking.
- Improved source attribution.
- Support for additional document formats.
- Retrieval evaluation and performance optimization.
- Enhanced conversational capabilities.

## Author

**Agastya Gupta**

GitHub: [Agastya888](https://github.com/Agastya888)

---

*KnowledgeIQ is an AI and software engineering project demonstrating the practical implementation of Retrieval-Augmented Generation, semantic search, vector databases, LLM integration, and backend development.*