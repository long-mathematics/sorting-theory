# Optimal merging

Start with [Knuth’s merging conjecture](merging.pdf). Pages 1–5 give the growth argument, page 6 outlines the finite verification, and page 7 describes a possible route to the general case. The conjecture remains unresolved here.

## Two bounds for unequal lengths

Write $N=m+1$ for the incremented shorter length. The two papers give different sufficient conditions for both inequalities.

| Argument | Sufficient condition |
| --- | --- |
| [Unequal lengths](preliminary/merging.pdf) | $n \ge 2N^{13/6}$ |
| [Growth bound](merging.pdf) | $n \ge N\,2^{11\log^* N}$ |

Here $\log^* N$ counts base-two logarithms until the value is at most one. Either condition suffices, so one may take the smaller threshold. The first can give the better numerical bound, while the second grows more slowly asymptotically.

## A bounded computation for unbounded lengths

The [detailed proof](proof.txt) explains how 581 finite pairs and an argument for the remaining lengths cover every $1 \le m \le 18$ and $n \ge m$. The [verification instructions](README.txt) describe how to reproduce the [table](check.txt), regenerate the [two starting bounds](seeds.txt), and compare the implementation with [direct minimax calculations](audit.txt).

## Two different extension questions

* **Append a new maximum to one list.** [Extending partially merged lists](structural/structural.pdf) asks whether at least one of the two possible appends increases the optimal depth. The note treats shorter lengths through three and certain terminal blocks. In the page 5 argument, the exceptional comparisons between terminal keys and the last old key of the opposite list are left unspecified. The counterexample on page 4 concerns a stronger condition. The [earlier enumeration](preliminary/results/check.txt) goes through 15 old keys.
* **Insert a key at an unspecified rank.** The [insertion argument](insertion/argument.txt) gives a different sufficient condition. The [local check](insertion/check.txt) covers connected states through total length 16.

Both general extension questions remain open in these notes. Neither is an assumption of the two-list computation above.

## Reproduction

Run from this directory. The main script builds in a temporary directory and compares its output with the reference files. The earlier enumeration accepts a smaller cutoff, such as 10, for a quicker run.

```bash
bash verify.sh
bash preliminary/reproduce.sh 15
(cd structural && python3 -B verify.py | diff -u verification.txt -)
```
