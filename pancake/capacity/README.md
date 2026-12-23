# How much can overlapping pancake histories prove?

**23 December 2026 · Computer-assisted theorem**

We allow windows of **arbitrary length**, keeping the full joint projected history on each stretch of blocks at their baseline charges. A block above baseline pays one extra endpoint and separates the two neighboring stretches. The sharp asymptotic coefficient of this lower-bound method is **$13/12$**, even with arbitrary eligible block sizes. The proof reduces all lengths to 2,259,907 short joint histories and a single-block census.

This identifies a limitation of the separation rule. The actual pancake diameter could grow faster. The theorem does not assume convergence of the diameter divided by stack size.

## 1. Charges and the separation rule

Use the [guarded direct sums, projections and deletion lemma](../README.md#1-blocks-signs-and-charge) of the parent note, following [Shapko](https://hexagonmath.org/2612.01895v1). Write $W=W_1\cdots W_t$ for the interior list of blocks, $s_i$ for their sizes, $m=\sum_i s_i$ and $N$ for the stack size including both fixed guards. Each block starts with 1, and appending the next label creates a word with no adjacent difference of absolute value one. In a sorting path of length $L$, the total charge, guards included, is $2(L-N)$. Each charge counts owned endpoints of inserted contacts later cut.

For any interval of blocks form its direct sum $V$ of size $n$. The joint graph starts at $0\,V\,(n+1)\,0$ and ends at any signing of $0\,1\cdots(n+1)\,0$. Double every zero, reverse and negate a prefix of length at least two leaving a nonempty suffix, then merge consecutive zeros. Each block retains both its own labels and the next boundary label in its individual projection.

For a block starting at label $a$ of size $s$, put

$$
p(x)=\mathbf{1}_{a\le -x<a+s}+\mathbf{1}_{a<x\le a+s}.
$$

With signed top $t'$ and first unflipped letter $y$, the block's price on a **complete** history is

$$
h=\sum_{\text{steps}}\big(p(t')+p(y)\big)-2s.
$$

This is the telescoping price of the parent note. For a physical path it equals the block's charge. In the joint graph it is nonnegative, by the local good-contact potential.

**Projection fact.** A complete joint history restricts to one on every consecutive sublist, preserving its component prices and boundary signs. Replace each maximal run outside the smaller extended interval by a zero. A cut between retained letters or at an end of an outside run is still an ordinary cut. A cut in an outside run uses one copy of its doubled zero on each side. A cut strictly inside a leading outside run can disappear, with both inserted endpoints outside. All other cuts preserve the two insertion weights after projection. An original prefix of length at least two that contains a retained letter still has length at least two in the doubled representation. The start and goal project correctly because the list is a direct sum with outside runs at both ends.

Set $b_i=0$ if the individual graph has a zero-price goal and $b_i=1$ otherwise. This truncates the baseline at one. Call an interval **light** if it admits one joint history with every $h_i=b_i$, excluding boundary signs $++$ on each price-one block. The empty interval is light. The projection fact makes every subinterval of a light interval light.

A **reset** at $i$ costs $b_i+1$ and discards all constraints there, including compatibility across it. Every unmarked block costs $b_i$. Require every maximal interval of unmarked blocks to be light. Write $H(W)$ for the minimum cost over reset sets and $B(W)=\sum_i b_i$.

**Lemma 1.** Every physical sorting path satisfies $2(L-N)\ge H(W)$.

If there is no price-one $++$ block inside, mark all positions with $h_i>b_i$. The projected histories certify all remaining intervals and the total cost is at most the interior charge. Otherwise delete a price-one $++$ block $i$ by the visit argument. This saves at least $s_i+1$ flips and reduces the size by $s_i$. Apply induction to the resulting list. Reinserting $i$ as a reset splits at most one light run into subintervals and adds $b_i+1\le2$ to the cost. This proves the inequality, starting with the empty list. No preservation of neighboring charges under deletion is needed.

## 2. Exact amortization over overlapping windows

An interval that fails to be light is forbidden. A reset set works exactly when it meets every forbidden interval. Thus

$$
H(W)=B(W)+\max_{\mathcal P}|\mathcal P|,
$$

where $\mathcal P$ runs over families of pairwise disjoint forbidden intervals. Indeed, scan left to right. When the stretch since the last reset first becomes forbidden, mark its last position and start again. The recorded stretches are disjoint, so any solution costs at least as many resets. The greedy marks suffice by construction. This is the usual interval packing and hitting argument.

More generally, suppose one has valid demands $e_{ij}\ge0$ for the surplus on intervals $[i,j]$. The minimum total nonnegative surplus satisfying all these inequalities is $P_t$, where

$$
P_0=0,\qquad
P_j=\max\left(P_{j-1},\max_{1\le i\le j}(P_{i-1}+e_{ij})\right).
$$

Every feasible prefix sum dominates $P_j$ by induction. Conversely the increments $P_j-P_{j-1}$ are feasible. They are integral for integral demands. The same recurrence maximizes the sum of demands over disjoint intervals by considering the last interval. This equality concerns the stated inequalities. Additional compatibility requirements can increase the minimum.

**Theorem 2 (capacity formula).** On any nonempty alphabet of eligible blocks the supremal asymptotic density of $H$ per interior letter is

$$
\rho=\max\left\{\sup_U\frac{b(U)}{|U|},\
\sup_{I\ \mathrm{forbidden}}\frac{B(I)+1}{m(I)}\right\},
$$

where $U$ ranges over individual blocks, $m(I)$ counts letters and an empty second supremum is taken as zero. The corresponding flip coefficient is $1+\rho/2$.

For the upper bound, partition a word into the disjoint intervals of an optimal packing and all uncovered singletons. Each part contributes at most its length times the displayed maximum. For the lower bound, repeat any one block or any forbidden word, using its disjoint copies in the packing. Fixed guards disappear in the asymptotic ratio.

Equivalently, to prove $H\le m/d$ when all $s_i\ge d b_i$, give the current stretch credit

$$
\Phi=\sum_{\text{since the last reset}}(s_i-d b_i).
$$

If every forbidden interval has credit at least $d$, a greedy reset spends $d$ and discards any remaining credit. At every prefix, $d$ times the cost paid plus the current credit is at most the number of letters processed. This potential uses the accumulated history to decide when to spend. It never charges a shared block twice.

## 3. The sharp ceiling for arbitrary sizes

**Theorem 3.** For every finite list of eligible blocks,

$$
H(W)\le\lfloor m/6\rfloor.
$$

Equality holds on every power of Shapko's twelve-letter block $C=(1,9,3,6,12,4,7,10,2,8,11,5)$. Consequently $\rho=1/6$ and the coefficient is $13/12$.

**Proof.** Put $\delta_i=s_i-6b_i$. All defects are positive. No eligible block has size below five and all eligible blocks of sizes five and six admit zero-price histories. It suffices to prove that every word of total defect at most five is light.

* **One block.** When $b_i=0$ this is the definition. Otherwise the size is at most 11. The [finite lemma](../README.md#finite-lemma) supplies a mixed-sign path of price at most one, except possibly for the two listed size-11 exceptions. Both admit $--$ at one. Indeed, for every ordinary entry the two mixed-sign prices sum to at most three and neither is zero when $b_i=1$.
* **At least two blocks.** A baseline-zero block contributes at least five by itself. Thus all baselines equal one, all sizes are seven through ten and there are at most five blocks. The finite check below supplies a joint history in every case.

The potential in Section 2 now gives the upper estimate. For $C$ the only price at most one is one with signs $++$, as checked in the parent note. Each singleton $C$ forces a reset. Hence $H(C^q)=2q$. $\square$

### Finite check

The individual graphs give the following counts. A positive baseline means there is no zero-price path.

| Size | Eligible | Positive baseline | Defect at positive baseline |
|---:|---:|---:|---:|
| 7 | 68 | 15 | 1 |
| 8 | 500 | 43 | 2 |
| 9 | 4,174 | 738 | 3 |
| 10 | 38,774 | 5,556 | 4 |

For $r$ blocks the column of defect $k$ below is the coefficient of $x^k$ in $(15x+43x^2+738x^3+5556x^4)^r$. These are ordered lists with repetition.

| Blocks | Defect 2 | Defect 3 | Defect 4 | Defect 5 | Verified |
|---:|---:|---:|---:|---:|---:|
| 2 | 225 | 1,290 | 23,989 | 230,148 | 255,652 |
| 3 | 0 | 3,375 | 29,025 | 581,355 | 613,755 |
| 4 | 0 | 0 | 50,625 | 580,500 | 631,125 |
| 5 | 0 | 0 | 0 | 759,375 | 759,375 |

The [independent reader](verify.cpp) verified all **2,259,907** paths and **86,864,778** cuts, including the full unsigned target, all component insertion totals and all sign exclusions. See the [reproduction record](results.txt).

## 4. A sharp example where the histories matter

On the alphabet $A,D,E,M$ from [the parent note](../README.md#3-when-neighboring-histories-disagree) the corresponding sharp bound is $H(W)\le\lfloor m/7\rfloor$. In particular $H((AMA)^q)=4q$ on $28q$ letters, giving the coefficient $15/14$.

All four baselines equal one. For $d=7$, the credits of $A,D,E,M$ are $1,4,4,5$. Every nonempty word of credit below seven is a factor of one of

~~~text
AAAAAA  AAD  ADA  DAA  AAE  AEA  EAA  AM  MA
~~~

Indeed at most one non-$A$ can occur, with at most two other letters for $D,E$ or one for $M$. The [nine paths](paths.txt) and [coverage check](check_paths.py) prove the upper estimate.

For sharpness, $M$ requires $--$ at unit price. Both $AM$ and $MA$ allow three negative signs, and so does $AA$. Yet $AMA$ is forbidden. For either outer sign, enumerate the viable pair graph and project its goals to the signed middle word. The two sides have **no common terminal**, in all four cases. The numbers of viable states for $AM$ are 551 and 437 as the left sign varies from positive to negative. The corresponding numbers for $MA$ are 551 and 437 as the right sign varies. Thus $q$ disjoint copies force at least $q$ resets. The upper estimate gives equality.

Consequently a physical path for the guarded power needs at least $N+2q$ flips. Using only boundary signs, even with all adjacent pair sign tests, would give $N+\lceil3q/2\rceil$. The example $DAE$ in the parent note goes further in a different respect. There the terminal middle words can coincide and directed transitions are needed to rule out a common history.

**Testing the next charge level.** The [33-cut history](surplus.txt) has prices $(1,2,1)$ and boundary signs $+-+-$ on $AMA$. The same reader used for the nine short paths checks its prices. Thus the minimum total price on this entire joint projection is exactly four. Even keeping the complete history of the middle block at price two cannot force five on this isolated window. A physical lift is a separate question.

## 5. What could exceed the ceiling?

For a method using additive interval demands as in Section 2, an interval that contributes a strict improvement must satisfy

$$
\sum_{i\in I}(s_i-6b_i)<6e_I.
$$

The proof is the same disjoint packing comparison. For the reset rule, $e_I$ is either zero or one and Theorem 3 excludes improvement. A method keeping the same projected histories and baselines but tracking **two** surplus endpoints would need to rule out every history with at most one extra endpoint on some interval of defect at most eleven. Each such interval has at most eleven blocks. In particular a proof must handle a shared block that pays one extra endpoint and participates in both neighboring histories. Declaring that block an unconditional separator loses precisely this possibility.

Deletion also needs checking. One sufficient rule for a proposed total demand $D(I)$ on each word, with $D(\varnothing)=0$, is the following. Require the demand on every joint history having no price-one $++$ block. At any position $i$ where such a deletion can occur, also require
$D(I)\le 2+D(I_{<i})+D(I_{>i})$.
Then the sum of $D$ over any disjoint collection of interior windows bounds the doubled excess from below. Induct on deletions in the physical stack, splitting the affected window at the erased block and leaving all other windows intact. When no deletion applies, use the simultaneous projections. This gives a way to audit stronger demands without assuming signs or costs survive erasure.

**A further pruning rule.** Suppose $6\le\sum_{i\in I}\delta_i\le11$. Let $j$ be the first position where the prefix defect reaches six. Both strict sides have defect at most five and therefore admit light histories. Within the sufficient rule just given, a demand of $B(I)+2$ is impossible if $b_j=1$ and the deletion inequality is imposed there. Indeed each side's demand is at most its baseline, so the deletion inequality gives at most $2+B(I)-1$. This applies at any position with both strict sides of defect at most five. For $AMA$, only the middle position qualifies and $M$ has no price-one $++$ path. It passes this preliminary test but fails the explicit history test above.

## 6. Audit and reproduction

From the repository root, run the following commands with Bash, Python 3.10+ and a C++17 compiler.

~~~bash
set -eo pipefail
JOBS=8 bash pancake/run.sh full | diff -u pancake/results.txt -
bash pancake/capacity/run.sh | diff -u pancake/capacity/results.txt -
~~~

The first command reproduces the parent single-block lemma and the checks for $C$. The new run is separate and streams the witnesses without storing a large binary file in the repository.

* [Generator](generate.cpp). The [63 templates](templates.txt) encode blocks with A through J standing for labels 1 through 10, followed by cut positions. A shared event records the old free port, the new free port and the port after the cut. The generator varies one block at a time, caching internal moves and the block's contributions to shared events. It tries to combine these substitutions in order. This heuristic can fail in principle. The only output used for proof is an explicit sequence of cuts for every required word.
* [Verifier](verify.cpp). This separate program reads no templates. It grows eligible permutations recursively, recomputes the zero-price classification using insertion weight and current good-contact potential, and enumerates the short words in canonical order. The zero search uses ordinary boundaries and split runs, with a full set of visited words. At zero price, the current potential determines the insertion weight. The reader accepts one byte of length and one byte per cut, checks the entire history and requires exact end of input. The reader has no search depth or time cutoff.
* [Window table](windows.txt). The [C++ search](windows.cpp) reports reachable unit-price sign masks on singletons and pairs. On triples it reports masks surviving the intersection of viable directed transitions on the middle block. Survivors need not lift. An empty row after the block name certifies exclusion. Negative signs are one bits, with the first sign most significant. The [Python cross-check](audit.py) recomputes the four $AMA$ exclusions using the parent graph implementation. Its columns are outer signs, two viable state counts, common terminals, shared directed edges and reachable middle states.
* **Scope and priority.** The underlying charge method, the local graph, the deletion argument and the $13/12$ lower bound are Shapko's. The interval recurrence is standard. See the [prior-work review](../AUDIT.md#priority-check). The claims here concern the precise history relaxation, its finite reduction and sharp ceiling, and the four-block example. A targeted search found no earlier matching theorem. This is a provisional assessment and a computational self-audit using independent implementations. There has been no external review or proof-assistant verification of these claims.
