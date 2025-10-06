# Mock RAG Portfolio

This project demonstrates a multilingual Retrieval-Augmented Generation (RAG) system using FastAPI and the T5 model. It supports document ingestion and querying in multiple languages with production-grade logging, error handling, and deployment configurations.

## Features

- Multilingual document support (English, Spanish, French)
- Document chunking and embedding using T5
- Semantic search for relevant content
- FastAPI endpoint with comprehensive error handling
- Language auto-detection
- Structured logging for production monitoring
- Cross-platform production deployment (Windows/Unix)
- Comprehensive test coverage

## Production Deployment

The system can be deployed in production using either Waitress (Windows) or Gunicorn (Unix-based systems). The appropriate server is automatically selected based on your platform.

### Prerequisites

- Python 3.11+
- Git
- Virtual environment tool

### Production Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd mock-rag-portfolio
```

2. Create and activate a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# OR
.venv\Scripts\activate     # Windows
```

3. Install production dependencies:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

4. Configure environment variables (optional):
```bash
# Linux/Mac
export HOST=0.0.0.0
export PORT=8000
export WORKERS=4  # For Unix systems using Gunicorn

# Windows PowerShell
$env:HOST = "0.0.0.0"
$env:PORT = "8000"
```

5. Ingest initial documents:
```bash
python src/rag/ingest.py --docs demo_documents/multilingual_texts.txt
```

### Running in Production

Start the production server:
```bash
python src/server.py
```

The server will automatically use:
- Waitress on Windows
- Gunicorn on Unix-based systems (with uvicorn workers)

### Development Setup

For development, you can use the uvicorn development server:
```bash
uvicorn src.app:app --reload
```

### Monitoring and Logging

Logs are stored in the `logs/` directory:
- `production.log`: Main application logs (rotated, compressed after 500MB)
- `access.log`: HTTP access logs (Unix/Gunicorn only)
- `error.log`: Error logs (Unix/Gunicorn only)

Logs include:
- Request/response information
- Execution times
- Error details with stack traces
- System health metrics

## API Endpoints

### Query Endpoint
`POST /query`
```json
{
    "question": "Your question in any supported language"
}
```

Response:
```json
{
    "answer": "Generated answer",
    "sources": ["Source documents"]
}
```

### Health Check
`GET /health`
```json
{
    "status": "healthy",
    "timestamp": "2024-03-14T12:00:00Z",
    "version": "1.0.0"
}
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

Run the test suite with coverage report:
```bash
pytest tests/ --cov=src --cov-report=html
```

This will:
- Run all unit tests
- Generate coverage reports
- Create HTML coverage report in `htmlcov/`

## Error Handling

The API implements comprehensive error handling:
- Input validation errors (400)
- Server errors (500)
- Service health status (503)

Error responses include:
```json
{
    "detail": "Error description",
    "error_type": "ErrorClassName",
    "timestamp": "2024-03-14T12:00:00Z"
}
```

## License

[MIT License](LICENSE)