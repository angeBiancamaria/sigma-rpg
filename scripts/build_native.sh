#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "$0")/.."

BRAINROT_DIR="${BRAINROT_DIR:-$HOME/brainrot}"

mkdir -p build/native

gcc -shared -fPIC -O2 \
    -Wall -Wextra \
    -DSTDROT_REGISTRY_ENTRYPOINT=brainrot_module_init_v3 \
    -I"$BRAINROT_DIR" \
    -I"$BRAINROT_DIR/stdrot" \
    $(pkg-config --cflags raylib) \
    "$BRAINROT_DIR/stdrot/registry.c" \
    native/sigma_native.c \
    -o build/native/sigma_native.so \
    $(pkg-config --libs raylib) \
    -lm

echo "SIGMA NATIVE - ABSOLUTE COMPILATION!"
