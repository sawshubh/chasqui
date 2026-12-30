#!/bin/bash

# Automatically move to the directory where this script is located
cd "$(dirname "$0")" || exit

# Activate the virtual environment (venv is one level up, in project root)
if [ -f "../venv/bin/activate" ]; then
    echo "Activating virtual environment..."
    source ../venv/bin/activate
else
    echo "Error: ../venv/bin/activate not found!"
    exit 1
fi

# Start the development server
echo "Starting Chasqui DEV SERVER..."
cd .. && fastapi dev main.py