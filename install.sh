#!/bin/bash
# Quick install script for holi-matrix
set -e

echo "🎨 Installing Holi Matrix..."

if command -v pip3 &>/dev/null; then
    pip3 install holi-matrix
elif command -v pip &>/dev/null; then
    pip install holi-matrix
else
    echo "pip not found. Installing manually..."
    mkdir -p ~/.local/bin
    curl -sS https://raw.githubusercontent.com/AnairaAI/holi-matrix/main/src/holi_matrix/main.py -o ~/.local/bin/holi-matrix
    chmod +x ~/.local/bin/holi-matrix
    echo "Installed to ~/.local/bin/holi-matrix"
    echo "Make sure ~/.local/bin is in your PATH"
fi

echo "✅ Done! Run: holi-matrix"
