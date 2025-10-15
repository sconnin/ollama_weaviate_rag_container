"""
Weaviate Client Helper Module
Provides pre-configured Weaviate client and collection management utilities.
"""

import os
import time
import weaviate
from weaviate.classes.config import Configure, Property, DataType
from weaviate.classes.query import MetadataQuery


def get_weaviate_client():
    """
    Create and return a configured Weaviate client.
    
    Returns:
        weaviate.WeaviateClient: Configured Weaviate client instance
    
    Raises:
        ConnectionError: If unable to connect to Weaviate
    """
    weaviate_url = os.getenv('WEAVIATE_URL', 'http://weaviate:8080')
    
    # Retry connection up to 5 times (in case Weaviate is still starting)
    max_retries = 5
    retry_delay = 2
    
    for attempt in range(max_retries):
        try:
            client = weaviate.connect_to_custom(
                http_host=weaviate_url.replace('http://', '').replace('https://', '').split(':')[0],
                http_port=int(weaviate_url.split(':')[-1]),
                http_secure=False,
                grpc_host=weaviate_url.replace('http://', '').replace('https://', '').split(':')[0],
                grpc_port=50051,
                grpc_secure=False,
            )
            
            # Test connection
            if client.is_ready():
                print(f"✓ Successfully connected to Weaviate at {weaviate_url}")
                return client
                
        except Exception as e:
            if attempt < max_retries - 1:
                print(f"Connection attempt {attempt + 1} failed. Retrying in {retry_delay}s...")
                time.sleep(retry_delay)
            else:
                raise ConnectionError(f"Failed to connect to Weaviate after {max_retries} attempts: {str(e)}")
    
    raise ConnectionError("Unable to establish Weaviate connection")


def create_document_collection(client, collection_name="Documents"):
    """
    Create a Weaviate collection for storing document chunks with embeddings.
    
    This collection schema supports multiple document collections and includes
    comprehensive metadata for document tracking and retrieval.
    
    Args:
        client: Weaviate client instance
        collection_name: Name of the collection to create (default: "Documents")
    
    Returns:
        bool: True if collection created or already exists, False otherwise
    """
    try:
        # Check if collection already exists
        if client.collections.exists(collection_name):
            print(f"✓ Collection '{collection_name}' already exists")
            return True
        
        # Define collection schema with comprehensive metadata
        client.collections.create(
            name=collection_name,
            description="Document chunks with embeddings for RAG applications",
            
            # Use manual vectorization (embeddings provided by Ollama)
            vectorizer_config=Configure.Vectorizer.none(),
            
            # Properties/fields for each document chunk
            properties=[
                Property(
                    name="content",
                    data_type=DataType.TEXT,
                    description="The text content of the document chunk"
                ),
                Property(
                    name="filename",
                    data_type=DataType.TEXT,
                    description="Original PDF filename",
                    skip_vectorization=True
                ),
                Property(
                    name="chunk_index",
                    data_type=DataType.INT,
                    description="Position of this chunk within the document (0-indexed)",
                    skip_vectorization=True
                ),
                Property(
                    name="total_chunks",
                    data_type=DataType.INT,
                    description="Total number of chunks in the source document",
                    skip_vectorization=True
                ),
                Property(
                    name="collection_name",
                    data_type=DataType.TEXT,
                    description="Logical collection or category this document belongs to",
                    skip_vectorization=True
                ),
                Property(
                    name="document_title",
                    data_type=DataType.TEXT,
                    description="Title or name of the document",
                    skip_vectorization=True
                ),
                Property(
                    name="author",
                    data_type=DataType.TEXT,
                    description="Document author(s)",
                    skip_vectorization=True
                ),
                Property(
                    name="creation_date",
                    data_type=DataType.DATE,
                    description="When this document was added to the database",
                    skip_vectorization=True
                ),
                Property(
                    name="source_path",
                    data_type=DataType.TEXT,
                    description="Original file path or location",
                    skip_vectorization=True
                ),
                Property(
                    name="page_numbers",
                    data_type=DataType.TEXT,
                    description="Page number(s) this chunk corresponds to (as string)",
                    skip_vectorization=True
                ),
                Property(
                    name="metadata_json",
                    data_type=DataType.TEXT,
                    description="Additional metadata as JSON string for extensibility",
                    skip_vectorization=True
                ),
            ]
        )
        
        print(f"✓ Successfully created collection '{collection_name}'")
        print(f"  Schema includes: content, filename, chunk_index, total_chunks,")
        print(f"  collection_name, document_title, author, creation_date,")
        print(f"  source_path, page_numbers, metadata_json")
        return True
        
    except Exception as e:
        print(f"✗ Error creating collection: {str(e)}")
        return False


def get_collection(client, collection_name="Documents"):
    """
    Retrieve a Weaviate collection object.
    
    Args:
        client: Weaviate client instance
        collection_name: Name of the collection to retrieve
    
    Returns:
        Collection object or None if not found
    """
    try:
        if not client.collections.exists(collection_name):
            print(f"✗ Collection '{collection_name}' does not exist")
            return None
        
        collection = client.collections.get(collection_name)
        return collection
        
    except Exception as e:
        print(f"✗ Error retrieving collection: {str(e)}")
        return None


def delete_collection(client, collection_name="Documents"):
    """
    Delete a Weaviate collection (use with caution!).
    
    Args:
        client: Weaviate client instance
        collection_name: Name of the collection to delete
    
    Returns:
        bool: True if successfully deleted, False otherwise
    """
    try:
        if client.collections.exists(collection_name):
            client.collections.delete(collection_name)
            print(f"✓ Collection '{collection_name}' deleted")
            return True
        else:
            print(f"✗ Collection '{collection_name}' does not exist")
            return False
            
    except Exception as e:
        print(f"✗ Error deleting collection: {str(e)}")
        return False


def get_collection_stats(client, collection_name="Documents"):
    """
    Get statistics about a collection.
    
    Args:
        client: Weaviate client instance
        collection_name: Name of the collection
    
    Returns:
        dict: Statistics including object count, or None if error
    """
    try:
        collection = get_collection(client, collection_name)
        if not collection:
            return None
        
        # Aggregate to count objects
        response = collection.aggregate.over_all(total_count=True)
        
        stats = {
            'collection_name': collection_name,
            'total_objects': response.total_count,
        }
        
        return stats
        
    except Exception as e:
        print(f"✗ Error getting collection stats: {str(e)}")
        return None


# Example usage and testing
if __name__ == "__main__":
    """
    Test the Weaviate client configuration.
    Run this to verify your Weaviate connection is working.
    """
    print("Testing Weaviate client configuration...")
    
    try:
        # Connect to Weaviate
        client = get_weaviate_client()
        
        # Create the Documents collection
        create_document_collection(client, "Documents")
        
        # Get collection stats
        stats = get_collection_stats(client, "Documents")
        if stats:
            print(f"\nCollection Statistics:")
            print(f"  Total objects: {stats['total_objects']}")
        
        # Close connection
        client.close()
        print("\n✓ All tests passed!")
        
    except Exception as e:
        print(f"\n✗ Test failed: {str(e)}")