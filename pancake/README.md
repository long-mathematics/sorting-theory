# Pancake sorting by prefix reversals

**Research note · 23 December 2026 · Computer-assisted results**

How many prefix reversals suffice to sort every permutation of $n$ distinct labels? Write $P(n)$ for the maximum of the shortest sorting distances. The unrestricted problem remains open. The bounds used here are

$$
\frac{13}{12}\le\liminf_n P(n)/n\le\limsup_n P(n)/n\le\frac43.
$$

The lower bound is due to [Daniil Shapko](https://hexagonmath.org/2612.01895v1). The upper bound is reported by [Qin, Sun and Wang](https://arxiv.org/abs/2612.29200). Neither convergence nor a matching bound for all stacks is established here.

## Results

* **25 December 2026.** [Two ways to process a shared pancake](modes/) closes the remaining 632 cases of the two-surplus test. Its sharp coefficient is $13/12$ on all 75,459 positive-baseline blocks through size eleven together with $M,C$. Without a cap, we prove the same ceiling on three specified alphabets at every length and on the full 75,461-block alphabet through defect 13.

* **Keeping the history at price two.** The [two-surplus theorem](surplus/) raises a 38-letter window’s certified charge from four to five. The resulting method has sharp coefficient $13/12$ on 74,829 specified blocks. On a subset of 65,038, we construct complete joint histories of arbitrary length at unit price per block.

* **Overlapping histories of arbitrary length.** The [capacity theorem](capacity/) proves a sharp $13/12$ ceiling for a method that retains a joint history on each run of blocks at baseline charge and starts afresh at each block above baseline. It covers all eligible sizes. An independent program replayed the 2,259,907 finite witnesses.

* **A sharp limit for a block method.** When only the two final boundary signs are shared between adjacent blocks, the optimal coefficient for the relaxation defined below is $15/14$ through size 11 and $13/12$ through size 12. In the latter range Shapko's block $C$ is the unique extremal block. A quantitative estimate also covers arbitrary mixtures of the 4,903,960 eligible blocks.
* **History constraints give strictly stronger bounds.** In the 30-letter example $D\oplus A\oplus E$, the two pairs admit compatible final signed middle words at unit charge per block. They cannot realize a common trajectory. The total charge is at least four. This improves the lower bound for repeated copies of this particular example by a linear amount over the sign calculation.

The [audit](AUDIT.md) gives attribution, proof checks and reproduction details. Run the complete verification from the repository root with

~~~bash
JOBS=8 bash pancake/run.sh full
~~~

The default quick check covers the census through size eight and selected single blocks. See [verification output](results.txt).

## 1. Blocks, signs and charge

Write $U\oplus V$ for concatenating $U$ with $V$ shifted up by the length of $U$. A block $W$ of length $s$ is eligible when it starts with 1 and the extended word $W(s+1)$ has no neighboring values differing by one. We study direct sums of eligible blocks, with a fixed eligible guard at either end. The guards allow every block under test to have outside letters on both sides. For example one can take both guards equal to $R=(1,5,7,3,6,4,2)$.

We use the port construction and local projection in [Shapko, §§3–5](https://hexagonmath.org/pdf/2612.01895v1). Here are the details needed for the reduction. Append the plate $N+1$ to a stack of size $N$. Initially the two sides of pancake $i$ are $+i,-i$ in top-to-bottom order. Reverse and negate a prefix in each flip. The final signs are unrestricted. A contact pairs the facing sides of consecutive pancakes, including the plate. With first signed letter $t$, last flipped letter $x$ and next letter $y$, the flip removes $\{-x,y\}$ and inserts $\{t,y\}$. The free port changes from $t$ to $-x$.

No initial contact can survive, including at a block boundary. Exactly $N$ inserted occurrences survive. Call the other occurrences temporary, counting a reinserted contact anew. A block on $[a,a+s)$ owns $-a$, $+(a+s)$ and both ports at strict interior labels. Give the first guard the initial free port as well. These sets partition the ports. The charge $h$ counts owned endpoints on temporary insertions with multiplicity. Thus for $L$ flips,

$$
2(L-N)=\sum h.
$$

### Projected histories

For an interior block put $b=s+1$. Keep the signed labels $a,\ldots,a+s$, shifted in absolute value to $1,\ldots,b$. Replace maximal outside runs by single zeros. The start is $0\,W\,b\,0$ and the unsigned goal is $0\,1\cdots b\,0$. At each step double every zero, reverse and negate a prefix of length at least two leaving a nonempty suffix, then coalesce zeros. This includes every physical move up to stuttering. In a run cut in two, use one zero on each side. A cut strictly inside a leading outside run can be omitted.

Set $p(u)=0$ for $u\in\{0,1,-b\}$ and 1 otherwise. Let $G(i,j)$ indicate consecutive absolute labels for two nonzeros. With a zero, it indicates that the other absolute label is 1 or $b$. The step price is

$$
G(x,y)(p(-x)+p(y))+(1-G(t,y))(p(t)+p(y)).
$$

This is nonnegative. The potential $Q$ sums $G(i,j)(p(-i)+p(j))$ over adjacent positions. A reversal preserves internal summands and zero compression preserves the sum. The price equals insertion weight $p(t)+p(y)$ plus the decrease in $Q$. At the start $Q=0$, and at a goal $Q=2s$ since each owned port has a good contact. Thus cumulative price at the goal equals the charge of a physical path. A path in the projected graph may have no physical lift.

### Deletion

A block of charge one with final boundary signs $++$ can be deleted at a saving of at least $s+1$ flips. This is the one-charge case of Shapko's visit argument. Initially and finally the owned ports are paired internally. Every contact crossing the ownership boundary is therefore temporary. At a time with the free port outside, the number of crossing contacts is even and hence zero. An internal temporary insertion would cost two endpoints.

Between successive such outside times, a visit with the free port inside at intermediate times changes only contacts incident to the block. Indeed at entry the removed pair is internal, at exit the inserted pair is internal, and in between both old and new free ports are inside. All outside contacts agree at the two ends of a visit. At either endpoint the owned ports and the physical edges of the strict interior pancakes form a single path between the two boundary ports, since no cycle is possible in the stack. After erasing the block the outside words therefore agree. Remove the visits and project remaining flips by erasure. The visits account for all $s$ permanent insertions incident to the block and its one temporary crossing. This proves the saving. The surviving blocks are analyzed afresh after deletion.

## 2. The sharp coefficient of the sign calculation

For each block form a two-by-two matrix $T_W$. Its entry $T_W(i,j)$ is the least price of a projected history reaching boundary signs $i,j$, **excluding** the price-one $++$ histories. A missing entry has value infinity. Use ordinary addition along a sequence of transitions and minimize over intermediate signs. Both exterior signs are free.

For an ordered list $\mathcal W$ of interior blocks, let $F(\mathcal W)$ be the minimum over all subsequences of the minimum path cost on that subsequence plus two per omitted block. The empty path costs zero. Allowing omissions even when a deletion was not observed weakens the lower bound and makes it valid independently of the order of deletions.

**Proposition.** Every sorting path satisfies $2(L-N)\ge F(\mathcal W)$.

If a charge-one $++$ block occurs, deletion reduces the length by at least $s+1$ and the stack size by $s$. Apply induction to the shortened stack and use the option of omitting the deleted block. Otherwise the actual boundary signs give a path, and ignoring guard charges only lowers the sum. This also proves the base case.

**Theorem 1.** Let $m$ be the total interior length and $u$ the number of those letters lying outside copies of

$$
C=(1,9,3,6,12,4,7,10,2,8,11,5).
$$

For all lists with $s\le12$,

$$
\frac{m-u}{6}\le F(\mathcal W)\le\frac{m-u}{6}+\frac{u}{7}.
$$

In particular the largest asymptotic coefficient $1+F/(2m)$ is $13/12$ and the deficit from it is at least $u/(84m)$. A sequence approaches this coefficient exactly when $u=o(m)$. With sizes restricted to at most 11 the largest coefficient is $15/14$.

**Proof.** The finite lemma below provides two transitions for every block. Their starting signs are opposite and their ending signs are opposite. Follow both paths in parallel, assigning the transition that matches each current sign. At every step the two paths still have opposite signs. For $C$ their mean price is at most two. For every other block it is at most $s/7$. The cheaper complete path costs at most the sum of the means. No omission is needed for this upper estimate. Equivalently, equal mass on the two signs is invariant under the chosen transitions, so any additive potential on signs cancels on averaging.

For the reverse inequality every retained $C$ costs at least two by the finite lemma. Every omitted $C$ also costs two. For the size-11 cutoff, $R$ has no zero-price transition and both mixed signs occur at price one. Repeating $R$ gives $F=q$ on $q$ copies by alternating signs. This establishes both sharp values. Only $C$ achieves the larger one. $\square$

The upper estimate also applies to the path cost before allowing omissions. It constrains this specific single-block calculation even if the optimization over the sign sequence uses the entire list.

### Finite lemma

For each eligible block choose either the two mixed signs or the two equal-sign transitions. The table gives upper bounds for the **sum** of the two witnessed prices.

| Size | Eligible blocks | Sum bound | Blocks checked separately |
|---|---:|---:|---:|
| 5 | 2 | 0 | 0 |
| 6 | 10 | 0 | 0 |
| 7 | 68 | 2 | 0 |
| 8 | 500 | 2 | 0 |
| 9 | 4,174 | 2 | 0 |
| 10 | 38,774 | 2 | 0 |
| 11 | 397,584 | 3 | 2 |
| 12 | 4,462,848 | 3 except $C$ | 2 |

There are no eligible smaller blocks, as direct inspection shows. [Search](search.cpp) produces both mixed-sign histories for every block. [Replay](replay.cpp) checks each using total inserted weight less $2s$. The only sums above the indicated ordinary bounds are four sums of four. For the following three exceptions [a separate search](special.py) gives $++$ at price two and $--$ at price one.

~~~text
1 4 7 2 10 5 8 3 11 6 9
1 4 8 2 6 10 3 7 11 5 9
1 6 11 4 9 2 7 12 5 10 3 8
~~~

The fourth is $C$. Its only goal signature through price one is $++$ at one, which is excluded. Replay gives both mixed transitions at two. For $R$ exhaustive search gives all four sign patterns at price one and none at zero. These checks prove the finite lemma.

**Consequence for actual distances.** In lists with $u=o(m)$, the guarded stacks themselves have distance $(13/12+o(1))N$. The lower bound follows from Theorem 1. For the upper bound, process blocks from left to right. Shapko's Lemma 3 sorts each $C$ after an already sorted prefix in 13 flips while restoring the prefix. To append an arbitrary block of length $s$, contract the sorted prefix to one oriented symbol and sort the resulting $s+1$ symbols in at most $3(s+1)$ signed flips by fixing bottom positions successively. Expand the symbol and omit trivial physical flips. Guards have fixed cost. The total overhead outside the $C$ copies is $O(u+1)$. There is no corresponding upper bound here for an arbitrary list with positive defect density.

## 3. When neighboring histories disagree

Set

~~~text
D = 1 11 3 6 9 4 7 10 5 8 2
E = 1 11 5 8 3 6 9 4 7 10 2
A = 1 4 7 2 5 8 3 6
M = 1 6 11 4 9 2 7 12 5 10 3 8
~~~

**Theorem 2.** In any guarded direct sum, each consecutive interior triple $D,X,E$ with $X=A$ or $M$ has total charge at least four. The sign calculation assigns three to each such triple, even for arbitrary concatenations of these triples.

**Proof.** The single-block checks exclude zero charge for all four. At unit charge $D$ forces $+-$ and $E$ forces $-+$. Both middle blocks admit $--$ at one. Thus three forces the sign string $+--+$, which also gives a path of cost three that can be repeated. Omissions cannot reduce this cost.

Form the two pair graphs on $D,X$ and $X,E$. Keep the full signed extended interval with outside runs compressed and the two accumulated prices. Use the same doubled-zero moves on the pair, pricing each move separately in the two blocks by mapping its three letters $t,x,y$ to local codes. Discard prices above one. Only retain states reachable from the start that can reach the specified goals. One may first prune by the corresponding single-block graphs. A genuine sorting path of total charge three survives every pruning step because all prices are nonnegative and projection preserves the cut or gives a zero-cost stutter.

Project each retained pair edge onto the middle word and its cumulative price. Omit self-loops and intersect the two projected edge sets. A physical history gives the very same middle states on both sides at every time. After dropping repetitions it must therefore reach a common terminal in this intersection. The [pair calculation](history.py) gives the following exact counts.

| Triple | Viable states per pair | Common middle states | Common terminals | Common directed edges | Reachable from start |
|---|---:|---:|---:|---:|---:|
| $D,A,E$ | 575 | 8 | 2 | 8 | 4 |
| $D,M,E$ | 549 | 2 | 0 | 2 | 2 |

No common terminal is reachable in either case. The first example shows why even matching the entire final signed middle word loses information. A [direct three-block search](triples.cpp) independently excludes all targets. $\square$

For $q$ interior copies of $D,A,E$ with fixed guards the bound becomes $L\ge N+2q$, compared to $N+\lceil3q/2\rceil$ from the sign calculation. Its asymptotic coefficient $16/15$ falls below $13/12$. The gain measures the information lost by discarding histories.

## What remains

A better lower bound needs more than one sixth of an endpoint per letter on average. The [overlap calculation](capacity/) accounts for shared charges exactly within its model. The [two-surplus calculation](surplus/) shows that a block paying one extra endpoint can prevent its two neighbors from completing compatible histories. On the [expanded alphabet](modes/), an improvement by the uncapped test requires a window of defect at least 14 with at least three surplus endpoints. Theorem 4 further restricts the deletable positions in a shortest such window. The upper-bound problem also remains open.
