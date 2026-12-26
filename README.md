# Sorting theory

How much can a comparison tell us? How many moves does sorting take when the only allowed move reverses a prefix? These projects study the cost of sorting through partial orders, comparison trees and permutations.

| Problem | Main manuscript | Scope of the proposed result |
| --- | --- | --- |
| Gold partition and 1/3–2/3 conjectures | [Gold partitions and balanced comparisons](balanced-comparisons/manuscript/gold-width-three.pdf) | Computer-assisted proofs through width three and a classification of equality in that range. |
| Optimal merging | [Knuth’s merging conjecture](merging/merging.pdf) | Both inequalities for every shorter length up to 18 and for sufficiently unequal lengths. |
| Sorting 23 distinct elements | [Can 75 comparisons suffice?](sorting23/sorting-23.pdf) | A necessary condition on every candidate and an obstruction to a class of insertion strategies. |
| Pancake sorting | [Prefix reversals and block histories](pancake/) | A sharp $13/12$ ceiling for a method that tracks joint histories on overlapping intervals of arbitrary length. The unrestricted constant remains open. |

**11 December 2026.** A [rank-interval test for gold partitions](balanced-comparisons/insertion-cuts/) extends the chain-insertion criterion from Left to Solve. The note includes a proof, a partial Lean formalization and exact checks on examples from both branches of the reduction.

**9 December 2026.** The research gives a uniform gap above one third for width exactly three, a sharp two-comparison bound at large incomparability degree, new merging bounds and an exact restricted sorting number for 23 keys. The unrestricted conjectures remain open. The notes include proofs, programs, reproduction commands and the scope of each check. [December research and open problems](RESEARCH-2026-12-09.md)

## Balanced comparisons

Every total order consistent with the comparisons so far is a linear extension. Whenever more than one extension remains, can we compare two elements so that each answer leaves at least a third of the extensions possible?

