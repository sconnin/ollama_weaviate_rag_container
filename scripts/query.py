"""
Assignment: Query RAG System
Implement a complete RAG query pipeline: embed question, search vectors, generate answer.

TODO: Complete the functions below to:
1. Accept a user question from command line
2. Generate embedding for the question
3. Search Weaviate for similar document chunks
4. Pass retrieved context to Mistral for answer generation
5. Display the answer with source citations
"""

import sys
import argparse
from pathlib import Path

# Import helper functions
from utils import (
    get_weaviate_client,
    get_collection,
    get_ollama_client,
    generate_embedding,
    query_llm_with_context
)


def embed_question(question, ollama_client):
    """
    Generate an embedding for the user's question.
    
    Args:
        question (str): User's question text
        ollama_client: Ollama client instance
    
    Returns:
        list: Embedding vector, or None if error
    
    TODO: Implement this function
    Hints:
    - Use the generate_embedding helper function
    - Handle errors gracefully
    - Return None on failure
    """
    pass


def search_similar_chunks(collection, query_vector, top_k=5):
    """
    Search Weaviate for document chunks similar to the query vector.
    
    Args:
        collection: Weaviate collection object
        query_vector (list): Embedding vector of the query
        top_k (int): Number of results to return
    
    Returns:
        list: List of dictionaries containing chunk content and metadata
              Format: [{'content': '...', 'filename': '...', 'score': 0.95, ...}, ...]
    
    TODO: Implement this function
    Hints:
    - Use Weaviate's vector search (near_vector query)
    - Request relevant metadata fields (content, filename, chunk_index, etc.)
    - Include similarity score/distance
    - Return results sorted by relevance
    """
    pass


def format_search_results(results):
    """
    Format search results for display and LLM context.
    
    Args:
        results (list): List of search result dictionaries
    
    Returns:
        tuple: (formatted_context_list, formatted_display_string)
            - context_list: List of content strings for LLM
            - display_string: Formatted string showing sources
    
    TODO: Implement this function
    Hints:
    - Extract just the content for LLM context
    - Create readable display with sources and scores
    - Include filename and chunk information
    """
    pass


def generate_answer(question, context_chunks, ollama_client):
    """
    Generate an answer using the LLM with retrieved context.
    
    Args:
        question (str): User's question
        context_chunks (list): List of relevant text chunks
        ollama_client: Ollama client instance
    
    Returns:
        str: Generated answer
    
    TODO: Implement this function
    Hints:
    - Use query_llm_with_context helper function
    - This helper already formats the prompt appropriately
    - Handle errors gracefully
    """
    pass


def display_results(question, answer, sources_display):
    """
    Display the query results in a formatted way.
    
    Args:
        question (str): Original question
        answer (str): Generated answer
        sources_display (str): Formatted source information
    
    TODO: Implement this function
    Hints:
    - Create clear visual separation
    - Show question, answer, and sources
    - Make it easy to read
    """
    print("\n" + "="*80)
    print("QUESTION:")
    print("-"*80)
    print(question)
    print("\n" + "="*80)
    print("ANSWER:")
    print("-"*80)
    print(answer)
    print("\n" + "="*80)
    print("SOURCES:")
    print("-"*80)
    print(sources_display)
    print("="*80 + "\n")


def main():
    """
    Main function to run a RAG query.
    
    TODO: Implement the complete RAG pipeline
    Steps:
    1. Parse command line arguments (get question)
    2. Connect to Weaviate and Ollama
    3. Embed the question
    4. Search for similar chunks
    5. Generate answer using retrieved context
    6. Display results
    """
    
    # Parse command line arguments
    parser = argparse.ArgumentParser(description='Query the RAG system')
    parser.add_argument('question', type=str, nargs='?', 
                       help='Question to ask the RAG system')
    parser.add_argument('--top-k', type=int, default=5,
                       help='Number of document chunks to retrieve (default: 5)')
    
    args = parser.parse_args()
    
    # TODO: If no question provided, prompt user or show error
    if not args.question:
        print("Error: Please provide a question")
        print("Usage: python query.py 'Your question here'")
        print("   or: python query.py --help")
        sys.exit(1)
    
    question = args.question
    top_k = args.top_k
    
    print(f"Processing query: {question}\n")
    
    # TODO: Connect to services
    print("Connecting to services...")
    # weaviate_client = get_weaviate_client()
    # ollama_client = get_ollama_client()
    # collection = get_collection(weaviate_client, "Documents")
    
    # TODO: Embed the question
    print("Generating question embedding...")
    # query_vector = embed_question(question, ollama_client)
    
    # TODO: Search for similar chunks
    print(f"Searching for top {top_k} relevant chunks...")
    # results = search_similar_chunks(collection, query_vector, top_k)
    
    # TODO: Format results
    # context_chunks, sources_display = format_search_results(results)
    
    # TODO: Generate answer
    print("Generating answer...\n")
    # answer = generate_answer(question, context_chunks, ollama_client)
    
    # TODO: Display results
    # display_results(question, answer, sources_display)
    
    # TODO: Close connections
    # weaviate_client.close()
    
    print("Query complete!")


if __name__ == "__main__":
    main()
