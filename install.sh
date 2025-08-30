#!/bin/bash
# Installation script for Linux Agent

set -e

echo "Installing Linux Agent..."

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed. Please install Python 3.8 or later."
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
REQUIRED_VERSION="3.8"

if ! python3 -c "import sys; exit(0 if sys.version_info >= (3, 8) else 1)"; then
    echo "Error: Python $PYTHON_VERSION is installed, but Python $REQUIRED_VERSION or later is required."
    exit 1
fi

# Create virtual environment if it doesn't exist
VENV_DIR="$HOME/.linux-agent-venv"
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment..."
    python3 -m venv "$VENV_DIR"
fi

# Activate virtual environment
echo "Activating virtual environment..."
source "$VENV_DIR/bin/activate"

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "Installing Python dependencies..."
pip install -r requirements.txt

# Install the package in development mode
echo "Installing Linux Agent..."
pip install -e .

# Create desktop entry
DESKTOP_FILE="$HOME/.local/share/applications/linux-agent.desktop"
echo "Creating desktop entry..."
mkdir -p "$(dirname "$DESKTOP_FILE")"

cat > "$DESKTOP_FILE" << EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=Linux Agent
Comment=Desktop AI Assistant for Linux
Exec=$VENV_DIR/bin/python $(pwd)/main.py
Icon=application-default-icon
Terminal=false
StartupNotify=true
Categories=Utility;Office;
EOF

# Make the desktop file executable
chmod +x "$DESKTOP_FILE"

# Update desktop database
if command -v update-desktop-database &> /dev/null; then
    update-desktop-database "$HOME/.local/share/applications"
fi

echo ""
echo "Installation completed successfully!"
echo ""
echo "You can now:"
echo "1. Run the application from the applications menu (search for 'Linux Agent')"
echo "2. Run it from terminal: $VENV_DIR/bin/python $(pwd)/main.py"
echo "3. Use the global hotkey Ctrl+Shift+A after starting the application"
echo ""
echo "For development:"
echo "- Install dev dependencies: make install-dev"
echo "- Format code: make format"
echo "- Run linting: make lint"
echo "- Run type checking: make type-check"
echo ""
echo "Note: The application requires X11 session permissions for screenshot and"
echo "global hotkey functionality. Make sure you're running in a graphical session."
echo ""
echo "To uninstall, run: ./uninstall.sh"