**Hexagon published version 1 on 8 December 2026.** [Public record and paper](https://hexagonmath.org/2612.00793v1)

The [consolidated paper](balanced-comparisons/manuscript/) gives both a two-comparison gold partition and a separate proof of ordinary balance for every finite nonchain of width at most three. It rules out equality at width exactly three. See the [versioned certificates and verification programs](https://github.com/long-mathematics/sorting-theory/releases/tag/width-three-v1.0.0) and [reference audit](balanced-comparisons/manuscript/reference-audit.md).

The [earlier draft](balanced-comparisons/papers/width-three.pdf) includes additional observations for arbitrary width. The [reading guide](balanced-comparisons/README.md) maps the proof to its certificates and indexes 13 companion papers. Two starting points for the general case are the [leading minimum](balanced-comparisons/papers/winner.pdf) and a [local criterion at a comparison cut](balanced-comparisons/papers/boundary.pdf).

### Related conjectures and large-width estimates

The [research index](balanced-comparisons/related/README.md) distinguishes exact computations, proposed proofs and consequences of earlier results.

| Problem | Scope and evidence |
| --- | --- |
| Equality at one third | [A proposed classification through width three](balanced-comparisons/equality/README.md) with 81 additional polynomial certificates |
| The proposed $14/39$ bound | [A direct check of the known ten-point example](balanced-comparisons/related/README.md#a-ten-point-counterexample-to-the-proposed-width-three-bound) gives $6/17$ |
| Gold partitions | [A proposed proof for width at most three](balanced-comparisons/related/gold/README.md) with two exact implementations, 441 polynomial certificates and 183 prefix exclusions |
| Kahn–Saks | [A proof audit](balanced-comparisons/related/aires-audit.md) of Max Aires's large-width theorem, followed by [our proposed extension](balanced-comparisons/related/aires-extensions.md) and a [refined rate](balanced-comparisons/related/multiscale.md) of $O((\log w)^{-1/7})$ for the shortfall from a half split |
| Incomparable partners | [Rank variance and range](balanced-comparisons/related/range.md) and [near-half comparisons on every branch](balanced-comparisons/related/large-degree.md) |

The [width-three proof audit](balanced-comparisons/audit/README.md) covers both the balance and gold partition arguments. It includes verification transcripts and code for testing the counting inequalities on small orders.

The proposed rate is asymptotic. It does not decide whether a one-third split is always possible at the remaining widths. The scripts check finite enumerations and certificates. The analytic estimates require separate review.

## Optimal merging

Let $M(m,n)$ be the least worst-case number of comparisons needed to merge two sorted lists of distinct keys. For $1 \le m \le n$, Knuth’s conjecture asks whether

```math
M(m,n+1) \le M(m,n)+1 \le M(m+1,n).
```

The [finite calculation and tail argument](merging/proof.txt) cover both inequalities for $m \le 18$ with no upper bound on $n$. The left inequality also follows for $m=19$. A separate [growth argument](merging/merging.pdf) covers $n \ge m^{1+\varepsilon}$ for each fixed $`\varepsilon>0`$ and all sufficiently large $m$.

The [December merging results](merging/december-pass/) treat insertion after an arbitrary comparison history and further restrict a possible first failure of Knuth’s inequalities. The [merging guide](merging/README.md) compares the two explicit bounds and distinguishes two ways to add a key to a partially merged state.

## Sorting 23 elements

Counting leaves gives a lower bound of 75 comparisons. Ford–Johnson uses at most 76. The [research note](sorting23/sorting-23.pdf) identifies two obstacles for a 75-comparison algorithm.

* Call a key touched once it has participated in a comparison. On some input, by comparison 70 at least seven touched keys must lie outside a longest chain of touched keys.
* Compare ten disjoint pairs, then sort their winners using only comparisons between winners. Twelve keys now await insertion. No strategy can guarantee 75 comparisons if it first chooses a nonempty proper subset of those keys and fully inserts it before comparing any of the others.

The second argument excludes [all 2,046 subset choices](sorting23/code/check.py). It leaves open strategies that interleave work across all twelve pending elements.

The [December sorting results](sorting23/december-pass/) give an exact optimum of 76 when two to five prescribed blocks must be sorted before the first cross-block comparison. They also give a necessary condition on when the last untouched key enters a comparison in an unrestricted 75-comparison tree.

## Pancake sorting

**25 December 2026.** [Two ways to process a shared pancake](pancake/modes/) proves a sharp $13/12$ limit for the two-surplus test on 75,461 blocks. The uncapped theorem covers three specified alphabets at every length. On the full alphabet, a window beating $13/12$ would need defect at least 14.

A prefix reversal can change several blocks at once. How much can we prove about the total cost by studying each block separately? The [research note](pancake/) checks 4,903,960 blocks and shows where tracking the final orientations loses information. The [capacity theorem](pancake/capacity/) uses 2,259,907 verified histories to identify a sharp limit of the method. The [two-surplus theorem](pancake/surplus/) keeps the trajectory of a block that pays an extra endpoint and shows exactly how this can strengthen a lower bound. See the [audit and reproduction instructions](pancake/AUDIT.md).

## Reproduce the checks

Run these commands from the repository root with Python 3.11 or later and assertions enabled. They use the standard library.

```bash
(cd balanced-comparisons && python3 -I -S -B verify_all.py)
python3 -I -S -B balanced-comparisons/related/verify.py
(cd merging/structural && python3 -B verify.py | diff -u verification.txt -)
python3 -B sorting23/code/check.py
```

The [balanced-comparison transcript](balanced-comparisons/verified.txt) includes separate replays of 6,309 linear and 354 quadratic certificates. The [additional transcript](balanced-comparisons/related/verified.txt) covers the equality and gold partition cases, the ten-point example and the finite tests of degree loss. The structural check recomputes the small merging examples. The sorting audit uses the saved [search evidence](sorting23/evidence/) to recompute the batch inequalities.

For the larger computations, see the [merging requirements](merging/README.txt) and [sorting23 requirements](sorting23/README.txt). The merging checks use GCC, C++17 and Boost. The sorting searches use C++20, CaDiCaL, Kissat and DRAT-trim. Allow several GiB of memory and disk space.

```bash
bash merging/verify.sh
bash merging/preliminary/reproduce.sh 15
bash sorting23/reproduce.sh
```

## Related research

The algorithm-specific projects maintain their own manuscripts, audit notes, and experiments.

* [Quicksort](https://github.com/long-mathematics/quicksort-conjectures) covers limiting distributions, comparison costs, and pivot selection.
* [Heapsort](https://github.com/long-mathematics/heapsort-conjectures) covers comparison and move counts in heap construction and heapsort.
* [Shellsort](https://github.com/long-mathematics/shellsort-conjectures) covers gap sequences and the analysis of individual passes.
