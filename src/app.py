from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sys
import os
import logging
from fastapi.middleware.cors import CORSMiddleware

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from src.rag.query import query
from src.rag.ingest import ingest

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

@app.post('/query', response_model=QueryResponse)
def api_query(req: QueryRequest):
    try:
        return query(req.question)
    except Exception as e:
        logger.error("Error processing query: %s", str(e))
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
def health_check():
    return {"status": "healthy"}