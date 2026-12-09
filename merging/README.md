# Optimal merging

Start with [Knuth’s merging conjecture](merging.pdf). Pages 1–5 give the growth argument, page 6 outlines the finite verification, and page 7 describes a possible route to the general case. The conjecture remains unresolved here.

Let $M(m,n)$ be the minimum worst-case number of comparisons needed to merge two sorted lists of distinct keys. For $1 \le m \le n$, Knuth conjectured that

```math
M(m,n+1) \le M(m,n)+1 \le M(m+1,n).
```

The right inequality says that adding a key to the shorter list costs at least one extra comparison in the worst case. It implies the left inequality by induction on $m$, using a comparison of the first key of each list. See [the induction in Section 7](proof.txt).

## Two bounds for unequal lengths

The [main argument](merging.pdf) bounds the increase for all $N \ge 2$ and $n \ge 1$ without using the finite computation.

```math
M(N,n)-M(N-1,n) > \log_2(1+n/N)-11\log^* N.
```

Set $N=m+1$. The two papers give different sufficient conditions for both inequalities.

| Argument | Sufficient condition |
| --- | --- |
| [Unequal lengths](preliminary/merging.pdf) | $n \ge 2N^{13/6}$ |
| [Growth bound](merging.pdf) | $`n \ge N\,2^{11\log^* N}`$ |

Here $`\log^* N`$ counts base-two logarithms until the value is at most one. Either condition suffices, so one may take the smaller threshold. The first can give the better numerical bound, while the second grows more slowly asymptotically.

## A bounded computation for unbounded lengths

The [detailed proof](proof.txt) explains how 581 finite pairs and an argument for the remaining lengths cover every $1 \le m \le 18$ and $n \ge m$. The same induction gives the left inequality for $m=19$ as well.

Of the 581 pairs, 16 required inspecting individual first comparisons. After accounting for reversal, conditional bounds settled 102 candidate first comparisons. Seven required looking further into the decision tree. The [verification instructions](README.txt) describe how to reproduce the [table](check.txt), regenerate the [two starting bounds](seeds.txt), and compare the implementation with [direct minimax calculations](audit.txt).

## Where could a first counterexample occur?

Suppose the conjecture fails and choose a failure with the smallest $m+n$. The induction above rules out a first failure on the left. Since adding a key cannot reduce the optimal depth, the two depths on the right must coincide. With $N=m+1$, the [argument on page 5](merging.pdf) gives

```math
M(N,n)=M(m,n)=M(N,n-1)=d, \qquad M(m,n-1)=d-1, \qquad M(m,n-2)=d-2.
```

Combining the finite result, the two sufficient conditions above and [Li, Sun and Zhang’s tape merge theorem](https://arxiv.org/abs/1610.03266) gives the necessary restrictions

```math
m \ge 19, \qquad \frac{38N}{25} < n < \min\left(2N^{13/6},\,N\,2^{11\log^* N}\right).
```

For $m=19$ the December calculation leaves **one possible longer length, 44**. Up to reversing both lists, only the first comparison of the seventh A with the fifteenth B in the larger rectangle remains. The right inequality holds at every other length in this row. The left inequality at shorter length 20 holds for every admissible length, including 44. [Proof, root counts and exact verifiers](december-pass/)

## Two different extension questions

* **Append a new maximum to one list.** [Extending partially merged lists](structural/structural.pdf) asks whether at least one of the two possible appends increases the optimal depth. The note treats shorter lengths through three and certain terminal blocks. In the page 5 argument, the exceptional comparisons between terminal keys and the last old key of the opposite list are left unspecified. The counterexample on page 4 concerns a stronger condition. The [earlier enumeration](preliminary/results/check.txt) goes through 15 old keys.
* **Insert a key at an unspecified rank.** The [insertion argument](insertion/argument.txt) gives a different sufficient condition. The [local check](insertion/check.txt) covers 8,205,595 connected states through total length 16. Of 26,273,743 candidate pivots, 11,936 needed an extra comparison at the boundary between the two factors.

The [December extension theorem](december-pass/) proves growth for insertion at an unspecified rank at all longer lengths when the shorter length is at most three. For larger shorter lengths it gives a sufficient condition on the ratio of lengths, and for a fixed append a condition on the maximum possible trailing run. Both general extension questions remain open. Neither is an assumption of the two-list computation above.

## Reproduction

Run from this directory. The main script builds in a temporary directory and compares its output with the reference files. The earlier enumeration accepts a smaller cutoff, such as 10, for a quicker run.

```bash
bash verify.sh
bash preliminary/reproduce.sh 15
(cd structural && python3 -B verify.py | diff -u verification.txt -)
```
