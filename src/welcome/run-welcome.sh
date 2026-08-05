#!/usr/bin/env bash

set -e

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

export GDK_BACKEND=x11
export GSK_RENDERER=cairo

exec python3 "$SCRIPT_DIR/welcome.py"
