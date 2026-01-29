#!/bin/bash

# Check if Ollama is running
if ! pgrep -x "ollama" > /dev/null
then
    echo "[ERROR] Ollama is not running. Please start it before running the agent."
    exit 1
fi

# Run the agent
echo "[INFO] Starting AI Scraping Research Agent..."
python3 main.py
