from src.rag.query import query

def test_query():
    q = 'Explain RAG in French'
    result = query(q)
    assert 'answer' in result
    assert 'sources' in result