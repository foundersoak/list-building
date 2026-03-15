#!/bin/bash
set -euo pipefail

# Only run in Claude Code on the web (remote environment)
if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  exit 0
fi

echo "Installing Python dependencies..."
pip install -r "${CLAUDE_PROJECT_DIR:-$(pwd)}/requirements.txt" --quiet

echo "Dependencies installed successfully!"
