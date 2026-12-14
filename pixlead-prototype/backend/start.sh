#!/bin/bash

# PixLead AI - Quick Start Script

echo "Starting PixLead AI..."

# Check if in backend directory
if [ ! -f "requirements.txt" ]; then
    echo "Please run this from the backend directory"
    exit 1
fi

# Install dependencies if needed
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

source venv/bin/activate
pip install -r requirements.txt --quiet

echo "Starting server..."
echo "API Docs: http://localhost:8000/docs"
echo "Health:   http://localhost:8000/health"
echo ""

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
