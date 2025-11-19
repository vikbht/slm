#!/bin/bash

# Activate virtual environment
source venv/bin/activate

# Check if model exists
if [ ! -f "models/Phi-3-mini-4k-instruct-q4.gguf" ]; then
    echo "Model not found. Downloading..."
    python download_model.py
fi

# Start Backend in background
echo "Starting Backend..."
uvicorn backend.main:app --reload --reload-dir backend --port 8000 &
BACKEND_PID=$!

# Start Frontend
echo "Starting Frontend..."
streamlit run frontend/app.py --server.port 8501 --server.headless true --browser.gatherUsageStats false &
FRONTEND_PID=$!

echo "App running. Press Ctrl+C to stop."

# Trap SIGINT to kill both processes
trap "kill $BACKEND_PID $FRONTEND_PID; exit" SIGINT

wait
