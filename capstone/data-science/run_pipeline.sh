
#!/usr/bin/env bash

set -euo pipefail

# Locate the data science project folder.
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Use the project's Python virtual environment.
PYTHON="$HOME/data-science-venv/bin/python"

if [ ! -x "$PYTHON" ]; then
    echo "ERROR: Python virtual environment not found."
    exit 1
fi

echo "========================================"
echo "Harborlight Logistics"
echo "Applied Data Science Pipeline"
echo "========================================"

echo ""
echo "[1/2] Generating synthetic ticket data..."
"$PYTHON" "$SCRIPT_DIR/generate_data.py"

echo ""
echo "[2/2] Running data analysis..."
"$PYTHON" "$SCRIPT_DIR/analyze_data.py"

echo ""
echo "========================================"
echo "PIPELINE COMPLETED SUCCESSFULLY"
echo "All CSV files, charts, and statistics generated."
echo "========================================"
