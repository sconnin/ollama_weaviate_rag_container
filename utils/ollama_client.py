"""
Ollama Client Helper Module
Provides pre-configured Ollama client for embeddings and LLM generation.
"""

import os
import time
import ollama


def get_ollama_client():
    """
    Create and return a configured Ollama client.
    
    Returns:
        ollama.Client: Configured Ollama client instance
    
    Raises:
        ConnectionError: If unable to connect to Ollama
    """
    ollama_host = os.getenv('OLLAMA_HOST', 'http://ollama:11434')
    
    # Create client with custom host
    client = ollama.Client(host=ollama_host)
    
    # Verify connection by listing models
    max_retries = 5
    retry_delay = 2
    
    for attempt in range(max_retries):
        try:
            models = client.list()
            print(f"✓ Successfully connected to Ollama at {ollama_host}")
            print(f"  Available models: {len(models['models'])} model(s)")
            return client
            
        except Exception as e:
            if attempt < max_retries - 1:
                print(f"Connection attempt {attempt + 1} failed. Retrying in {retry_delay}s...")
                time.sleep(retry_delay)
            else:
                raise ConnectionError(f"Failed to connect to Ollama after {max_retries} attempts: {str(e)}")
    
    raise ConnectionError("Unable to establish Ollama connection")


def generate_embedding(text, model=None, client=None):
    """
    Generate an embedding vector for the given text using Ollama.
    
    Args:
        text (str): Text to embed
        model (str, optional): Embedding model name. Defaults to env EMBEDDING_MODEL
        client (ollama.Client, optional): Ollama client. Creates new if None
    
    Returns:
        list: Embedding vector (list of floats)
    
    Raises:
        ValueError: If text is empty or model not found
        Exception: If embedding generation fails
    """
    if not text or not text.strip():
        raise ValueError("Text cannot be empty")
    
    # Use provided client or create new one
    if client is None:
        client = get_ollama_client()
    
    # Get model name from environment or use default
    if model is None:
        model = os.getenv('EMBEDDING_MODEL', 'mxbai-embed-large:latest')
    
    try:
        response = client.embeddings(
            model=model,
            prompt=text
        )
        
        embedding = response['embedding']
        
        if not embedding:
            raise Exception("Empty embedding returned")
        
        return embedding
        
    except Exception as e:
        raise Exception(f"Failed to generate embedding: {str(e)}")


def generate_embeddings_batch(texts, model=None, client=None, show_progress=True):
    """
    Generate embeddings for a batch of texts.
    
    Args:
        texts (list): List of text strings to embed
        model (str, optional): Embedding model name
        client (ollama.Client, optional): Ollama client instance
        show_progress (bool): Whether to show progress bar
    
    Returns:
        list: List of embedding vectors
    
    Raises:
        ValueError: If texts list is empty
    """
    if not texts:
        raise ValueError("Texts list cannot be empty")
    
    # Use provided client or create new one
    if client is None:
        client = get_ollama_client()
    
    embeddings = []
    
    # Import tqdm if showing progress
    if show_progress:
        from tqdm import tqdm
        iterator = tqdm(texts, desc="Generating embeddings")
    else:
        iterator = texts
    
    for text in iterator:
        try:
            embedding = generate_embedding(text, model=model, client=client)
            embeddings.append(embedding)
        except Exception as e:
            print(f"Warning: Failed to embed text snippet: {str(e)[:100]}")
            # Append None or zero vector for failed embeddings
            embeddings.append(None)
    
    return embeddings


