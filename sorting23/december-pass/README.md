# Restrictions on sorting 23 keys in 75 comparisons

The [last-key theorem](last-key.md) applies to every 75-comparison tree. Some input must bring every key into a comparison by the 67th comparison. Only two dual residual orders survive the analogous test at comparison 66.

## Sorting prescribed blocks

**Restricted optimum.** Partition 23 distinct keys into two, three, four or five nonempty blocks before seeing their values. First sort each block, using only within-block comparisons until every block is sorted. Then allow arbitrary comparisons. The minimum worst-case cost over these strategies is **76**. The lower bound holds for every partition in this range, even when results in one block influence the next comparison in another block. For the upper bound, choose a block of 22 keys and a singleton. Sorting the block takes 71 comparisons, and inserting the last key into one of 23 positions takes at most five.

The unrestricted bounds are 75 and 76. The lower bound counts the 23! total orders. The Ford–Johnson algorithm gives the upper bound. Stober and Weiß's Table 7 gives the exact sorting numbers through 22. Peczarski's earlier paper covers the two-block split-and-merge case below 47 keys. The calculation here treats more blocks and allows an unrestricted final merge of all blocks. [Stober and Weiß](https://arxiv.org/pdf/2206.05597) · [Peczarski](https://doi.org/10.1016/j.ipl.2006.09.001) · [Knuth's update on 23 elements](https://cs.stanford.edu/~knuth/aa.html)

## Reduction to disjoint chains

Write $`S(k)`$ for the worst-case optimum on $`k`$ unordered keys and $`D(P)`$ for the remaining optimum from a known order $`P`$. For fixed block sizes $`k_1,\ldots,k_b`$, let $`C`$ be the disjoint union of chains of these lengths. The exact optimum with this first-phase rule is

```math
\sum_{i=1}^b S(k_i) + D(C).
```

To see the lower bound, track each block's remaining optimal depth. On a comparison within that block, reply along a child with larger remaining depth. The two-child recurrence for $`D`$ shows that this decreases the block's depth by at most one. These replies can be combined because comparisons in other blocks add no internal relations. When every block is sorted, all depths have fallen to zero, and every interleaving of the resulting chains is still possible. The upper bound sorts each block optimally and then merges optimally.

A second consequence reduces the number of necessary searches. Start with a submultiset of the prescribed sorted blocks and leave every other key as a singleton. If that residual problem exceeds the remaining budget, the whole profile is impossible. Otherwise a purported full-profile merger would give an algorithm for the smaller profile's residual problem by first sorting the omitted blocks optimally, then running the merger. This costs exactly the difference of the two allocated first-phase budgets in the worst case, followed by at most the full profile's residual budget.

## Enumeration

There are 1,254 integer partitions of 23 into at least two parts, including the partition into 23 singletons. For each, let $`r=75-\sum_i S(k_i)`$. If $`23!/\prod_i k_i!>2^r`$, leaf counting rules out the profile. This excludes 1,146 profiles. The exact residual tests below exclude 39 more, using the submultiset argument. Singleton parts in the residual columns are implicit.

| Presorted block sizes | Remaining comparisons tested | Consistent orders |
| --- | ---: | ---: |
| 6 | 65 | 35,905,578,804,006,912,000 |
| 9 | 56 | 71,241,227,785,728,000 |
| 21 | 9 | 506 |
| 3, 5 | 65 | 35,905,578,804,006,912,000 |
| 4, 5 | 63 | 8,976,394,701,001,728,000 |
| 10, 10 | 31 | 1,963,217,256 |
| 5, 5, 10 | 39 | 494,730,748,512 |

The verifier tests all incomparable comparisons up to interchange of isolated singleton and two-point components. It counts both outcome sizes using the lattice of order ideals. For every admissible comparison it recursively refutes a child at budget $`r-1`$. The published seven root outcomes are reproducible with the same verifier used in the original sorting note. The C++ implementation stores full relabelled orders on cache hits.

| Number of blocks | Excluded by counting | Further exclusions | Undecided |
| ---: | ---: | ---: | ---: |
| 2 | 10 | 1 | 0 |
| 3 | 43 | 1 | 0 |
| 4 | 93 | 1 | 0 |
| 5 | 139 | 2 | 0 |
| 6 | 160 | 1 | 2 |
| All block counts | 1,146 | 39 | 69 |

At six blocks the only surviving profiles are $`(1,2,5,5,5,5)`$ and $`(2,2,2,2,5,10)`$. The all-singleton profile allows every sorting strategy and also survives. These 69 cases are undecided by the tests.

The two six-block profiles allow respectively five and seven types of first merge comparison under the one-step leaf bound, after exchanging identical chains and reversing all chains together. The remaining budgets are 46 and 42. For ranks $`i,j`$ in chains of lengths $`a,b`$, group the interleavings by the number $`t`$ of keys from the second chain before the $`i`$th key of the first. The fraction in which that key precedes the $`j`$th key of the second chain is

```math
 \frac{1}{\binom{a+b}{a}}\sum_{t=0}^{j-1}
 \binom{i-1+t}{t}\binom{a+b-i-t}{b-t}.
```

Multiplying each answer probability by the total number of extensions gives the exact leaf count. The verifier prints the surviving types as $`(a,b,i,j)`$. On each profile a direct residual search reached a 180-second limit, and the [two-outcome solver](../code/primary.cpp) reached one million counted calls. Both profiles remain undecided. [Commands and search transcripts](six-block-search.txt)

## Reproduction

Run the following from this directory. It compiles the [existing exact verifier](../code/verify.cpp), reruns all seven searches and then enumerates the profiles. Python 3.11 or later and a C++20 compiler with 128-bit unsigned integers suffice. [Driver](check.py) · [Expected output](expected.txt)

~~~sh
python3 -B check.py | diff -u expected.txt -
~~~
