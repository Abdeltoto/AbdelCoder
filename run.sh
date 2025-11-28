#!/bin/bash
# FormPDF - Start script

# Load environment variables
if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
fi

# Create necessary directories
mkdir -p instance
mkdir -p uploads
mkdir -p outputs

# Set Flask environment variables
export FLASK_APP=run.py
export FLASK_ENV=${FLASK_ENV:-development}

# Run the application
python run.py

