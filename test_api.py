from fastapi import FastAPI
from fastapi.testclient import TestClient
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from src.app import app
from src.rag.ingest import ingest

# First ingest the documents
demo_docs = "demo_documents/multilingual_texts.txt"
ingest(demo_docs)

# Create a test client
client = TestClient(app)

# Test the query
response = client.post("/query", 
                      json={"question": "Explain RAG in French"})

print("Status Code:", response.status_code)
print("Response:", response.json())