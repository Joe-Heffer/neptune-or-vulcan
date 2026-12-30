#!/usr/bin/env bash
# Fetch the public SPARC tables into data/ (not committed to this repository).
set -euo pipefail
cd "$(dirname "$0")/.."
[ -d data/RARinterpret ] || git clone --depth 1 https://github.com/Richard-Sti/RARinterpret data/RARinterpret
ls data/RARinterpret/data
