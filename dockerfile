# Use Python 3.11
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Prevent Python from buffering output
ENV PYTHONUNBUFFERED=1

# Copy dependency file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Start the application
CMD ["python", "main.py"]