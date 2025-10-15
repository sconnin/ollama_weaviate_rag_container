# Use official Python runtime as base image
FROM python:3.12-slim

# Set working directory
WORKDIR /workspace

# Install system dependencies required for Docling and RapidOCR
RUN apt-get update && apt-get install -y \
    wget \
    curl \
    git \
    poppler-utils \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Create necessary directories
RUN mkdir -p /workspace/pdfs \
    /workspace/scripts \
    /workspace/data/markdown \
    /workspace/data/weaviate_data \
    /workspace/utils

# Set Python path to include workspace
ENV PYTHONPATH=/workspace:$PYTHONPATH

# Keep container running (docker-compose will override if needed)
CMD ["tail", "-f", "/dev/null"]