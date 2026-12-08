#!/bin/bash
set -eu
x=$1
test -s "$x.h"
cat "$x.h" "$x.body" > "$x.cnf"
status=0
cadical -q "$x.cnf" "$x.drat" > "$x.cadical" || status=$?
test "$status" = 20
status=0
kissat -q "$x.cnf" > "$x.kissat" || status=$?
test "$status" = 20
drat-trim "$x.cnf" "$x.drat" > "$x.checked"
grep -F 's VERIFIED' "$x.checked"