def query_llm(prompt, system_prompt=None, model=None, client=None, temperature=0.7):
    """
    Generate a response from the LLM given a prompt.
    
    Args:
        prompt (str): User prompt/question
        system_prompt (str, optional): System instructions for the LLM
        model (str, optional): Model name. Defaults to env MISTRAL_MODEL
        client (ollama.Client, optional): Ollama client instance
        temperature (float): Sampling temperature (0.0 to 1.0)
    
    Returns:
        str: Generated response text
    
    Raises:
        ValueError: If prompt is empty
        Exception: If generation fails
    """
    if not prompt or not prompt.strip():
        raise ValueError("Prompt cannot be empty")
    
    # Use provided client or create new one
    if client is None:
        client = get_ollama_client()
    
    # Get model name from environment or use default
    if model is None:
        model = os.getenv('MISTRAL_MODEL', 'mistral:latest')
    
    try:
        # Build messages
        messages = []
        
        if system_prompt:
            messages.append({
                'role': 'system',
                'content': system_prompt
            })
        
        messages.append({
            'role': 'user',
            'content': prompt
        })
        
        # Generate response
        response = client.chat(
            model=model,
            messages=messages,
            options={
                'temperature': temperature
            }
        )
        
        return response['message']['content']
        
    except Exception as e:
        raise Exception(f"Failed to generate LLM response: {str(e)}")


def query_llm_with_context(question, context_chunks, model=None, client=None):
    """
    Query the LLM with retrieved context chunks (RAG pattern).
    
    Args:
        question (str): User's question
        context_chunks (list): List of relevant text chunks from vector search
        model (str, optional): Model name
        client (ollama.Client, optional): Ollama client instance
    
    Returns:
        str: Generated answer based on context
    """
    if not question:
        raise ValueError("Question cannot be empty")
    
    if not context_chunks:
        return "No relevant context found to answer the question."
    
    # Build context string from chunks
    context = "\n\n".join([f"[{i+1}] {chunk}" for i, chunk in enumerate(context_chunks)])
    
    # Create system prompt for RAG
    system_prompt = """You are a helpful assistant that answers questions based on the provided context.
Use only the information from the context to answer the question.
If the context doesn't contain enough information to answer the question, say so.
Cite the relevant context by referring to the numbered sections [1], [2], etc."""
    
    # Create user prompt with context
    prompt = f"""Context:
{context}

Question: {question}

Answer:"""
    
    return query_llm(
        prompt=prompt,
        system_prompt=system_prompt,
        model=model,
        client=client
    )


def list_available_models(client=None):
    """
    List all models available in Ollama.
    
    Args:
        client (ollama.Client, optional): Ollama client instance
    
    Returns:
        list: List of model names
    """
    if client is None:
        client = get_ollama_client()
    
    try:
        models_response = client.list()
        # Handle different response formats
        if hasattr(models_response, 'models'):
            models = [model.model if hasattr(model, 'model') else model['model'] for model in models_response.models]
        else:
            models = [model.get('model', model.get('name', 'unknown')) for model in models_response.get('models', [])]
        return models
        
    except Exception as e:
        print(f"Error listing models: {str(e)}")
        return []


def verify_model_exists(model_name, client=None):
    """
    Check if a specific model is available in Ollama.
    
    Args:
        model_name (str): Name of the model to check
        client (ollama.Client, optional): Ollama client instance
    
    Returns:
        bool: True if model exists, False otherwise
    """
    available_models = list_available_models(client)
    return model_name in available_models


# Example usage and testing
if __name__ == "__main__":
    """
    Test the Ollama client configuration.
    Run this to verify your Ollama connection and models are working.
    """
    print("Testing Ollama client configuration...\n")
    
    try:
        # Connect to Ollama
        client = get_ollama_client()
        
        # List available models
        print("\nAvailable models:")
        models = list_available_models(client)
        for model in models:
            print(f"  - {model}")
        
        # Test embedding generation
        print("\nTesting embedding generation...")
        test_text = "This is a test sentence for embedding generation."
        embedding = generate_embedding(test_text, client=client)
        print(f"✓ Generated embedding of dimension: {len(embedding)}")
        
        # Test batch embedding
        print("\nTesting batch embedding generation...")
        test_texts = [
            "First test sentence.",
            "Second test sentence.",
            "Third test sentence."
        ]
        embeddings = generate_embeddings_batch(test_texts, client=client, show_progress=False)
        print(f"✓ Generated {len(embeddings)} embeddings")
        
        # Test LLM query
        print("\nTesting LLM query...")
        response = query_llm(
            prompt="What is 2+2? Answer in one short sentence.",
            client=client
        )
        print(f"✓ LLM response: {response}")
        
        print("\n✓ All tests passed!")
        
    except Exception as e:
        print(f"\n✗ Test failed: {str(e)}")