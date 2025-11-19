#!/bin/bash

echo "Stopping Offline SLM RAG App..."

# Kill Backend
if pkill -f "uvicorn backend.main:app"; then
    echo "Backend stopped."
else
    echo "Backend not running or already stopped."
fi

# Kill Frontend
if pkill -f "streamlit run frontend/app.py"; then
    echo "Frontend stopped."
else
    echo "Frontend not running or already stopped."
fi

echo "Done."
