# Use Python 3.13 slim image
FROM python:3.13-slim

# Set working directory
WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY mock_vllm.py .

# Expose port 8000
EXPOSE 8000

# Run the application
CMD ["uvicorn", "mock_vllm:app", "--host", "0.0.0.0", "--port", "8000"]
