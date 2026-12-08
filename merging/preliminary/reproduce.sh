#!/bin/sh
# Run from the extracted folder. No external Python packages are needed.
# Pass 15 for the full search (about 2 GB of RAM). The quick run goes to 10.
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 code/constants.py > "$tmp/constants.txt"
python3 code/padding.py > "$tmp/padding.txt"
diff -u results/constants.txt "$tmp/constants.txt"
diff -u results/padding.txt "$tmp/padding.txt"
g++ -std=c++17 -O3 -march=native code/check.cpp -o "$tmp/check"
max=${1:-10}
"$tmp/check" "$max" > "$tmp/check.txt"
head -n "$((max - 1))" results/check.txt | diff -u - "$tmp/check.txt"
cat "$tmp/constants.txt" "$tmp/padding.txt" "$tmp/check.txt"
