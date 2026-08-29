#!/bin/bash
# Quick start script for MIND Voice Assistant

set -e

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_PATH="$PROJECT_DIR/.venv"

echo "╔════════════════════════════════════════════╗"
echo "║  🧠 MIND Voice Assistant                  ║"
echo "║  Booting up...                            ║"
echo "╚════════════════════════════════════════════╝"
echo ""

# Check if .venv exists
if [ ! -d "$VENV_PATH" ]; then
    echo "❌ Virtual environment not found at $VENV_PATH"
    exit 1
fi

# Check if .env exists
if [ ! -f "$PROJECT_DIR/.env" ]; then
    echo "❌ .env file not found. Creating..."
    cp "$PROJECT_DIR/.env.example" "$PROJECT_DIR/.env" 2>/dev/null || echo "⚠️  .env.example not found"
fi

# Check for API key
if grep -q "sk-placeholder" "$PROJECT_DIR/.env"; then
    echo "⚠️  WARNING: Using placeholder API key!"
    echo "   Set OPENAI_API_KEY in .env for full functionality"
    echo ""
fi

# Activate virtual environment
echo "📦 Activating Python environment..."
source "$VENV_PATH/bin/activate"

# Show menu
echo ""
echo "╔════════════════════════════════════════════╗"
echo "║  Select mode:                             ║"
echo "╠════════════════════════════════════════════╣"
echo "║  1) GUI Mode (Recommended)                 ║"
echo "║  2) Voice-Only Mode                        ║"
echo "║  3) Test Components                        ║"
echo "║  4) Show Configuration                     ║"
echo "╚════════════════════════════════════════════╝"
echo ""
read -p "Choose an option (1-4): " choice

case $choice in
    1)
        echo ""
        echo "🎨 Starting MIND with GUI..."
        echo ""
        python "$PROJECT_DIR/main_with_gui.py"
        ;;
    2)
        echo ""
        echo "🎤 Starting MIND in voice-only mode..."
        echo ""
        python "$PROJECT_DIR/main.py"
        ;;
    3)
        echo ""
        echo "🧪 Testing components..."
        echo ""
        python "$PROJECT_DIR/test_components.py"
        ;;
    4)
        echo ""
        echo "📋 MIND Configuration:"
        echo ""
        grep -v "^#" "$PROJECT_DIR/.env" | grep -v "^$" || echo "No configuration found"
        ;;
    *)
        echo "❌ Invalid option"
        exit 1
        ;;
esac
