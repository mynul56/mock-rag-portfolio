# Multilingual RAG System Architecture

## Overview

This document describes the architecture of the multilingual RAG (Retrieval-Augmented Generation) system. The system is designed to handle documents in multiple languages and provide relevant responses to queries in the same language as the query.

## Components

### 1. Document Ingestion (ingest.py)
- Handles document loading and preprocessing
- Splits documents into manageable chunks
- Generates embeddings using MT5 model
- Stores documents and embeddings in memory

### 2. Query Engine (query.py)
- Processes incoming queries
- Performs language detection
- Retrieves relevant document chunks
- Returns responses in the appropriate language

### 3. Mock RAG System (mock_rag.py)
- Core RAG implementation
- Manages document embeddings
- Performs semantic search
- Handles response generation

### 4. Utilities (utils.py)
- Language detection
- Text chunking
- Tokenization helpers

## Data Flow

1. Document Ingestion:
   ```
   Text File -> Chunking -> MT5 Embeddings -> In-Memory Storage
   ```

2. Query Processing:
   ```
   Query -> Language Detection -> Query Embedding -> Semantic Search -> Response Generation
   ```

## Technical Details

### Models
- MT5-small for multilingual embeddings
- Supports English, Spanish, and French (extensible to other languages)

### API Endpoints
- POST /query: Main query endpoint
- GET /health: Health check endpoint

### Storage
- In-memory storage for demonstration
- Can be extended to use vector databases in production

## Future Improvements

1. Replace mock response generation with a proper LLM
2. Add persistent storage using a vector database
3. Implement more sophisticated language detection
4. Add support for more languages
5. Improve chunking strategy for better context preservation