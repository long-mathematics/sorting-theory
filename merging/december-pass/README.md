# Merging inequalities and insertion into partially merged lists

**9 December 2026.** A state consists of two sorted lists of distinct keys, $`A`$ of length $`m`$ and $`B`$ of length $`n`$, together with the outcomes of prior comparisons. Write $`e(P)`$ for its number of possible merged words and $`D(P)`$ for its least worst-case remaining comparison depth. Assume $`1\le m\le n`$ unless otherwise stated. All logarithms are base two.

## One more key at an unspecified rank

Let $`I(P)`$ consist of all words obtained by inserting one additional A anywhere in an old word. In the enlarged A chain the old identities can correspond to different ranks on different inputs. A query identifies an A and a B by their ranks in the two enlarged lists.

**Theorem.** For arbitrary prior comparisons and any $`m\ge1`$, the inequality $`D(I(P))\ge D(P)+1`$ holds whenever $`n\ge(m+1)(2^m-1)`$. It also holds for **every** $`n\ge m`$ when $`m\le3`$.

**An alphabetic search for the old state.** A possible old word is a nondecreasing vector $`x`$ where $`x_i`$ counts the B's before the $`i`$th A. The old comparison constraints are bounds $`l_i\le x_i\le u_i`$ with nondecreasing lower and upper endpoints. Use the actual coordinate extrema, which exist by closure under coordinatewise minima and maxima. After learning the first $`i-1`$ ranks, write $`c_t`$ for the number of continuations with $`x_i=t`$. On its feasible range this sequence decreases weakly. For a smaller feasible rank one may keep any suffix from a larger rank. Let $`C=\sum_t c_t`$. The integer code lengths $`h_t=\lceil\log(C/c_t)\rceil`$ increase weakly and satisfy Kraft's inequality. Place consecutive dyadic blocks of sizes $`2^{-h_t}`$ from left to right starting at zero. Each block starts at a multiple of its length. The associated binary tree has its leaves in the order of the ranks and can therefore be queried using comparisons of $`A_i`$ against B keys. A unary branch can be contracted. A single feasible rank costs zero. On any finished path the ratios $`C/c_t`$ telescope, giving $`D(P)<\log e(P)+m`$.

**Counting insertions.** Mark the added A. There are precisely $`(m+n+1)e(P)`$ marked words. Forgetting which A was marked yields at most $`m+1`$ preimages per member of $`I(P)`$. Consequently $`|I(P)|\ge e(P)(1+n/(m+1))`$. At the stated threshold its logarithm exceeds $`D(P)`$, so the leaf-count bound proves strict growth.

**The finite part for $`m\le3`$.** For one, two or three old A's it suffices to check respectively $`n<2`$, $`n<9`$ and $`n<28`$. We applied the [existing induction and product criterion](../insertion/argument.txt) to this entire remainder. The induction uses only states with the same or fewer A's. If a factor of a disconnected state is used, choose one with a positive number of B's and at least as many B's as A's. A factor with zero A's is immediate because the inserted key can lie on either side of a B. An exterior branch at fixed dimensions has fewer words.

The verifier [three.cpp](three.cpp) enumerates every connected interval in this range. The lower word begins with A and ends with B. The upper word begins with B and ends with A. Their intermediate A counts differ strictly at every internal position. As a separate check on coverage, the number in each rectangle is

~~~math
\binom{m+n-2}{m-1}^2-
\binom{m+n-2}{m-2}\binom{m+n-2}{m}.
~~~

After removing the initial and final steps of each word, this counts pairs of disjoint paths between the two neighboring lattice points at the start and the two at the end. A pair of intersecting paths is put in bijection with paths to the exchanged endpoints by swapping their tails from the first intersection. Every pair to the exchanged endpoints intersects. The verifier checks this count against its actual enumeration.

