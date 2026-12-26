# Keeping the history of a block that pays an extra endpoint

**23 December 2026 · Computer-assisted research note**

**Update, 25 December.** The [two-mode extension](../modes/) includes all 632 omitted blocks in Theorem 5's ceiling. It also proves uncapped results and gives a new restriction on a shortest violation.

What happens when the same block must help two neighbors? We keep the whole joint path through that block, even after it has paid an extra endpoint. We also keep the surviving blocks together after a deletion. Two results follow.

* On a 38-letter window, the charge certified by this calculation rises from four to five. The shared block costs two. Its neighbors can each work with it separately, and even the terminal words in the finer pair graphs are compatible. Their trajectories cannot be synchronized.
* On an explicit alphabet of **74,829 blocks**, arbitrary overlaps of these two-surplus tests still have sharp coefficient **$13/12$**. The proof constructs joint histories for arbitrarily long sequences by composing two types of signed prefix-reversal scripts. It isolates the part of the search where this construction can fail.

The unrestricted lower bound remains the one proved by [Shapko](https://hexagonmath.org/2612.01895v1). The ceiling below is specific to the test and alphabet defined here.

## 1. The test

Use the [guarded direct sums and charges](../README.md#1-blocks-signs-and-charge) and the [joint projection](../capacity/#1-charges-and-the-separation-rule) of the earlier notes. A word $I$ denotes a list of eligible blocks with $t$ blocks and $m$ letters. Each block here has **positive baseline**, meaning that its individual projected graph has no zero-price goal. All baselines are set to one, even if the minimum admissible price is higher.

Write $J(I)$ for the least total price of a single complete joint path excluding price-one $++$ blocks. All other prices and signs are permitted. A minimum over no paths is infinite. Write $E(I)$ for the positions whose individual graph admits price one with signs $++$. Define $K(\varnothing)=0$ and

$$
K(I)=\min\left\{t+2,\ J(I),\
   \min_{i\in E(I)}(2+K(I\setminus i))\right\}.
$$

Erasure joins the two sides in their original order. In particular, a block at price two in a joint path has to participate in that path. The cap limits the surplus certified by a single window to two endpoints.

**Proposition 1.** The sum of $K$ over disjoint interior windows is a lower bound on $2(L-N)$ for any physical sorting path of $L$ flips on $N$ letters.

If a price-one $++$ block occurs in a chosen window, [the deletion lemma](../README.md#deletion) saves at least its size plus one flip. Apply induction after deleting that position. The affected window becomes its joined subsequence, and the other windows stay intact. The recurrence pays at most two for this erasure. If no such position occurs in the selected windows, project the physical history onto each and sum the charges. This proves the claim without assuming that any surviving sign or price is invariant under erasure. Also $K(I)\ge t$ by induction.

Overlapping tests can be combined by the [interval potential](../capacity/#2-exact-amortization-over-overlapping-windows) with demands $K(I)-t(I)$. To justify the bound on the total, take an optimal disjoint packing and put singleton windows over all uncovered blocks. This uses Proposition 1 even when a deletion changes the price allocation. The prefix increments of the potential need not be the actual physical surpluses.

## 2. Two surplus endpoints forced by the shared history

Use $A=(1,4,7,2,5,8,3,6)$, $D=(1,11,3,6,9,4,7,10,5,8,2)$ and $P=A\oplus A$. Take the three blocks $D,P,D$. The first comparison treats $P$ as one block.

**Theorem 2.** The earlier reset cost is four. Here $K(DPD)=J(DPD)=5$.

The ports of $P$ are the disjoint union of the two sets of $A$ ports. At the internal boundary the two blocks own opposite ports. Projection therefore adds their prices exactly. Both $A$ and $D$ have minimum price one and neither admits $++$ at one. The only unit signs for $D$ are $+-$, and those for $A$ are $+-, -+, --$. Thus $P$ costs at least two, forcing a reset under the old rule. Resetting just $P$ suffices there. No deletion applies to $D,P,D$.

Total price four would require unit prices on all of $D,A,A,D$. Its boundary signs must be $+--+-$, since the first and last blocks force $+-$ and the second $A$ cannot have $++$. The two individual windows $D,P$ and $P,D$ each have price-three witnesses, with possibly different signs. More strongly, at the forced signs, the three overlapping pairs $DA,AA,AD$ admit four signed terminal states for the middle $AA$ matching both neighboring terminal projections.

For the first three fine blocks, project every viable edge of $DA$ and $AA$ onto the first $A$, including its accumulated price, and discard self-loops. Their common graph has eight directed edges and two common terminal states. Just four states are reachable from the start, neither terminal among them. A joint path would give a common trajectory after stutters were removed. This proves impossibility. The independent direct search on $DAA$ with signs $+--+$ visits 340,783 joint states with no target. A [45-cut witness](overlap.py) attains prices $(1,1,1,2)$ on the fine list, hence $(1,2,2)$ on the coarse list.

For $q$ guarded copies this gives $L\ge N+\lceil 5q/2\rceil$, with coefficient $81/76$. This is a gain over the reset test on the same three-block partition. If one first refines the partition, the earlier method can also exploit the four-block obstruction. Neither comparison establishes the true distance.

## 3. A way to construct joint histories

We now give a sufficient condition for an upper bound on $J$. All flips reverse and negate. A bar on a word means reverse and negate the whole word. Each block has local labels $1,\ldots,s$ and next label $b=s+1$. A signed sorted block has increasing absolute labels. The token $P_0$ below represents an opaque prefix starting with zero. Reversing a token reverses and negates the represented word.

A script consists of two lists of cuts. Each cut flips at least two symbols and leaves a nonempty suffix in the displayed local word. The lists have **$s$ cuts in total**. The following are the two possible roles.

* **Role $X$** has signs $+-$ at completion. Its first list transforms $\overline W$ into $V$ ending in $-1$. Its second list transforms $(-b)V$ into $(+b)\overline S$, where $S$ is sorted and starts with $+1$. Here $-b$ is one token representing a word beginning with the negative right boundary. The second list starts with this token on top. It never has the token on top again before completion and never cuts just before the token.
* **Role $Y$** has signs $-+$ at completion. Its first list transforms $P_0 W b$ into $Z P_0\,1 U b$, where $Z$ begins with absolute label two. The token stays joined to $1$ throughout, possibly in reversed order. Its second list transforms $\overline Z\,1 U b$ into $S b$, where $S$ is sorted and starts with $-1$.

For each role the two lists must insert $2s-1$ owned endpoints in total. Count the old top and first unflipped symbol. In $X$ the initial token $-b$ contributes zero locally. In $Y$ the initial $P_0$ contributes zero. All other inserted ports must be owned locally. These conditions and the orientations of the tokens are checked by [direct replay](verify.py).

**Lemma 3 (alternating roles).** Any sequence admitting alternating $X,Y$ roles has a complete joint history at price one on each block, with the indicated boundary signs.

**Proof.** By padding with a suitable $Y$ at either or both ends and then projecting, it suffices to handle a list starting and ending in $Y$. Block $A$ supplies the padding. In what follows $0$ denotes one compressed outside run. A cut through a run can leave a zero on each side under the doubled-zero rule.

Prepare the first $Y$ by running its first list with $P_0=0$ and flipping $Z P_0$ just before $1$. The state begins $0B$, where $B=\overline Z\,1 U$ is awaiting the second list. The next boundary is the first label of the following block, or the final $b$.

The general state before the next pair $X,Y$ is

$$
0 F 0 B X Y\cdots
$$

with $F$ initially empty, in which case the two zeros coalesce. If nonempty, $F=G\overline{V_{\rm old}}$, where $G$ is already sorted and the last $X$ is awaiting its second list. Here $B$ is the previous prepared $Y$.

1. Prepare the new $Y$ with token $P_0=0F0BX$. Flip $ZP_0$ just before $1$. The result starts $\overline X\,\overline B\,0\,\overline F\,0\,B_{\rm new}$.
2. Apply the first list of $X$, then flip $V\overline B$ just before the zero. This exposes $B\overline V$. The first label of $\overline V$ is the positive next boundary of $B$. Apply the second list of the previous $Y$. The result starts $T\,0\,\overline F\,0\,B_{\rm new}$, where $T=S_Y\overline V$.
3. If $F$ is nonempty, use $T0$ as the token $-b$ in the second list of the old $X$. It starts at the negative first label of $S_Y$. This produces $0\,\overline T\,\overline{S_X}\,\overline G\,0\,B_{\rm new}$. If $F$ is empty, flip $T$ and part of the following zero run to produce $0\,\overline T\,0\,B_{\rm new}$.
4. Flip the displayed prefix through part of the zero just before $B_{\rm new}$. This restores the invariant with new middle word $G S_X T$ or just $T$ in the empty case.

At the last prepared $Y$ the state is $0F0Bb0$. Flip through $b$, then flip $\overline b\,\overline B$. This exposes $Bb0\overline F0$ with adjacent zeros merged. Complete $Y$ and perform steps 3 and 4 with $T=S_Y b$ and no $B_{\rm new}$. The result is the signed goal.

For the accounting, every $Y$ receives one extra endpoint when $ZP_0$ is flipped, at the old top. Its second extra endpoint comes from the negative first label of $S_Y$ at the first cut in step 3, also in the empty case. Every $X$ receives the positive boundary port at the flip of the next $ZP_0$ and the old top at the flip of $V\overline B$. Other auxiliary cuts insert only outside ports. In particular the final exposure uses $-b$ of the whole interval. Thus every total is $(2s-1)+2=2s+1$, giving price one. $\square$

### Inserting a block of price two

A closed script of price $h$ sorts $P_0 W b$ into $P_0 S b$, where $S$ begins with $+1$, without cutting inside $P_0$. It may use the positive token as top, with weight zero. It neither cuts before the token nor exposes its reversed end as top. Its local insertion weight is $2s+h$.

**Lemma 4.** If a joint path on the list with position $i$ erased has positive final sign at the resulting seam, a closed script of price two at $i$ extends the path to the whole list with that price and all other prices unchanged.

Run the closed script first with the actual preceding prefix as $P_0$. It begins with zero. Its cuts only insert ports of the block and outside zeros. Contract the sorted segment including its right boundary to the single seam symbol. Expand each subsequent cut of the shorter path, flipping this segment as a unit whenever the symbol is flipped. Its two exposed ports are exactly the two unowned boundary ports, so no subsequent insertion charges the block. The seam sign restores the segment in its sorted orientation. This proves the lemma, including at an end of the list. The positive sign requirement is essential.

## 4. The alphabet and the sharp ceiling

Run [scripts.cpp](scripts.cpp) to obtain a deterministic list of witnesses. The ordinary alphabet consists of the displayed positive-baseline blocks with both roles at sizes 7–9 and at least one role at sizes 10–11. All one-role blocks in the alphabet and all two-role blocks of sizes through ten have a closed price-two script. The search for roles only needs to produce witnesses. A missing role is not a claim of impossibility.

| Size | Positive rows checked | Both roles | Admitted with just one role |
|---:|---:|---:|---:|
| 7 | 15 | 15 | 0 |
| 8 | 43 | 35 | 0 |
| 9 | 738 | 683 | 0 |
| 10 | 5,556 | 4,744 | 773 |
| 11 | 69,107 | 59,561 | 9,016 |

**Uncapped corollary.** On the 65,038 blocks in the “Both roles” column, every word has $J(I)=t$. Choose either alternating phase and apply Lemma 3. The lower bound follows by projecting onto the positive-baseline singletons. Hence even using the entire joint path with no surplus cap gives sharp coefficient $15/14$ on this alphabet, attained at size seven.

Including the one-role entries gives 74,827 ordinary blocks. Adjoin the following two blocks.

~~~text
M = 1 6 11 4 9 2 7 12 5 10 3 8
C = 1 9 3 6 12 4 7 10 2 8 11 5
~~~

Here $M$ admits a closed price-two script and a unit $--$ history. Shapko's $C$ has only $++$ at price one and no zero-price path. See the [single-block checks](../special.py).

**Theorem 5.** On this alphabet the maximum asymptotic coefficient of the disjoint packing of $K$ demands, equivalently the interval potential of Section 1, is $13/12$.

**Proof.** Set $\Delta=m-6t$. It suffices that $K(I)\le m/6$ for each interval. For $\Delta\ge12$ the cap gives this immediately. For $\Delta\le5$ the [previous finite lemma](../capacity/#3-the-sharp-ceiling-for-arbitrary-sizes) gives a joint unit history. It remains to exhibit an option costing at most $t+1$ when $6\le\Delta\le11$.

**Ordinary blocks.** Call a block with just one recorded role constrained. Each contributes at least four to $\Delta$, so there are at most two. With at most one, choose the alternating phase to suit it. With two, first try to alternate. If they conflict, let $g$ be the number of intervening blocks.

* If the first requires $X$, replace it by a closed price-two block. Start the remaining run after that seam with a positive sign. The change in parity makes the second constraint agree.
* If the second requires $Y$, the symmetric choice of paying at the second works. The alternation fixed by the first reaches that seam with positive sign.
* The remaining conflict is $Y$ followed by $X$ with odd $g$. Pay at the first intervening block. The first $Y$ ends positive and skipping one change of sign aligns the second constraint. The gap has total defect at most three, so the intervening block has a closed price-two script.

All these operations use Lemmas 3 and 4 and a single history on the shortened list.

**A copy of $C$.** There can be only one, with remaining defect at most five. Use its deletion option and the unit history of the joined remainder.

**A copy of $M$.** There is no other twelve-letter block. If every other block has both roles, pay at $M$ with the seam chosen positive. Otherwise there is exactly one constrained block $W$ and at most one additional seven-letter block $R$. If $W$ admits price-one $++$, delete $W$. The remainder is $M$, $MR$ or $RM$, all with unit histories.

For clarity, these are the remaining finite checks, made only when the preceding deletion witness is unavailable.

* If $|W|=11$, there is no $R$. Pay at $M$ if $W$ has the required sign at the seam. For the opposite order the reader requires a separately exhibited opposite mixed sign on $W$ or a full joint path of total price three on the pair.
* If $|W|=10$, consider all placements of $M$ among $W,R$. A unit history on the other two with positive sign at the insertion point suffices. For $X$-only $W$, ordinary alternation handles the two exterior seams of $WR$ and the middle seam of $RW$. The reader checks the middle seam of $WR$ and both exterior seams of $RW$ by actual paths. Interchange the orders for $Y$-only $W$. Without $R$, project away a seven-letter block added at an end.

This covers every interval. On powers of $C$ each singleton has $K=2$. The resulting density is $2/12$ in endpoints, and the flip coefficient is $1+(2/12)/2=13/12$. $\square$

## 5. Scope, audit and reproduction

From the repository root with a C++17 compiler, Bash and Python 3.10 or later, run

~~~bash
set -eo pipefail
bash pancake/surplus/run.sh | diff -u pancake/surplus/results.txt -
~~~

The [earlier capacity checks](../capacity/#6-audit-and-reproduction) reproduce the small-defect input. The [new run](results.txt) has the following checks.

* [baseline.cpp](baseline.cpp) independently excludes zero price on every row via a queue, ordinary cuts and split runs, and good-contact potentials. The generator uses depth-first search, doubled zeros and local transition prices.
* [verify.py](verify.py) checks the scripts by applying each reversal and counting inserted endpoints. The streamed row format gives the block, the two roles, then closed scripts at one and two. A slash separates phases and a dash denotes no witness. Letters encode positive integers by their character code minus 64. [one.txt](one.txt) uses decimal cuts. In [two.txt](two.txt) each line gives two words, a test index and cuts encoded by character code minus 64. Indices 0–2 prescribe the positive seam, 3 requests a joint unit path, and 4 requests a total of three. These witnesses were found by search, with no completeness assumption about the search heuristics.
* [assemble.py](assemble.py) expands the tokens, inserts paid blocks and replays 640 deterministic test histories in the original graph, including lists of up to 22 blocks. These tests supplement the induction. The alphabet count uses only positive certificates for roles.
* [overlap.py](overlap.py) checks the shared-history obstruction and the matching witness. [The C++ triple search](../triples.cpp) independently excludes the required signed goal on the whole triple without pairwise intersections.

The local graph, contact charge and deletion argument come from Shapko. The interval packing rule is standard. A follow-up search on pancake sorting, prefix reversals, charge, overlap and $13/12$ found no earlier statement of the alternating construction or this alphabet bound. Priority remains provisional. These are independent implementations used in a self-audit. The result has no external review or formal proof. Of the 75,459 positive rows checked at sizes 7–11, **632** fall outside the ordinary alphabet. The theorem also leaves out zero-baseline blocks, most larger blocks, and demands exceeding two surplus endpoints on one interval. It does not settle the unrestricted pancake constant.
