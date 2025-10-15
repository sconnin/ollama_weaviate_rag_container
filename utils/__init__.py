"""
Utils Package
Helper modules for RAG application.
"""

from .weaviate_client import (
    get_weaviate_client,
    create_document_collection,
    get_collection,
    delete_collection,
    get_collection_stats
)

from .ollama_client import (
    get_ollama_client,
    generate_embedding,
    generate_embeddings_batch,
    query_llm,