Across 312,530 connected intervals, 1,651,967 comparison pivots survive the tests on the two strict exterior families. Every one is excluded by one of the independent products in the cited induction. The endpoint penalty is unnecessary throughout this range. The [transcript](three.txt) gives counts by total length. Exact minimax and insertion operations come from the earlier verifier. No randomness or external numerical tables enter.

## Appending after the last old A

Write $`P+A`$ for the state obtained by appending an A to the old A chain, with the prior comparisons retaining their old labels. Let $`w=n-l_m`$ be the largest possible trailing run of B's after the last old A.

**Proposition.** For every such state, $`e(P+A)\ge e(P)(1+w/(m+1))`$. In particular the specific append to A increases optimal depth whenever $`w\ge(m+1)(2^m-1)`$. Exchanging A and B gives the symmetric criterion.

**Proof.** Group old words by their exact prefix through the $`(n-w)`$th B, using the empty prefix when $`n=w`$. With that prefix fixed the suffix has $`k`$ A's and $`w`$ B's, where $`k\le m`$. Inserting an A anywhere in the suffix gives $`k+w+1`$ marked choices. Upon forgetting the mark, regard the *last* A as new. Each of the first $`m`$ A ranks is at most its old value. The inserted or shifted ranks are at least $`n-w=l_m`$, so they meet all their old lower bounds as well. Thus this is a legal member of $`P+A`$. Different prefix groups remain disjoint, and a word in this group has at most $`k+1`$ marked preimages. Sum the lower bound $`1+w/(k+1)\ge1+w/(m+1)`$ over the groups. The alphabetic search bound finishes the depth claim.

Large $`n`$ alone need not make $`w`$ large in a partial state. The assertion that at least one of the two fixed appends increases depth remains open in general. The [earlier structural result](../structural/structural.pdf) covers every partial state with shorter length at most three.

## A bound on the classical row with shorter length 19

Use $`N=20`$ and fix a large-list length $`n`$. Put
$`F(i,j)=M(N,n)-M(N-i,\max(0,n-j))`$ for $`1\le i\le N`$. Given any $`d\le M(N,n)`$ and a cutoff $`J`$, compute lower bounds $`G(i,j)\le F(i,j)`$ for $`0\le j\le J`$. The boundary $`G(N,j)=d`$ is valid. Initialize other rows at $`\min(d,L(i,j))`$ with any certified lower bound $`L`$ on merging an unrestricted rectangle. For $`j\le n`$ the direct sum of two independent merges proves this initialization. For $`j>n`$, $`F(i,j)=M(N,n)`$.

The [previous recurrence](../proof.txt) searches a power-of-two block uniformly. An alphabetic search permits arbitrary block lengths and unequal leaf depths. Suppose the next row $`a_s=G(i+1,j+s)`$ is nondecreasing and choose $`1\le k\le J-j`$. Define

~~~math
b=-\left\lceil\log_2\sum_{s=0}^{k-1}2^{-a_s}\right\rceil .
~~~

Here $`b`$ is the floor of the negative logarithm. The candidate leaf depths $`a_s-b`$ are nonnegative, nondecreasing and obey Kraft's inequality. Compare the first remaining A with the $`k`$th remaining B. If the B is smaller, discard the first $`k`$ B's. Otherwise find the rank $`s<k`$ of the A within the block using those leaf depths, and discard that A and the $`s`$ preceding B's. This gives

~~~math
G(i,j)\ \gets\ \max\left(G(i,j),\,\min\{G(i,j+k),b\}-1\right).
~~~

Formal larger B's can pad a short list. All reachable low-branch leaves then still have the claimed cost bounds, and the high branch disappears if it would discard a padded key. Fill a row from right to left and then replace it by its running maximum from the left, since $`F`$ is nondecreasing in $`j`$. The [checker](verify_tail.py) evaluates all sums of powers of two as integers scaled by $`2^d`$.

