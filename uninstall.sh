#!/bin/bash
# Uninstall script for Linux Agent

set -e

echo "Uninstalling Linux Agent..."

# Remove virtual environment
VENV_DIR="$HOME/.linux-agent-venv"
if [ -d "$VENV_DIR" ]; then
    echo "Removing virtual environment..."
    rm -rf "$VENV_DIR"
fi

# Remove desktop entry
DESKTOP_FILE="$HOME/.local/share/applications/linux-agent.desktop"
if [ -f "$DESKTOP_FILE" ]; then
    echo "Removing desktop entry..."
    rm "$DESKTOP_FILE"
fi

# Update desktop database
if command -v update-desktop-database &> /dev/null; then
    update-desktop-database "$HOME/.local/share/applications" 2>/dev/null || true
fi

# Remove application data (optional - ask user)
APP_DIR="$HOME/.linux-agent"
if [ -d "$APP_DIR" ]; then
    echo ""
    read -p "Do you want to remove application data directory ($APP_DIR)? [y/N]: " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "Removing application data..."
        rm -rf "$APP_DIR"
    else
        echo "Application data preserved at: $APP_DIR"
    fi
fi

echo ""
echo "Linux Agent has been uninstalled successfully!"