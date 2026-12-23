#!/bin/bash
SCRIPT_PATH=$(realpath "$0")
SCRIPT_DIR=$(dirname "$SCRIPT_PATH")
echo $SCRIPT_DIR
#activate the venv of the priject
source $SCRIP_DIR/.venv/bin/activate

# run the game with uv
uv run $SCRIPT_DIR/main.py
