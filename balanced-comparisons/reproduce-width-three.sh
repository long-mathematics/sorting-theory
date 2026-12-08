#!/bin/sh
# Run from any directory. No dependency on an optimizer or a network.
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
if [ -f WIDTH-SHA256SUMS ]; then
    sha256sum -c WIDTH-SHA256SUMS
fi
run() {
    printf 'Running %s\n' "$1"
    python3 -I -S -B "$1"
}
{
    run equality/check.py
    run related/gold/check.py
    run related/gold/replay.py
    run related/w10.py
} > "$work/proofs"
cat "$work/proofs"
diff -u width-three-verified.txt "$work/proofs"
case ${1-} in
    '') exit 0 ;;
    --audit) ;;
    *) echo "Usage: sh reproduce-width-three.sh [--audit]" >&2; exit 2 ;;
esac
{
    for audit in linear coverage censuses cutoff; do
        python3 -I -S -B "audit/$audit.py"
    done
    "${CXX:-c++}" -std=c++17 -O3 -Wall -Wextra audit/events.cpp -o "$work/events"
    "$work/events" 8
} > "$work/audit"
cat "$work/audit"
diff -u audit/results.txt "$work/audit"
