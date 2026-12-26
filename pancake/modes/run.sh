#!/usr/bin/env bash
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
for f in ../surplus/scripts census modes fit replay stride stride_dfs; do
    "${CXX:-g++}" -std=c++17 -O3 -Wall -Wextra "$src/$f.cpp" -o "x${f##*/}"
done
./xscripts > rows
./xcensus < rows
./xmodes < rows > modes
python3 -B "$src/check.py"
python3 -B "$src/reverse.py"
python3 -B "$src/expand.py"
./xfit 1 "$src/seeds.txt" < todo > stream
./xreplay 1 todo stream
./xfit 2 "$src/seeds.txt" "$src/../capacity/templates.txt" < twice > stream2
./xreplay 2 twice stream2
./xstride > stride.log
./xstride_dfs | diff -u stride.log -
cat stride.log
