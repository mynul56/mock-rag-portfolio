from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import sys
import os
from pathlib import Path
from loguru import logger
from fastapi.middleware.cors import CORSMiddleware

# Remove default logger and configure loguru
logger.remove()
logger.add(
    sys.stdout,
    colorize=True,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
    level="INFO"
)
logger.add(
    "logs/app.log",
    rotation="500 MB",
    retention="10 days",
    compression="zip",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} - {message}",
    level="DEBUG"
)

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from src.rag.query import query
from src.rag.ingest import ingest

# Ensure logs directory exists
Path("logs").mkdir(exist_ok=True)

app = FastAPI(title="Multilingual RAG API",
             description="A multilingual RAG system using T5 and TF-IDF",
             version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    try:
        # Load initial data
        demo_docs = os.path.join(os.path.dirname(os.path.dirname(__file__)), 
                                "demo_documents", "multilingual_texts.txt")
        if os.path.exists(demo_docs):
            logger.info("Loading demo documents...")
            ingest(demo_docs)
            logger.info("Demo documents loaded successfully")
        else:
            logger.warning("Demo documents not found at: %s", demo_docs)
    except Exception as e:
        logger.error("Error during startup: %s", str(e))
        raise

class QueryRequest(BaseModel):
    question: str

class QueryResponse(BaseModel):
    answer: str
    sources: list[str]

class ErrorResponse(BaseModel):
    detail: str
    error_type: str
    timestamp: str

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    error_detail = str(exc)
    error_type = exc.__class__.__name__
    error_response = ErrorResponse(
        detail=error_detail,
        error_type=error_type,
        timestamp=str(datetime.now(timezone.utc))
    )
    logger.error(f"Global error handler: {error_type} - {error_detail}")
    return JSONResponse(
        status_code=500,
        content=error_response.model_dump()
    )

@app.post('/query', response_model=QueryResponse)
def api_query(req: QueryRequest):
    logger.info(f"Processing query request: {req.question}")
    try:
        result = query(req.question)
        logger.debug(f"Query response: {result}")
        return result
    except ValueError as e:
        logger.warning(f"Invalid query parameter: {str(e)}")
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    except Exception as e:
        logger.error(f"Error processing query: {str(e)}")
        raise HTTPException(
            status_code=500, 
            detail="Internal server error occurred while processing the query"
        )

@app.get("/health")
def health_check():
    try:
        # Add basic health checks here
        return {
            "status": "healthy",
            "timestamp": str(datetime.now(timezone.utc)),
            "version": app.version
        }
    except Exception as e:
        logger.error(f"Health check failed: {str(e)}")
        raise HTTPException(
            status_code=503,
            detail="Service is currently unhealthy"
        )