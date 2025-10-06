# Mock RAG Portfolio

This project demonstrates a multilingual Retrieval-Augmented Generation (RAG) system using FastAPI and the MT5 model. It supports document ingestion and querying in multiple languages.

## Features

- Multilingual document support (English, Spanish, French)
- Document chunking and embedding using MT5
- Semantic search for relevant content
- FastAPI endpoint for queries
- Language auto-detection

## Setup

1. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# OR
.venv\Scripts\activate     # Windows
```

2. Install dependencies:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

3. Ingest demo documents:
```bash
python src/rag/ingest.py --docs demo_documents/multilingual_texts.txt
```

4. Start the API server:
```bash
uvicorn src.app:app --reload
```

## Project Structure

```
mock-rag-portfolio/
├── README.md
├── requirements.txt
├── src/
│   ├── app.py                # FastAPI endpoint
│   ├── rag/
│   │   ├── ingest.py         # ingest multilingual docs
│   │   ├── query.py          # query engine
│   │   └── mock_rag.py       # core RAG logic
│   └── utils.py              # helpers
├── tests/
│   ├── test_ingest.py
│   └── test_query.py
├── demo_documents/
│   └── multilingual_texts.txt
└── docs/
    └── architecture.md
```

## Testing

Run the tests using pytest:
```bash
pytest tests/
```