# Use Python 3.11 slim image for smaller size
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies for BeautifulSoup and lxml
RUN apt-get update && apt-get install -y \
    gcc \
    libxml2-dev \
    libxslt-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code
COPY content_extractor_api_v2.py .

# Expose the port
EXPOSE 5002

# Set environment variables
ENV FLASK_APP=content_extractor_api_v2.py
ENV FLASK_ENV=production
ENV PORT=5002

# Run the application
CMD ["python", "content_extractor_api_v2.py"] 