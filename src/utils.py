import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from itertools import chain
from typing import List

def chunk_text(text: str, chunk_size: int = 500) -> List[str]:
    # Split text into chunks by words
    words = text.split()
    chunks = [' '.join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]
    return chunks

class InMemoryVectorDB:
    def __init__(self):
        self.docs = []
        self.embeddings = None
        self.vectorizer = TfidfVectorizer()

    def upsert(self, texts: List[str]):
        self.docs.extend(texts)
        self.embeddings = self.vectorizer.fit_transform(self.docs)

    def query(self, text: str, top_k: int = 3):
        query_vec = self.vectorizer.transform([text])
        similarities = cosine_similarity(query_vec, self.embeddings).flatten()
        top_indices = similarities.argsort()[-top_k:][::-1]
        return [self.docs[i] for i in top_indices]