#!/usr/bin/env bash
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
compiler="${CXX:-g++}"
jobs="${JOBS:-4}"
[[ "$jobs" =~ ^[1-9][0-9]*$ ]] || exit 1
case "${1:-quick}" in
  quick) last=8 ;;
  full) last=12 ;;
  *) echo 'usage: bash run.sh [quick|full]' >&2; exit 2 ;;
esac
for f in search replay; do
    "$compiler" -O3 -Wall -Wextra -std=c++17 "$src/$f.cpp" -o "$f"
done
pids=()
for ((j=0; j<jobs; j++)); do
    ./search "$last" "$jobs" "$j" >"shard$j.bin" 2>"log$j" &
    pids+=("$!")
done
status=0
for pid in "${pids[@]}"; do wait "$pid" || status=1; done
if (( status )); then cat log* >&2; exit 1; fi
./replay "$last" "$jobs" | tee report
python3 -B "$src/special.py" report "$last"
if [[ $last == 12 ]]; then
    python3 -B "$src/history.py"
    "$compiler" -O3 -Wall -Wextra -std=c++17 "$src/triples.cpp" -o triples
    ./triples
fi
