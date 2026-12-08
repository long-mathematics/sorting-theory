# Sorting theory

How much can a single comparison tell us, and how many comparisons does a complete sort require? These three projects study the questions through partial orders, merging, and comparison trees.

| Problem | Main manuscript | Scope of the proposed result |
| --- | --- | --- |
| 1/3–2/3 conjecture | [Balanced comparisons through width three](balanced-comparisons/papers/width-three.pdf) | A computer-assisted argument for finite nonchains of width at most three, with additional restrictions in arbitrary width. |
| Optimal merging | [Knuth’s merging conjecture](merging/merging.pdf) | Both inequalities for every shorter length up to 18 and for sufficiently unequal lengths. |
| Sorting 23 distinct elements | [Can 75 comparisons suffice?](sorting23/sorting-23.pdf) | A necessary condition on every candidate and an obstruction to a class of insertion strategies. |

**Research status · 8 December 2026.** These AI-assisted drafts are open for independent review. All three unrestricted questions remain unresolved here. The checks below test specific calculations. The arguments connecting those calculations to comparison trees and partial orders also need mathematical review.

## Balanced comparisons

Every total order consistent with the comparisons so far is a linear extension. Whenever more than one extension remains, can we compare two elements so that each answer leaves at least a third of the extensions possible?

The [main paper](balanced-comparisons/papers/width-three.pdf) treats orders in which no four elements are pairwise incomparable. The [reading guide](balanced-comparisons/README.md) maps the proof to its certificates and indexes 13 companion papers. Two starting points for the general case are the [leading minimum](balanced-comparisons/papers/winner.pdf) and a [local criterion at a comparison cut](balanced-comparisons/papers/boundary.pdf).

## Optimal merging

Let $M(m,n)$ be the least worst-case number of comparisons needed to merge two sorted lists of distinct keys. For $1 \le m \le n$, Knuth’s conjecture asks whether

$$
M(m,n+1) \le M(m,n)+1 \le M(m+1,n).
$$

The [finite calculation and tail argument](merging/proof.txt) cover both inequalities for $m \le 18$ with no upper bound on $n$. The left inequality also follows for $m=19$. A separate [growth argument](merging/merging.pdf) covers $n \ge m^{1+\varepsilon}$ for each fixed $\varepsilon>0$ and all sufficiently large $m$.

The [merging guide](merging/README.md) compares the two explicit bounds and distinguishes two ways to add a key to a partially merged state.

## Sorting 23 elements

Counting leaves gives a lower bound of 75 comparisons. Ford–Johnson uses at most 76. The [research note](sorting23/sorting-23.pdf) identifies two obstacles for a 75-comparison algorithm.

* Call a key touched once it has participated in a comparison. On some input, by comparison 70 at least seven touched keys must lie outside a longest chain of touched keys.
* Compare ten disjoint pairs, then sort their winners using only comparisons between winners. Twelve keys now await insertion. No strategy can guarantee 75 comparisons if it first chooses a nonempty proper subset of those keys and fully inserts it before comparing any of the others.

The second argument excludes [all 2,046 subset choices](sorting23/code/check.py). It leaves open strategies that interleave work across all twelve pending elements.

## Reproduce the checks

Run these commands from the repository root with Python 3.11 or later and assertions enabled. They use the standard library.

```bash
(cd balanced-comparisons && python3 -I -S -B verify_all.py)
(cd merging/structural && python3 -B verify.py | diff -u verification.txt -)
python3 -B sorting23/code/check.py
```

The [balanced-comparison transcript](balanced-comparisons/verified.txt) includes separate replays of 6,309 linear and 354 quadratic certificates. The structural check recomputes the small merging examples. The sorting audit uses the saved [search evidence](sorting23/evidence/) to recompute the batch inequalities.

For the larger computations, see the [merging requirements](merging/README.txt) and [sorting23 requirements](sorting23/README.txt). The merging checks use GCC, C++17 and Boost. The sorting searches use C++20, CaDiCaL, Kissat and DRAT-trim. Allow several GiB of memory and disk space.

```bash
bash merging/verify.sh
bash merging/preliminary/reproduce.sh 15
bash sorting23/reproduce.sh
```

## Related research

The algorithm-specific projects maintain their own manuscripts, audit notes, and experiments.

* [Quicksort](https://github.com/long-mathematics/quicksort-conjectures) covers limiting distributions, comparison costs, and pivot selection.
* [Shellsort](https://github.com/long-mathematics/shellsort-conjectures) covers gap sequences and the analysis of individual passes.
