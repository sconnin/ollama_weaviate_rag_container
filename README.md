# RAG Application with Docker

A containerized Retrieval-Augmented Generation (RAG) system using Weaviate vector database, Ollama for local LLM inference (Mistral 7B), and Docling for document processing.

## 📋 Table of Contents

- [Overview](#overview)
- [System Requirements](#system-requirements)
- [Architecture](#architecture)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Assignment Workflow](#assignment-workflow)
- [Detailed Usage](#detailed-usage)
- [Troubleshooting](#troubleshooting)
- [FAQ](#faq)

---

## 🎯 Overview

This project provides a complete RAG (Retrieval-Augmented Generation) pipeline for working with PDF documents. The system:

1. **Converts** PDFs to Markdown using Docling
2. **Chunks** documents into manageable pieces
3. **Embeds** text chunks using Ollama's embedding models
4. **Stores** embeddings in Weaviate vector database
5. **Retrieves** relevant context for user questions
6. **Generates** answers using Mistral 7B language model

### Key Technologies

- **Docker**: Containerization platform
- **Weaviate**: Vector database for semantic search
- **Ollama**: Local LLM inference server
- **Mistral 7B**: Open-source language model
- **Docling**: PDF to Markdown conversion
- **RapidOCR**: Fast OCR engine for document processing
- **Python 3.12**: Programming language

---

## 💻 System Requirements

### Minimum Requirements

| Component | Requirement |
|-----------|-------------|
| **RAM** | 8GB minimum (12GB recommended) |
| **Docker Memory** | **8GB allocated to Docker** (see setup instructions below) |
| **Disk Space** | 15GB free space |
| **CPU** | Modern multi-core (4+ cores recommended) |
| **OS** | Windows 10/11, macOS 11+, or Linux |
| **Internet** | Required for initial setup and model downloads |

⚠️ **IMPORTANT: Configure Docker Memory**

Docker Desktop must be configured to use at least 8GB of RAM:

**On Mac:**
1. Open Docker Desktop
2. Click Settings (gear icon) → Resources
3. Set Memory to 8GB or higher
4. Click Apply & Restart

**On Windows:**
1. Open Docker Desktop
2. Click Settings → Resources
3. Set Memory to 8GB or higher
4. Click Apply & Restart

### Software Prerequisites

1. **Docker Desktop** (includes Docker Compose)
   - Download from: https://www.docker.com/products/docker-desktop

2. **Git** (optional, for cloning repository)
   - Download from: https://git-scm.com/downloads

---

## 🏗️ Architecture

The application runs as three interconnected Docker containers:

```
┌─────────────────────────────────────────────────────────┐
│                    Docker Network                        │
│                                                          │
│  ┌──────────────┐   ┌──────────────┐   ┌────────────┐ │
│  │   Ollama     │   │  Weaviate    │   │  RAG App   │ │
│  │              │   │              │   │            │ │
│  │ - Mistral 7B │◄──┤ Vector DB    │◄──┤ Your Code  │ │
│  │ - Embeddings │   │ Port: 8080   │   │            │ │
│  │ Port: 11434  │   └──────────────┘   └────────────┘ │
│  └──────────────┘                            │         │
│                                               │         │
│                                               ▼         │
│                                        ┌──────────────┐ │
│                                        │ Local Files  │ │
│                                        │ - pdfs/      │ │
│                                        │ - scripts/   │ │
│                                        │ - data/      │ │
│                                        └──────────────┘ │
└─────────────────────────────────────────────────────────┘
```

---

## 📥 Installation

### Step 1: Install Docker Desktop

1. Download Docker Desktop for your operating system
2. Run the installer
3. Start Docker Desktop
4. Verify installation by opening a terminal and running:
   ```bash
   docker --version
   docker-compose --version
   ```

### Step 2: Get the Project Files

**Option A: Clone from GitHub**
```bash
git clone <repository-url>
cd local-rag
```

**Option B: Download ZIP**
1. Download the project ZIP file
2. Extract to a directory of your choice
3. Open terminal in that directory

### Step 3: Project Structure

Ensure your directory looks like this:

```
local-rag/
├── docker-compose.yml          # Container orchestration
├── Dockerfile                  # Application container definition
├── requirements.txt            # Python dependencies
├── README.md                   # This file
├── .env.example               # Environment template
├── pdfs/                      # Place your PDFs here
├── scripts/                   # Your assignment code goes here
│   ├── convert_pdfs.py
│   ├── create_embeddings.py
│   ├── ingest_to_weaviate.py
│   └── query.py
├── data/                      # Generated data (auto-created)
│   ├── markdown/             # Converted documents
│   ├── embeddings/           # Generated embeddings
│   └── weaviate_data/        # Database storage
└── utils/                     # Helper modules (provided)
    ├── weaviate_client.py
    └── ollama_client.py
```

---

## 🚀 Quick Start

### First-Time Setup (One-Time Only)

This initial setup downloads models (~4-8GB) and may take 10-20 minutes depending on your internet connection.

```bash
# 1. Navigate to project directory
cd local-rag

# 2. Start all services
docker-compose up -d

# 3. Monitor model download progress (optional)
docker-compose logs -f ollama_init

# 4. Wait for "Models successfully downloaded!" message
# Then press Ctrl+C to exit logs

# 5. Verify services are running
docker-compose ps
```

You should see three containers running:
- `rag_ollama` (Ollama service)
- `rag_weaviate` (Weaviate database)
- `rag_app` (Your application)

### Stopping the Services

```bash
# Stop all containers
docker-compose down

# Stop and remove volumes (deletes all data!)
docker-compose down -v
```

---

## 📝 Assignment Workflow

### Overview

You will complete four Python scripts to build a complete RAG pipeline:

1. **convert_pdfs.py**: Convert PDF documents to Markdown
2. **create_embeddings.py**: Chunk documents and generate embeddings
3. **ingest_to_weaviate.py**: Load embeddings into vector database
4. **query.py**: Query the RAG system with questions

### Workflow Steps

#### 1. Prepare Your Documents

Place PDF files in the `pdfs/` directory:

```bash
local-rag/pdfs/
├── document1.pdf
├── document2.pdf
└── document3.pdf
```

#### 2. Convert PDFs to Markdown

**Assignment**: Complete `scripts/convert_pdfs.py`

**Run the script**:
```bash
docker-compose run --rm rag_app python scripts/convert_pdfs.py
```

**Expected output**: Markdown files in `data/markdown/`

**What to implement**:
- Load PDFs using Docling
- Configure RapidOCR for optimal OCR quality
- Convert to Markdown format
- Save converted files
- Handle errors gracefully
- Show progress with tqdm

**RapidOCR Configuration Example**:
```python
from docling.document_converter import DocumentConverter
from docling.datamodel.pipeline_options import PdfPipelineOptions

# Configure to use RapidOCR
pipeline_options = PdfPipelineOptions()
pipeline_options.do_ocr = True
pipeline_options.ocr_engine = "rapidocr"

converter = DocumentConverter(pipeline_options=pipeline_options)
result = converter.convert("document.pdf")
markdown = result.document.export_to_markdown()
```

#### 3. Create Embeddings

**Assignment**: Complete `scripts/create_embeddings.py`

**Run the script**:
```bash
docker-compose run --rm rag_app python scripts/create_embeddings.py
```

**Expected output**: Embedding files in `data/embeddings/`

**What to implement**:
- Read Markdown files
- Chunk text (recommended: 1000 chars, 200 overlap)
- Generate embeddings using Ollama
- Save embeddings with metadata

#### 4. Ingest into Weaviate

**Assignment**: Complete `scripts/ingest_to_weaviate.py`

**Run the script**:
```bash
docker-compose run --rm rag_app python scripts/ingest_to_weaviate.py
```

**Expected output**: Documents loaded into Weaviate vector database

**What to implement**:
- Load embeddings from files
- Batch insert into Weaviate
- Handle duplicates
- Verify insertion success

#### 5. Query the System

**Assignment**: Complete `scripts/query.py`

**Run queries**:
```bash
docker-compose run --rm rag_app python scripts/query.py "What is machine learning?"

# With custom number of results
docker-compose run --rm rag_app python scripts/query.py "Explain neural networks" --top-k 10
```

**Expected output**: Answer with source citations

**What to implement**:
- Embed user question
- Search Weaviate for similar chunks
- Pass context to Mistral 7B
- Display answer with sources

---

## 📖 Detailed Usage

### Working with Docker Compose

#### Start Services
```bash
# Start in background (detached mode)
docker-compose up -d

# Start with logs visible
docker-compose up
```

#### Run Scripts
```bash
# Basic syntax
docker-compose run --rm rag_app python scripts/<script_name>.py

# Examples
docker-compose run --rm rag_app python scripts/convert_pdfs.py
docker-compose run --rm rag_app python scripts/query.py "your question"
```

The `--rm` flag automatically removes the container after execution.

#### View Logs
```bash
# View all logs
docker-compose logs

# View specific service
docker-compose logs ollama
docker-compose logs weaviate

# Follow logs in real-time
docker-compose logs -f rag_app
```

#### Check Service Status
```bash
# List running containers
docker-compose ps

# Check if services are healthy
docker ps
```

#### Access Container Shell
```bash
# Open bash shell in app container
docker-compose exec rag_app bash

# Once inside, you can:
# - Explore files: ls -la
# - Run Python: python
# - Test imports: python -c "from utils import get_ollama_client"
# - Exit: exit
```

### Helper Module Usage

The `utils/` directory contains pre-built helper functions:

#### Weaviate Helpers

```python
from utils import (
    get_weaviate_client,
    create_document_collection,
    get_collection,
    get_collection_stats
)

# Connect to Weaviate
client = get_weaviate_client()

# Create collection (already done automatically)
create_document_collection(client, "Documents")

# Get collection for operations
collection = get_collection(client, "Documents")

# Check collection stats
stats = get_collection_stats(client, "Documents")
print(f"Total documents: {stats['total_objects']}")

# Always close when done
client.close()
```

#### Ollama Helpers

```python
from utils import (
    get_ollama_client,
    generate_embedding,
    generate_embeddings_batch,
    query_llm,
    query_llm_with_context
)

# Connect to Ollama
client = get_ollama_client()

# Generate single embedding
embedding = generate_embedding("Some text", client=client)
print(f"Embedding dimension: {len(embedding)}")

# Generate multiple embeddings
texts = ["Text 1", "Text 2", "Text 3"]
embeddings = generate_embeddings_batch(texts, client=client)

# Query LLM directly
response = query_llm("What is 2+2?", client=client)

# Query with RAG context
context = ["Context chunk 1", "Context chunk 2"]
answer = query_llm_with_context("Question", context, client=client)
```

### Testing Helper Modules

```bash
# Test Weaviate connection
docker-compose run --rm rag_app python utils/weaviate_client.py

# Test Ollama connection
docker-compose run --rm rag_app python utils/ollama_client.py
```

### Environment Variables

Available environment variables (set in docker-compose.yml):

| Variable | Default | Description |
|----------|---------|-------------|
| `OLLAMA_HOST` | `http://ollama:11434` | Ollama service URL |
| `WEAVIATE_URL` | `http://weaviate:8080` | Weaviate service URL |
| `MISTRAL_MODEL` | `mistral:latest` | LLM model name |
| `EMBEDDING_MODEL` | `mxbai-embed-large:latest` | Embedding model name |

---

## 🔧 Troubleshooting

### Issue: Services Won't Start

**Symptom**: `docker-compose up` fails or containers exit immediately

**Solutions**:
```bash
# 1. Check if Docker Desktop is running
# Open Docker Desktop application

# 2. Check for port conflicts
# Ensure ports 8080, 11434, 50051 are not in use

# 3. View detailed error logs
docker-compose logs

# 4. Rebuild containers
docker-compose down
docker-compose build --no-cache
docker-compose up -d

# 5. Check disk space
docker system df
```

### Issue: Models Not Downloading

**Symptom**: Ollama service starts but models aren't available

**Solutions**:
```bash
# 1. Check ollama_init logs
docker-compose logs ollama_init

# 2. Manually pull models
docker-compose exec ollama ollama pull mistral
docker-compose exec ollama ollama pull mxbai-embed-large

# 3. Verify models are available
docker-compose exec ollama ollama list
```

### Issue: "Connection Refused" Errors

**Symptom**: Scripts can't connect to Ollama or Weaviate

**Solutions**:
```bash
# 1. Ensure all services are running
docker-compose ps
# All services should show "Up" status

# 2. Check service health
docker-compose exec ollama ollama list
docker-compose exec weaviate wget -O- http://localhost:8080/v1/.well-known/ready

# 3. Restart services
docker-compose restart

# 4. Check network connectivity
docker-compose exec rag_app ping ollama
docker-compose exec rag_app ping weaviate
```

### Issue: Out of Memory

**Symptom**: Containers crashing or system freezing

**Solutions**:
1. **Increase Docker Memory**:
   - Open Docker Desktop → Settings → Resources
   - Increase Memory to 8GB minimum (12GB recommended)
   - Click "Apply & Restart"

2. **Use Smaller Models** (edit docker-compose.yml):
   ```yaml
   # Change in ollama_init service
   ollama pull mistral:7b-instruct-q4_0  # Smaller quantized version
   ```

3. **Process Documents in Batches**:
   - Work with fewer PDFs at a time
   - Clear data between runs if needed

### Issue: Permission Errors

**Symptom**: Can't write to `data/` directory

**Solutions**:
```bash
# Linux/Mac: Fix permissions
sudo chown -R $USER:$USER ./data

# Windows: Run Docker Desktop as Administrator
```

### Issue: Python Import Errors

**Symptom**: `ModuleNotFoundError` when running scripts

**Solutions**:
```bash
# 1. Verify Python path
docker-compose run --rm rag_app python -c "import sys; print(sys.path)"

# 2. Rebuild container with fresh dependencies
docker-compose down
docker-compose build --no-cache rag_app
docker-compose up -d

# 3. Verify packages are installed
docker-compose run --rm rag_app pip list
```

### Issue: Slow PDF Conversion

**Symptom**: `convert_pdfs.py` takes a very long time

**Solutions**:
1. **This is normal for OCR**: RapidOCR processes scanned images, which takes time
2. **Start with fewer PDFs**: Test with 2-3 PDFs first
3. **Check PDF complexity**: 
   - Text-based PDFs: Fast (~10-30 seconds each)
   - Scanned PDFs with images: Slower (~1-3 minutes each)
4. **Monitor progress**: The tqdm progress bar shows conversion status

### Issue: OCR Errors or Poor Quality

**Symptom**: Converted markdown has missing text or errors

**Solutions**:
```python
# Adjust OCR settings in convert_pdfs.py
pipeline_options = PdfPipelineOptions()
pipeline_options.do_ocr = True
pipeline_options.ocr_engine = "rapidocr"
# Try adjusting these if needed:
# pipeline_options.ocr_options.use_gpu = False  # Disable GPU if issues
```

### Getting Help

If you encounter issues not covered here:

1. **Check Docker logs** for detailed error messages:
   ```bash
   docker-compose logs --tail=100
   ```

2. **Verify your setup**:
   ```bash
   # Run diagnostic commands
   docker --version
   docker-compose --version
   docker-compose config  # Validates docker-compose.yml
   ```

3. **Search for error messages** in the logs online

4. **Ask for help** with specific error messages and logs

---

## ❓ FAQ

### General Questions

**Q: Do I need a GPU?**  
A: No, this runs on CPU. GPU support can be added but isn't required.

**Q: Can I use different LLM models?**  
A: Yes! Edit `docker-compose.yml` to change models. Available models: https://ollama.com/library

**Q: How much does this cost?**  
A: $0! Everything runs locally on your machine.

**Q: Can I use this for production applications?**  
A: This is designed for learning. Production deployments need additional security, scaling, and monitoring.

### Technical Questions

**Q: Why are there three containers?**  
A: Separating services (database, model server, application) follows industry best practices and makes the system more maintainable.

**Q: Where is my data stored?**  
A: 
- PDFs: `local-rag/pdfs/` (local folder)
- Processed data: `local-rag/data/` (local folder)
- Vector database: Docker volume `weaviate_data`
- Models: Docker volume `ollama_models`

**Q: How do I delete all data and start fresh?**  
A:
```bash
docker-compose down -v  # Deletes volumes
rm -rf data/markdown/* data/embeddings/*  # Clears processed data
# PDFs remain - delete manually if needed
```

**Q: Can I use this offline after setup?**  
A: Yes! After initial model downloads, everything runs locally without internet.

**Q: How do I submit my assignment?**  
A: Submit only your completed `scripts/` folder containing:
- `convert_pdfs.py`
- `create_embeddings.py`
- `ingest_to_weaviate.py`
- `query.py`

**Q: Can I edit code without rebuilding containers?**  
A: Yes! Scripts in `scripts/` are mounted volumes, so changes are immediately available.

**Q: What if I want to use a different embedding dimension?**  
A: The embedding model determines dimension automatically. `mxbai-embed-large` uses 1024 dimensions, which Weaviate handles automatically.

### Debugging Questions

**Q: How do I know if everything is working?**  
A: Run the test scripts:
```bash
docker-compose run --rm rag_app python utils/weaviate_client.py
docker-compose run --rm rag_app python utils/ollama_client.py
```

**Q: My script hangs - what do I do?**  
A:
1. Press `Ctrl+C` to stop
2. Check logs: `docker-compose logs rag_app`
3. Verify services: `docker-compose ps`
4. Add print statements for debugging

**Q: How do I see what's in my database?**  
A:
```bash
docker-compose run --rm rag_app python -c "
from utils import get_weaviate_client, get_collection_stats
client = get_weaviate_client()
stats = get_collection_stats(client, 'Documents')
print(stats)
client.close()
"
```

---

## 📚 Additional Resources

### Documentation

- **Docker**: https://docs.docker.com/
- **Weaviate**: https://weaviate.io/developers/weaviate
- **Ollama**: https://ollama.com/
- **Docling**: https://github.com/DS4SD/docling
- **Mistral**: https://docs.mistral.ai/

### Learning Materials

- Docker for beginners: https://docker-curriculum.com/
- Vector databases explained: https://www.pinecone.io/learn/vector-database/
- RAG overview: https://www.anthropic.com/research/retrieval-augmented-generation

### Useful Commands Reference

```bash
# Docker Compose Commands
docker-compose up -d              # Start services
docker-compose down               # Stop services
docker-compose ps                 # List containers
docker-compose logs -f            # View logs
docker-compose restart            # Restart all services

# Run Scripts
docker-compose run --rm rag_app python scripts/<script>.py

# Container Management
docker-compose exec rag_app bash  # Access container shell
docker system prune -a            # Clean up Docker resources

# Volume Management
docker volume ls                  # List volumes
docker-compose down -v            # Remove volumes
```

---

## 🎓 Assignment Submission

### What to Submit

Submit a ZIP file containing only your completed `scripts/` folder:

```
your_name_rag_assignment.zip
└── scripts/
    ├── convert_pdfs.py
    ├── create_embeddings.py
    ├── ingest_to_weaviate.py
    └── query.py
```

### Grading Criteria

Your code will be evaluated on:
- **Correctness**: Does it work as specified?
- **Code Quality**: Is it readable and well-organized?
- **Error Handling**: Does it handle edge cases gracefully?
- **Documentation**: Are functions documented with docstrings?
- **Efficiency**: Does it use appropriate algorithms and batch processing?

### Testing Your Code

Before submission, verify:
1. All four scripts run without errors
2. PDFs convert successfully to Markdown
3. Embeddings generate correctly
4. Documents ingest into Weaviate
5. Queries return relevant answers
6. No hardcoded paths (use `/workspace/...` paths)

**Test with sample PDFs first:**
- Start with 2-3 small PDFs (< 10 pages each)
- Verify conversion quality
- Check that text is readable in markdown files
- Then proceed with larger document sets

**Verify OCR is working:**
```bash
# After running convert_pdfs.py, check output:
docker-compose run --rm rag_app ls -lh /workspace/data/markdown/
docker-compose run --rm rag_app head -n 20 /workspace/data/markdown/your-file.md
```

---

## 🤝 Support

If you need help:
1. Review the Troubleshooting section
2. Check Docker logs for error messages
3. Consult office hours or course forums
4. Include specific error messages when asking for help

---

**Good luck with your assignment! 🚀**
