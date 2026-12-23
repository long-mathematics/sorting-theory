#!/usr/bin/env bash
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
for f in scripts baseline ../triples; do
    "${CXX:-g++}" -std=c++17 -O3 -Wall -Wextra "$src/$f.cpp" -o "${f##*/}"
done
./scripts > rows
./baseline < rows
python3 -B "$src/assemble.py" < rows
python3 -B "$src/overlap.py"
./triples --daa
