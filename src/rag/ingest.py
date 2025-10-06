import argparse
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from src.utils import chunk_text
from src.rag.database import db

def ingest(file_path: str):
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()
    chunks = chunk_text(text)
    db.upsert(chunks)
    print(f"Ingested {len(chunks)} chunks.")

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--docs', required=True, help='Path to demo documents')
    args = parser.parse_args()
    ingest(args.docs)