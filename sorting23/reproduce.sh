#!/bin/bash
# Dependencies: g++ with C++20 and __uint128_t, Python >=3.9, CaDiCaL,
# Kissat and drat-trim. Use a temporary copy to preserve supplied evidence.
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
echo "New verification directory: $work"
cp -R code "$work/"
cp evidence/witnesses.json "$work/"
cd "$work"
mkdir evidence
for exe in residual weight verify height alt primary; do
    g++ -std=c++20 -march=native -O3 "code/$exe.cpp" -o "$exe"
done
mv witnesses.json evidence/
./primary 10 1 41 24 100000000 12 10 >evidence/ins12 2>&1
./primary 10 3 39 23 100000000 >"evidence/r10 3 39" 2>&1
for x in '59 pairs 6 1' '47 pairs 9 1' '39 pairs 10 3' '41 pairs 10 1 12 10';do
    echo "Checking $x"
    CACHE_BITS=24 ./verify $x | tee "evidence/$x"
done
for k in 4 5; do ./weight $k | tee "evidence/weight$k.log"; done
python3 code/check.py --inputs >evidence/small.in
./residual <evidence/small.in >evidence/small.out
python3 code/check.py
./height 6 23 evidence/6.body >evidence/6.h 2>evidence/6.log
bash code/satcheck.sh evidence/6
python3 code/depth.py evidence/6
./alt 6 23 >evidence/alt6.log 2>&1
grep -Fx REFUTED evidence/alt6.log
echo "Completed all checks in $work"
