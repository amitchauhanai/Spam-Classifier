#!/bin/bash

# Spam Classifier - Startup Script
# This script sets up and runs the complete Spam Classifier application

set -e

echo "🚀 Spam Classifier - Startup Script"
echo "=================================="

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo -e "${BLUE}Creating virtual environment...${NC}"
    python3 -m venv .venv
fi

# Activate virtual environment
echo -e "${BLUE}Activating virtual environment...${NC}"
source .venv/bin/activate

# Install dependencies
echo -e "${BLUE}Installing dependencies...${NC}"
pip install -q -r requirements.txt

# Check if model files exist
if [ ! -f "spam_classifier.pkl" ] || [ ! -f "vectorizer.pkl" ]; then
    echo -e "${RED}⚠️  Model files not found!${NC}"
    echo "Please run the Jupyter notebook to generate the model files:"
    echo "  jupyter notebook Project_spam_classifier.ipynb"
    exit 1
fi

echo -e "${GREEN}✅ Setup complete!${NC}"
echo ""
echo "Starting Spam Classifier Application..."
echo "========================================"
echo ""

# Check if port 8000 is in use
if lsof -i :8000 > /dev/null 2>&1; then
    echo -e "${BLUE}Killing process on port 8000...${NC}"
    lsof -i :8000 | grep LISTEN | awk '{print $2}' | xargs kill -9 2>/dev/null || true
    sleep 1
fi

# Start API in background
echo -e "${BLUE}Starting FastAPI server on http://127.0.0.1:8000${NC}"
uvicorn fastAPI:app --reload --host 127.0.0.1 --port 8000 &
API_PID=$!

# Wait for API to start
sleep 3

# Start Streamlit frontend
echo -e "${BLUE}Starting Streamlit frontend on http://localhost:8501${NC}"
streamlit run frontend.py --server.port 8501

# Cleanup on exit
trap "kill $API_PID 2>/dev/null; exit" EXIT INT TERM
