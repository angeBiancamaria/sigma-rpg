#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "$0")/.."

export BRAINROT_PATH="$PWD/build/native:/usr/local/lib/brainrot:$HOME/brainrot/rayrot${BRAINROT_PATH:+:$BRAINROT_PATH}"

exec brainrot "${1:-src/game.brainrot}"
