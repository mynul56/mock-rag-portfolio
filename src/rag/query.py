import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from src.rag.mock_rag import generate_answer
from src.rag.database import db

def query(question: str, top_k: int = 3):
    context_chunks = db.query(question, top_k=top_k)
    if not context_chunks:
        return {
            'answer': 'No relevant information found. Please make sure you have ingested some documents first.',
            'sources': []
        }
    context = ' '.join(context_chunks)
    answer = generate_answer(question, context)
    return {
        'answer': answer,
        'sources': context_chunks
    }