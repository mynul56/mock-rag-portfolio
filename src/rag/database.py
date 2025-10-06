import os

class DBSingleton:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.docs = []
            cls._instance.embeddings = None
            from sklearn.feature_extraction.text import TfidfVectorizer
            cls._instance.vectorizer = TfidfVectorizer()
        return cls._instance
    
    def upsert(self, texts):
        self.docs.extend(texts)
        self.embeddings = self.vectorizer.fit_transform(self.docs)
        
    def query(self, text, top_k=3):
        if not self.docs:
            return []
        query_vec = self.vectorizer.transform([text])
        from sklearn.metrics.pairwise import cosine_similarity
        similarities = cosine_similarity(query_vec, self.embeddings).flatten()
        top_indices = similarities.argsort()[-top_k:][::-1]
        return [self.docs[i] for i in top_indices]

db = DBSingleton()