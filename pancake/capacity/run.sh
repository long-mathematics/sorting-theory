#!/usr/bin/env bash
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
for f in generate verify windows; do
    "${CXX:-g++}" -std=c++17 -O3 -Wall -Wextra "$src/$f.cpp" -o "$f"
done
./generate "$src/templates.txt" | ./verify
python3 -B "$src/check_paths.py"
./windows > table
diff -u "$src/windows.txt" table
echo 'pair and triple table matches'
python3 -B "$src/audit.py"
