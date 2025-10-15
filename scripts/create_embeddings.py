"""
Assignment: Create Embeddings from Markdown Documents
Read Markdown files, chunk them, and generate embeddings using Ollama.

TODO: Complete the functions below to:
1. Read Markdown files from data/markdown/
2. Chunk the documents into appropriately-sized pieces
3. Generate embeddings for each chunk using Ollama
4. Save embeddings with metadata for later ingestion
"""

import os
import json
from pathlib import Path
from datetime import datetime
from tqdm import tqdm

# Import helper functions
from utils import get_ollama_client, generate_embeddings_batch


def read_markdown_file(filepath):
    """
    Read a Markdown file and return its contents.
    
    Args:
        filepath (str or Path): Path to the Markdown file
    
    Returns:
        str: Contents of the file, or None if error
    
    TODO: Implement this function
    Hints:
    - Use utf-8 encoding
    - Handle file not found errors
    - Return None on error, not empty string
    """
    pass


def chunk_text(text, chunk_size=1000, overlap=200):
    """
    Split text into overlapping chunks.
    
    Args:
        text (str): Text to chunk
        chunk_size (int): Target size of each chunk in characters
        overlap (int): Number of characters to overlap between chunks
    
    Returns:
        list: List of text chunks
    
    TODO: Implement this function
    Hints:
    - Consider sentence boundaries (don't split mid-sentence)
    - Use overlap to maintain context between chunks
    - Handle edge cases (text shorter than chunk_size)
    - You might want to use textwrap or custom logic
    """
    pass


def create_chunk_metadata(filename, chunk_index, total_chunks, chunk_text):
    """
    Create metadata dictionary for a document chunk.
    
    Args:
        filename (str): Name of the source file
        chunk_index (int): Position of this chunk (0-indexed)
        total_chunks (int): Total number of chunks in document
        chunk_text (str): The actual text content
    
    Returns:
        dict: Metadata dictionary
    
    TODO: Implement this function
    Hints:
    - Include all required fields from Weaviate schema
    - Add timestamp for creation_date
    - Consider what other useful metadata to include
    - Return a dictionary that matches the Weaviate schema
    """
    metadata = {
        'content': chunk_text,
        'filename': filename,
        'chunk_index': chunk_index,
        'total_chunks': total_chunks,
        # TODO: Add more metadata fields
        # 'collection_name': ?,
        # 'document_title': ?,
        # 'author': ?,
        # 'creation_date': ?,
        # 'source_path': ?,
        # 'page_numbers': ?,
        # 'metadata_json': ?
    }
    return metadata


def process_document(markdown_path, ollama_client):
    """
    Process a single Markdown document: read, chunk, and embed.
    
    Args:
        markdown_path (Path): Path to Markdown file
        ollama_client: Ollama client instance
    
    Returns:
        list: List of dictionaries containing chunk metadata and embeddings
              Format: [{'metadata': {...}, 'embedding': [...]}, ...]
    
    TODO: Implement this function
    Steps:
    1. Read the Markdown file
    2. Chunk the text
    3. Generate embeddings for all chunks (use generate_embeddings_batch)
    4. Combine metadata and embeddings
    5. Return list of chunk objects
    """
    pass


def save_embeddings(embeddings_data, output_path):
    """
    Save embeddings and metadata to a JSON file.
    
    Args:
        embeddings_data (list): List of chunk objects with metadata and embeddings
        output_path (str or Path): Path where to save the JSON file
    
    Returns:
        bool: True if successful, False otherwise
    
    TODO: Implement this function
    Hints:
    - Save as JSON for easy loading later
    - Consider file size (embeddings can be large)
    - You might want to save per-document or all together
    """
    pass


def main():
    """
    Main function to process all Markdown files and create embeddings.
    
    TODO: Implement the embedding generation pipeline
    Steps:
    1. Connect to Ollama
    2. Get list of Markdown files
    3. Process each document (read, chunk, embed)
    4. Save embeddings with metadata
    5. Report statistics
    """
    
    # Define directories
    markdown_dir = Path("/workspace/data/markdown")
    embeddings_dir = Path("/workspace/data/embeddings")
    
    # TODO: Create embeddings directory if it doesn't exist
    
    # TODO: Connect to Ollama
    print("Connecting to Ollama...")
    # ollama_client = get_ollama_client()
    
    # TODO: Get list of Markdown files
    
    # TODO: Process each document
    # Hint: Use tqdm for progress tracking
    
    # TODO: Save embeddings
    
    # TODO: Print summary statistics
    print("\nEmbedding generation complete!")


if __name__ == "__main__":
    main()