Take $`d=L(20,n_0)`$ and $`J=200`$. Any $`n\ge n_0`$ satisfies $`M(20,n)\ge d`$ by monotonicity. Therefore $`G(1,0)\ge1`$ for this one choice of $`d`$ establishes the right inequality throughout that infinite tail. Using only the leaf bound and [Li, Sun and Zhang's tape-merge theorem](https://doi.org/10.4230/LIPIcs.ISAAC.2016.51), a sufficient cutoff is $`n_0=191`$. The tape bound is applied to the shorter dimension $`a`$ and the smaller of the longer dimension and $`\lfloor38a/25\rfloor`$, using monotonicity to pass to the original rectangle.

For a tighter bound we recompute the previously justified [rectangle lower bounds and moving-window upper bounds](../proof.txt). The [row verifier](row19.cpp) fills the rectangles through 20 by 118 and constructs a 4-by-10 window for upper bounds on the smaller rectangles. Using these additional lower bounds in the same alphabetic recurrence gives $`n_0=99`$. Below the cutoff, an extreme A in the first comparison always costs at least $`1+M(19,n)`$ because it can be fixed as the overall minimum or maximum. For each other first comparison its two conditional rectangle bounds, together with monotonicity, give a lower bound on the actual depth. At each integer candidate depth through the smaller rectangle's upper bound, the verifier applies the [conditional upper-bound test](../proof.txt). The [second calculation](plateau.cpp) uses 4-by-11 and 5-by-10 windows at the few surviving lengths, with the 17-by-33 upper bound independently generated by a 5-by-9 window.

For a *first* failure one can impose more. Minimize $`m+n`$ over failures. The [plateau identities](../merging.tex) give $`M(20,n-1)=d`$, $`M(19,n-1)=d-1`$ and $`M(19,n-2)=d-2`$ if the first failure has $`m=19`$. Each is tested against its rectangle bounds. For $`k=1,2`$, removing a $`(1,k)`$ block at either end gives a direct product of exact depth $`k+(d-k)`$. A first query comparing keys in different blocks would waste one comparison on this restriction. Any surviving interior query must therefore belong to the larger factor and have conditional worst depth at most $`d-k`$ in it. The verifier checks both outcomes of all four shifted queries. This test uses the minimality assumption. The preceding unconditional exclusions do not require it.

To refine the public histories, let $`D(P)`$ be the remaining depth after one or more outcomes. To prove $`D(P)\ge g`$, it suffices to show that for **every** available next comparison at least one of its two outcomes has remaining depth at least $`g-1`$. The [child verifier](children.cpp) applies this rule recursively, using the [original cut bounds](../proof.txt) at the leaves. If either outcome of a proposed first comparison has remaining depth at least $`d`$, that comparison cannot start a tree of total depth $`d`$. All of these exclusions are unconditional.

The [certificate](children.txt) records the longer length, the one-based A and B indices, the hypothetical total depth, the number of additional levels searched, and the witnessing branch. Branch 0 means A is greater and branch 1 means A is smaller. A final value of $`-1`$ records that neither branch gave an exclusion at the indicated depth. The [replay](verify_children.py) regenerates the entire unconditional list of root–depth pairs before checking the recorded branches. The memo table uses the complete comparison history key. The dimension and each comparison occupy at most 11 and 12 bits respectively. Fifteen comparisons fit in three unsigned 64-bit words. Redundant outcomes are removed and the surviving comparisons are sorted before lookup. Hash collisions are resolved by comparing all three words. All verifier assertions are enabled.

Separately, a 4-by-12 moving window gives $`M(17,52)\le57`$, improving the earlier upper bound of 58. Substituting it in the conditional upper-bound test eliminates every root at length 54. The [window verifier](windows.cpp) repeats the entire root and depth scan at that length.

The [longer searches](deep.txt) give the tested level and a separate Boolean result for each branch of the remaining first comparison. A zero means that this particular lower-bound recurrence did not exclude the branch at that level. Both outcomes were tested through level 10. At level 11 the smaller-A branch completed, and the greater-A branch was stopped at the research time limit.

**Row-19 result.** The inequality $`M(19,n)+1\le M(20,n)`$ holds for every $`n\ge19`$ except for one unresolved length, $`n=44`$. There the only remaining equality has hypothetical depth 58 and starts by comparing $`A_7`$ with $`B_{15}`$, up to simultaneous reversal. This identifies a necessary condition for equality. It gives no tree of depth 58.

The [second-comparison verifier](seconds.cpp) enumerates every still-undetermined second comparison in the two possible branches of this root. A total depth of 58 leaves at most 56 comparisons after the second query. If either answer at that query has a certified remaining depth of at least 57, the query is excluded. Five second comparisons remain when the seventh A is greater, and six when it is smaller. The [resulting list](seconds.txt) gives the first answer (0 for greater, 1 for less) and the two one-based indices of each surviving second comparison.

| Longer length | Upper bound on $`M(19,n)`$ | Roots after the second rectangle calculation | Roots after the child and window tests |
| ---: | ---: | ---: | ---: |
| 39 | 55 | 3 | 0 |
| 44 | 58 | 17 | 1 |
| 46 | 59 | 11 | 0 |
| 48 | 60 | 8 | 0 |
| 50 | 61 | 1 | 0 |
| 54 | 63 | 4 | 0 |

The first pass left eight lengths. The second calculation also resolved 40 and 42. Its 44 remaining roots were unchanged by the additional first-failure tests. The [complete rectangle table](rectangles-20x118.txt), [row transcript](row19.txt), [second-pass counts](plateau.txt) and [window transcript](windows.txt) give the intermediate results. The [earlier induction](../proof.txt) already proves the left inequality at $`m=19`$ for every length. At $`m=20`$, comparing the two heads gives $`M(20,n+1)\le1+\max(M(19,n+1),M(20,n))`$. The established left inequality at $`(19,n)`$ and the right inequality there imply the left inequality at $`(20,n)`$ for every $`n\ge20`$ other than 44. At 44 the rectangle table gives $`M(19,45)\le58\le M(20,44)`$ directly. The head comparison therefore proves the left inequality for **every** $`n\ge20`$ at $`m=20`$.

## Reproduction

Run from this directory with a C++17 compiler, Boost headers and Python 3.11 or later. The three-key calculation uses 32-bit unsigned path masks with total size at most 30. It finished with undefined-behavior checking enabled.

~~~sh
c++ -O3 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=all three.cpp -o /tmp/merge-three
/tmp/merge-three > /tmp/merge-three.txt
diff -u three.txt /tmp/merge-three.txt
python3 -I -S -B check_counts.py
c++ -O3 -std=c++17 row19.cpp -o /tmp/merge-row19
/tmp/merge-row19 118 > /tmp/merge-row19.txt
diff -u rectangles-20x118.txt /tmp/merge-row19.txt
python3 -I -S -B verify_tail.py /tmp/merge-row19.txt | diff -u row19.txt -
c++ -O3 -std=c++17 plateau.cpp -o /tmp/merge-plateau
/tmp/merge-plateau > /tmp/merge-plateau.txt
diff -u plateau.txt /tmp/merge-plateau.txt
python3 -I -S -B verify_children.py
c++ -O3 -std=c++17 seconds.cpp -o /tmp/merge-seconds
/tmp/merge-seconds | diff -u seconds.txt -
c++ -O3 -std=c++17 windows.cpp -o /tmp/merge-windows
/tmp/merge-windows | diff -u windows.txt -
# Optional, longer searches on the remaining first comparison
c++ -O3 -std=c++17 children.cpp -o /tmp/merge-children
cut -d " " -f1-6 deep.txt | /tmp/merge-children branch | diff -u deep.txt -
~~~

The independent [count test](check_counts.py) enumerates the allowable words of 2,667 small rank intervals and checks both insertion bounds and the alphabetic depth bound. The row-19 inputs and search model follow [Li, Sun and Zhang, Section 7](https://arxiv.org/abs/1610.03266). We found no primary source settling the unrestricted merging conjecture.
