#!/usr/bin/env bash
# Run the ad aggregator once.
# Usage:
#   ./deploy/run.sh              — uses .env in project root
#   ENV_FILE=/etc/ads/.env ./deploy/run.sh — custom env file
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

# Activate virtualenv if present
if [ -f "$PROJECT_DIR/venv/bin/activate" ]; then
    # shellcheck disable=SC1091
    source "$PROJECT_DIR/venv/bin/activate"
fi

cd "$PROJECT_DIR"
python -m src.main
