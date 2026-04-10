# Use an official Python runtime as a parent image (slim for edge efficiency)
FROM python:3.9-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set the working directory in the container
WORKDIR /app

# Install system dependencies (needed for certain robot sensors/GPIO)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy the current directory contents into the container at /app
COPY . /app

# Install Python requirements (if any)
# RUN pip install --no-cache-dir -r requirements.txt

# Entry point will be set via docker-compose
CMD ["python", "sensor_node.py"]

