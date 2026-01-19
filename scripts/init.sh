#!/bin/bash

# QuickServeCLI Init Script

set -e

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENV_DIR="$REPO_DIR/.venv"

echo "⚡ Initializing QuickServeCLI..."

# 1. Create venv
if [ ! -d "$VENV_DIR" ]; then
    echo "   Creating virtual environment..."
    python3 -m venv "$VENV_DIR"
fi

# 2. Install dependencies
echo "   Installing dependencies..."
"$VENV_DIR/bin/pip" install -r "$REPO_DIR/requirements.txt" > /dev/null

# 3. Detect Shell and Add Alias
SHELL_NAME=$(basename "$SHELL")
RC_FILE=""

if [ "$SHELL_NAME" = "zsh" ]; then
    RC_FILE="$HOME/.zshrc"
elif [ "$SHELL_NAME" = "bash" ]; then
    RC_FILE="$HOME/.bashrc"
else
    echo "⚠  Unknown shell: $SHELL_NAME. Please add alias manually."
fi

ALIAS_CMD="alias qserve=\"$VENV_DIR/bin/python3 -m qserve\""

if [ -n "$RC_FILE" ]; then
    if grep -q "alias qserve=" "$RC_FILE"; then
        echo "   Alias 'qserve' already exists in $RC_FILE"
    else
        echo "" >> "$RC_FILE"
        echo "# QuickServeCLI" >> "$RC_FILE"
        echo "$ALIAS_CMD" >> "$RC_FILE"
        echo "   Alias added to $RC_FILE"
        echo "   Please run: source $RC_FILE"
    fi
fi

echo "✔  Setup complete! You can now use 'qserve' (after reloading shell)."
