#!/bin/bash

# TaskFlow API Startup Script

echo "🚀 Starting TaskFlow API..."

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Change to the backend directory
cd "$SCRIPT_DIR"

echo "Working directory: $(pwd)"

# Check if virtual environment exists in the parent directory
if [ ! -d "../venv" ]; then
    echo "Creating virtual environment in parent directory..."
    cd ..
    python3 -m venv venv
    cd "$SCRIPT_DIR"
fi

# Activate virtual environment
source ../venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  Warning: .env file not found!"
    echo "Please copy .env.example to .env and configure your Supabase credentials."
    echo "cp .env.example .env"
fi

# Start the API server
echo "Starting FastAPI server..."
uvicorn main:app --reload --host 0.0.0.0 --port 8000
