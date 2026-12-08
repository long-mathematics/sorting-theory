#!/usr/bin/env bash
# Build in a temporary directory, leaving the reference outputs untouched.
set -euo pipefail
cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cxx=${CXX:-g++}
flags=(-O3 -std=c++17)
check() {
  local name=$1 src=$2 expected=$3
  shift 3
  echo "Checking $name"
  "$cxx" "${flags[@]}" "$@" "$src" -o "$tmp/$name"
  if [[ $name == pivots ]]; then
    "$tmp/$name" 16 > "$tmp/out"
  else
    "$tmp/$name" > "$tmp/out"
  fi
  diff -u "$expected" "$tmp/out"
  tail -n 1 "$tmp/out"
}
target=${1:-all}
case "$target" in
  all|rectangles|seeds|audit|pivots) ;;
  *) echo 'Use all, rectangles, seeds, audit or pivots' >&2; exit 2 ;;
esac
if [[ $target == all || $target == rectangles ]]; then check rectangles rectangles.cpp check.txt; fi
if [[ $target == all || $target == seeds ]]; then check seeds rectangles.cpp seeds.txt -DVERIFY_SEEDS; fi
if [[ $target == all || $target == audit ]]; then check audit audit.cpp audit.txt -D_GLIBCXX_ASSERTIONS -fsanitize=undefined -fno-sanitize-recover=all; fi
if [[ $target == all || $target == pivots ]]; then check pivots insertion/pivots.cpp insertion/check.txt -march=native; fi
