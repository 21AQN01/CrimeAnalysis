# Start from a base image with Python installed
FROM python:3.11-slim

# Create and switch to working directory
WORKDIR /app

# Copy requirements and install libraries
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the project files
COPY . .

# Run preprocessing by default
CMD ["python", "models/preprocessing.py"]
