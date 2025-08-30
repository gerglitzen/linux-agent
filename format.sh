#!/bin/bash
# Code formatting script for Linux Agent

set -e

echo "Running code formatting..."

# Check if we're in a virtual environment, if not activate it
if [[ -z "$VIRTUAL_ENV" ]]; then
    VENV_DIR="$HOME/.linux-agent-venv"
    if [ -d "$VENV_DIR" ]; then
        echo "Activating virtual environment..."
        source "$VENV_DIR/bin/activate"
    else
        echo "Virtual environment not found. Please run ./install.sh first."
        exit 1
    fi
fi

# Install dev dependencies if not already installed
echo "Installing development dependencies..."
pip install -r dev-requirements.txt

# Run isort
echo "Running isort..."
isort .

# Run black
echo "Running black..."
black .

# Run flake8 for linting
echo "Running flake8..."
flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics

# Run mypy for type checking
echo "Running mypy..."
mypy main.py || echo "Note: mypy may show errors that can be addressed incrementally"

echo "Code formatting completed!"