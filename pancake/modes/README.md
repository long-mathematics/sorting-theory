# Two ways to process a shared pancake

**25 December 2026 · Computer-assisted research note**

The two-surplus test has sharp coefficient $13/12$ on **every positive-baseline block through size 11**, together with $M,C$ from the [previous note](../surplus/). This covers 75,461 blocks and fills all 632 omissions in that note. On this entire alphabet the uncapped inequality holds through defect 13, two steps beyond the cap. Even **without a surplus cap**, the same ceiling holds on each of two specified alphabets of 72,741 blocks. A third uncapped alphabet of 70,764 blocks includes all positive-baseline blocks through size eight. The proof combines greedy grouping into pairs and triples with a potential on 25 states.

Both conclusions concern a lower-bound method. They do not give an upper bound on pancake distance. The unrestricted $13/12$ lower bound is due to [Daniil Shapko](https://hexagonmath.org/2612.01895v1).

## 1. The costs and their direction

Use the [signed projection and endpoint counts](../README.md#1-blocks-signs-and-charge). An eligible block $W$ of size $s$ starts with 1 and $W(s+1)$ has no consecutive absolute difference one. The positive-baseline condition excludes a zero-price goal in the individual projection. The two additional words in letter notation ($A=1,B=2,\ldots$) are

~~~text
M = AFKDIBGLEJCH
C = AICFLDGJBHKE
~~~

For an interval $I$ of $t$ blocks with $m$ letters, take the direct sum, append $m+1$ and put a zero at each end. Double zeros before each signed prefix flip of length at least two, leave a suffix, and coalesce adjacent zeros afterwards. The goal has increasing absolute labels and exterior zeros. A block starting at $a$ owns the ports $-a,\ldots,-(a+s-1)$ and $a+1,\ldots,a+s$. Its complete price is the number of owned insertions, counting the old top and first unflipped letter each time, less $2s$.

Write $J(I)$ for the minimum total price of a joint history excluding $++$ boundary signs on every price-one block. A light history has price one everywhere subject to that exclusion. Let $E(I)$ consist of the positions admitting individual price one at $++$. With both costs zero on the empty list, define

$$
K_\infty(I)=\min\left\{J(I),\min_{i\in E(I)}(2+K_\infty(I\setminus i))\right\}.
$$

Erasure joins the surviving list in order. Define $K_2$ by also taking the minimum with $t+2$ **at each recursive step**. These are the joined erasure rules of [Proposition 1](../surplus/#1-the-test). For disjoint windows the sum of either set of costs bounds $2(L-N)$ from below for a physical path of $L$ flips on $N$ letters. The same induction works without the cap. One deletes an actual price-one $++$ block, saving at least its size plus one flip, or projects when there is no such block. No consistency of prices across erasure is assumed.

**Superadditivity.** For any two lists, $K_\infty(UV)\ge K_\infty(U)+K_\infty(V)$. First, $J$ is superadditive by [projection](../capacity/#1-charges-and-the-separation-rule). In particular, keep a cut whose flipped prefix projects to a leading outside run and whose next letter is retained. It can become a charged self-loop of length two in the doubled representation. Only stutters of zero insertion weight can be omitted. Now induct on the total number of blocks. Every candidate erasure on one side leaves the other side intact, and its cost plus the smaller cost on the affected side bounds that side's original minimum from above. The joint alternative also dominates the sum. This proves the assertion.

**Reflection.** Put $W^*=(1,s+2-w_s,\ldots,s+2-w_2)$ and reverse the order of the blocks when reflecting a list. Joint histories transfer with the price and boundary-sign lists reversed. In the reflected problem flip through the first copy of the trailing zero, a cut of length $m+4$. The result is the original start with each nonzero letter $x$ replaced by $-\operatorname{sgn}(x)(m+2-|x|)$. This substitution commutes with flips and matches the ownership sets in reverse order. Follow the original cuts, then repeat the exterior cut. Both exterior cuts insert only zeros. This proves the claim in both directions. It also transfers individual deletion witnesses. Reflection here applies to an entire history.

A [closed price-two script](../surplus/#inserting-a-block-of-price-two) allows insertion of its block at any **positive** seam of a shorter joint history. This costs two and leaves every other price unchanged. If only the reflected block has such a script, reflect the entire shorter path, insert, then reflect back. Deletion at a certified position costs two in the recurrence and imposes no sign condition on the resulting seam.

## 2. Two modes at a negative seam

Use a bar for reverse and negate. Each alternating pair $X,Y$ has signs $+-+$, with $X$ going from positive to negative and $Y$ from negative to positive. The pair chooses a mode $d=0$ or $1$. The shared label travels with $Y$ in mode zero and with $X$ in mode one. **The choices can vary from pair to pair.**

All labels in the script definitions are local, $b=s+1$. A token represents a whole word and each reversal of it reverses and negates that word. A contracted cut of length one is allowed only in the stated token case. A signed sorted word $S_X$ covers $1,\ldots,s$ and starts with $+1$.

* For $X_0,Y_0$ use [the original scripts](../surplus/#3-a-way-to-construct-joint-histories). The second list of $X_0$ may now be a single flip of just its initial token. This token contains the finished $Y$ part and a zero, so the expanded cut has length at least two. The case occurs when the first list has already produced $\overline{S_X}$.
* For $Y_1$ the first list sends $P W b$ to $(-1)\overline P B b$, where $P$ begins with zero and stays joined to 1. The second sends $B b$ to sorted absolute labels $2,\ldots,b$, ending in $+b$. The two lists have $s$ cuts, inserting $2s-1$ local endpoints. Only the first top, the beginning of $P$, is external.
* For $X_1$ the first list sends $(-b)\overline W$ to $V$ ending in $-1$. The second sends $Q V$ to $\overline Q\,(+b)\overline{S_X}$. The token $Q$ starts with the signed second label of its partner $Y$ and ends in zero. This token is never the first unflipped symbol and appears on top before a cut only at the start of the second list. There are $s+1$ cuts in the two lists. Exactly $2s$ inserted endpoints are local. The two external insertions are the initial $-b$ and the beginning of $Q$, both owned by $Y$.

All script conditions are checked by reversal, with the exterior prefix for $Y$ kept intact and the last symbol of each local word unflipped. A missing script is never used as an impossibility result.

**Lemma 1.** An alternating sequence with a common available mode at each $X,Y$ pair has a joint light history. At an exposed end a single available mode for the unmatched role suffices.

**Proof.** Pad before or after the list and project at the end. The block ACGEBFD supplies all four roles. We may therefore start with $Y_0$ and finish with a $Y$. In particular an initial $Y_1$ can be preceded by $Y_0,X_1$.

Prepare the initial $Y_0$ by the first list and the extra flip through its prefix token, as in [Lemma 3](../surplus/#3-a-way-to-construct-joint-histories). The invariant before each new pair is

$$
0F0B X Y\cdots.
$$

Here $B$ is the previous prepared $Y$ part, of length $s_Y-d_{\rm old}$. The initial $F$ is empty, so the zeros merge. Later $F=G\overline{V_{\rm old}}$ with $G$ finished and an earlier $X$ still waiting for its second list.

1. Prepare the new $Y$ with prefix $P=0F0BX$. In mode zero use the original preparation including its extra flip just before 1. In mode one its first list already exposes $(-1)\overline P$. In both cases the top now consists of the reversed, negated $X$ part, then $\overline B\,0\,\overline F\,0\,B_{\rm new}$. The $X$ part includes the shared label exactly in mode one.
2. Run the new $X$ first list. Flip $V\overline B$ just before zero, obtaining $B\overline V$. The first label of $\overline V$ is positive and is the right boundary for the previous $Y$. Run that $Y$ second list. The prefix is now $T\,0\,\overline F\,0\,B_{\rm new}$ where $T$ is the finished previous $Y$ part followed by $\overline V$.
3. If $F$ is present, use $T0$ as the token of the old $X$ second list. It starts with the negative shared label in mode zero or the signed second label of the previous $Y$ in mode one. The result starts $0\,\overline T\,\overline{S_{\rm old}}\,\overline G\,0\,B_{\rm new}$, where $S_{\rm old}$ includes the negative shared label in mode one. If $F$ is empty, flip $T$ and part of the following zero run, giving $0\,\overline T\,0\,B_{\rm new}$.
4. Flip through part of the zero just before $B_{\rm new}$. This restores the invariant with the old $X$ finished and the new $X$ pending.

At the end, from $0F0Bb0$ flip through the final boundary $b$ of the entire list, then flip $(-b)\overline B$. Complete the last $Y$ and perform steps 3 and 4 with $T$ the finished last $Y$ part followed by $b$. This gives the signed goal. The two exposure flips insert only unowned endpoints.

In mode zero $X$ receives the boundary insertion at the extra preparation flip and the top of $V$ in step 2, in addition to its $2s-1$ scripted endpoints. Its $Y$ receives the old top at the extra preparation flip and the first top in step 3 of its completion. The initial $Y_0$ uses the empty case of step 3. In mode one $X$ receives only the top of $V$ beyond its $2s$ local endpoints. Its $Y$ receives the two external tops of $X$ beyond its own $2s-1$. All totals are $2s+1$. The remaining auxiliary cuts charge no block. $\square$

## 3. Removing the cap on two alphabets

Let $X(W)$ and $Y(W)$ denote the subsets of $\{0,1\}$ with verified scripts. Use the original $Y_0$ and the three columns $X_0,X_1,Y_1$ of [modes.cpp](modes.cpp). In this section call a block deletable when the certificates in Section 4 give individual price-one $++$ on the block or its reflection.

Fix $\epsilon\in\{0,1\}$. Take $C$ and all positive-baseline blocks of sizes 7 through 11 satisfying the following conditions.

* $X(W)\cap Y(W)$ is nonempty.
* At size eight this intersection contains $\epsilon$.
* If $X(W)=Y(W)$ is a singleton, the block is deletable.

Each choice gives 72,741 blocks. Two facts used below are checked on the rows. Every seven has both modes for both roles. Every retained ordinary block with a singleton $X(W)$ has a closed price-two script.

**Theorem 2.** Every word on either fixed alphabet satisfies $K_\infty(I)\le\lfloor m/6\rfloor$. The coefficient $13/12$ is sharp.

**Proof.** Delete the copies of $C$ at cost two each, exactly their length divided by six. Process the remaining list from the left in groups, starting each group at a positive seam. A group of two blocks $A,B$ with $X(A)\cap Y(B)\ne\varnothing$ has a compatible pair at price two. Otherwise their modes conflict. Neither block has size seven and they cannot both have size eight. Thus $|A|+|B|\ge17$.

If a third block $R$ follows, the triple has at least 24 letters. If $B,R$ are compatible, reserve a closed insertion at $A$ and use $B,R$. Otherwise the nonempty mode sets $X(A),Y(B)$ are opposite singletons, as are $X(B),Y(R)$. Self-compatibility of $B$ forces $X(B)=Y(B)$. Delete $B$ and use $A,R$, since $X(A)=Y(R)$. Either triple costs four.

A final singleton can be used as $X$ by padding. A final conflicting pair costs three by inserting $A$ before a singleton $B$. The groups specify a single global construction. Perform all selected deletions first, use Lemma 1 on the remaining pairs and possible singleton, then insert the reserved blocks at their positive seams. Each completed pair returns to a positive seam. These operations give

$$
6K_\infty(I)\le m+1.
$$

Only a final conflicting pair could need the one unit of slack. Apply the inequality to $II$. Superadditivity gives $12K_\infty(I)\le 2m+1$, so integrality removes the slack. Finally $K_\infty(C)=2$ by the [single-block check](../special.py) and deletion. Powers of $C$ attain equality. $\square$

The quantifier fixes one alphabet for the whole list. The proof does not switch $\epsilon$ between groups. The bound includes the erasure alternatives in $K_\infty$ and need not hold for $J$ alone.

### A third alphabet including all sevens and eights

There is a way to drop the common-mode condition at size eight. Put

$$
(x,y,z,t)=(X(W),Y(W),Y(W^*),X(W^*)).
$$

In this subsection add $C$ to the following selection of positive-baseline blocks through eleven.

1. Both $x\cap y$ and $z\cap t$ are nonempty.
2. If $x=y$ is a singleton or $z=t$ is a singleton, the block is deletable.
3. If $x$ or $z$ is a singleton, a closed price-two script exists in at least one orientation.

This gives 15, 43, 716, 5,278 and 64,711 ordinary blocks in increasing size order, or **70,764 with $C$**.

**Corollary.** On this third alphabet $K_\infty(I)\le\lfloor m/6\rfloor$, again sharply.

Delete all copies of $C$. Make two greedy scans of the remaining list from left to right, using $(x,y)$ and $(z,t)$ respectively. For the second scan, a pair accepted in the displayed order becomes a compatible pair in reversed order on the reflected list. Its two outer seams are still positive. Use the same group choices as in Theorem 2, including the terminal rules. Those choices need only conditions 1–3 above. At a conflict pay one surplus, regardless of whether the next letter will make the operation a deletion or a closed insertion. The proof now averages the costs of the two separate constructions.

Encode a mode set by the sum of $2^d$ over its elements. A scan has state 0 for an empty group, 1 through 3 for a pending first letter with the encoded set of left roles, and 4 for a conflicting pair awaiting a third letter. For a block with sets $(x,y)$ update by

$$
f(a,x,y)=
\begin{cases}
x & a=0,\\
0 & a=4\ \text{or the pending set intersects }y,\\
4 & \text{otherwise}.
\end{cases}
$$

Each entry into 4 counts one conflict. For states $(a,b)$ and new states $(i,j)=(f(a,x,y),f(b,z,t))$, the following matrix in state order $0,\ldots,4$ satisfies a one-step bound.

$$
H=\begin{pmatrix}
0&3&3&2&1\\
3&4&3&2&2\\
3&4&4&2&4\\
2&2&2&1&2\\
1&4&2&2&0
\end{pmatrix},\qquad
H_{ij}-H_{ab}\le |W|-6-3\big(\mathbf1_{i=4}+\mathbf1_{j=4}\big).
$$

[Direct substitution](potential.py) checks all 3,650 inequalities on the 146 selected ordinary records. For example, a fully flexible seven takes $(0,0)$ to $(3,3)$, increasing $H$ by exactly one. Since $H_{00}=0$ and $H\ge0$, the two conflict counts sum to at most $\Delta/3$. At least one complete construction uses at most $\Delta/6$ surplus endpoints. Include the deleted copies of $C$ at their exact allowance. This proves the claim without splicing paths from different orientations. $\square$

## 4. All positive blocks through size eleven

**Theorem 3.** Let $\mathcal A$ consist of all positive-baseline eligible blocks of sizes at most eleven and the two blocks $M,C$. On every word over $\mathcal A$,
$K_2(I)\le\lfloor m/6\rfloor$. The sharp asymptotic coefficient of the [interval potential](../capacity/#2-exact-amortization-over-overlapping-windows) is $13/12$.

| Size | Positive blocks admitted | In each uncapped alphabet |
|---:|---:|---:|
| 7 | 15 | 15 |
| 8 | 43 | 37 |
| 9 | 738 | 718 |
| 10 | 5,556 | 5,401 |
| 11 | 69,107 | 66,569 |
| 12 (selected only) | 2 | 1 |
| **Total** | **75,461** | **72,741** |

**Proof.** Write $\Delta=m-6t$. If $\Delta\ge12$, use the cap. For $\Delta\le5$, use the [previous light-history lemma](../capacity/#3-the-sharp-ceiling-for-arbitrary-sizes). For $6\le\Delta\le11$ it suffices to pay $t+1$. In particular, deleting a certified position is enough whenever it leaves total defect at most five.

The first finite test is an automaton for Lemma 1. Use a positive state $+$ and two negative states $-_0,-_1$. A block $W$ permits the following transitions.

$$
+\longrightarrow -_d\quad(d\in X(W)),\qquad
-_d\longrightarrow +\quad(d\in Y(W)).
$$

Every state is allowed at either end by padding. Keep two sets of reachable states, initially all states and the empty set, for zero and one skips. For a skip pass an old state from the first set to the second without changing it. Permit all states if deletion is certified, and just $+$ if only closed insertion is certified. This realizes either a single erasure in the recurrence or an insertion into one joint light history. The deletion certificates come from closed price-one scripts, the [earlier individual paths](../surplus/one.txt) and [16 more paths](deletions.txt). Closed price-two scripts come from the original rows. Either certificate can also be applied via reflection.

Track a second pair of sets for the reflected list, reading its transitions backwards by using $Y(W^*)$ for $X(W)$ and $X(W^*)$ for $Y(W)$. This reverses the arrows and the order of traversal, and uses one global reflection. A missing reflected row supplies no transitions. Finally remember the largest defect of any deletable block so far for the defect-five shortcut. All these tests depend only on 444 distinct records of defect, the four mode sets and the two certificate flags.

At each defect up to eleven, propagate the reachable states. Mark as unresolved those with all four sets empty for which the small-defect shortcut fails. Trace all transitions leading to such states and expand the original choices of blocks, with order and repetition. Defects are positive, so this is a finite acyclic calculation. A separate count from right to left, using predecessor sets and a direct test of both parities on every exception, gives the same list size.

| Defect | Unresolved ordered lists before final replay |
|---:|---:|
| 6 or 7 | 0 |
| 8 | 2 |
| 9 | 118 |
| 10 | 4,639 |
| 11 | 186,498 |

There are 191,257 remaining lists. [Direct histories](paths.txt) cover 323. In the other 190,934 the reader checks a light history of the joined remainder. In 179,450 instances the omitted block has a deletion certificate. In the other 11,484 it has a closed price-two script and the remainder has a positive sign at the insertion point. The [reader](replay.cpp) verifies 7,072,033 cuts, including all price totals and final signs, without using the search rules. This gives the required alternative in every case.

The interval potential has the value of an optimal disjoint packing with baseline one added at each uncovered position. No packed interval contributes more than its length divided by six, and each uncovered block also respects this budget. Singletons on powers of $C$ attain two endpoints per twelve letters. The flip coefficient is $1+\tfrac12\cdot\tfrac16=13/12$. $\square$

### The first two defects beyond the cap

**Theorem 4.** On the whole alphabet $\mathcal A$, $K_\infty(I)\le\lfloor m/6\rfloor$ for every interval of defect at most 13.

In fact $K_2(I)=\min\{t+2,K_\infty(I)\}$. This follows by induction, since an internal cap used after one erasure would cost $2+(t-1)+2=t+3$ and could never improve the outer cap. For $\Delta\le11$ Theorem 3 thus already bounds the uncapped cost.

Write $\Delta=12+j$ with $j=0,1$. We need a cost at most $t+2$. Any certified deletion of defect strictly greater than $j$ leaves defect at most eleven. The shortened list therefore has uncapped cost at most $(t-1)+1=t$, which suffices.

In the remaining lists track three reachable sets for each orientation, indexed by zero, one and two skips. Ordinary transitions preserve the index. Each allowed skip increases it by one. For either orientation, acceptance in any set suffices. To realize a two-skip choice first take all indicated deletions. Use the remaining ordinary transitions for one joint history, then apply the closed insertions. If both insertions use the same positive seam, the first creates two positive seams, so the second can be put on the correct side.

[The enumeration](extend.py) leaves 24 lists of defect twelve and 226,561 of defect thirteen. They are handled as follows.

* In 226,386 lists, omit two positions and replay one light history on the rest. For an omitted position requiring closed insertion, check the sign at its image among the surviving seams. If the omitted zero-based indices are $i<j$, the two seam indices are $i,j-1$. This accounts for 7,660,344 verified cuts.
* In 184 triples, keep one exterior block with a unit history and a positive sign facing the two other blocks. Insert both of them by closed scripts. The necessary [singleton witnesses](short.txt) use four size-eleven blocks.
* The other 15 triples are $MRM$ with $|R|=7$. Delete $R$. A history of prices $(1,2)$ on $MM$ is in the same file.

This proves Theorem 4. $\square$

**Consequence for the search.** Take a shortest violating list over $\mathcal A$ for the uncapped inequality, if one exists. Necessarily $\Delta\ge14$. Put $r=\Delta\bmod 6$. Every position admitting a price-one $++$ history must have defect at most $r$. Indeed, erasing a position of larger defect lowers $\lfloor\Delta/6\rfloor$ by at least one and reduces the number of blocks by one. Minimality on the shorter list would then pay for the erasure. In particular a first violation at defect 14 can only have deletable blocks of sizes seven and eight.

## 5. A middle block that needs three endpoints at a positive seam

For $d\in\{3,6\}$ let $W_d=(1+(jd\bmod17))_{0\le j<17}$. Each is eligible and has no factorization into two eligible blocks. A proper initial interval of at least two labels would be invariant under multiplication by $d$ on residues. Both 3 and 6 have order 16 modulo 17, so the orbit of 1 covers all nonzero residues. A one-letter factor is ineligible.

**Proposition 5.** For any concatenation of $q$ triples $E W_d D$, with the strides chosen independently and $E,D$ as in the [original note](../README.md#3-when-neighboring-histories-disagree), the uncapped joint cost is $J=K_\infty=5q$. On one triple $K_2=5$, while the reset rule costs four.

The two [independent](stride.cpp) [searches](stride_dfs.cpp) exclude zero price for each middle block. Its only unit signs are $--$, and $++$ remains impossible through price two. At price one $E,D$ require $-+,+-$ respectively. If the middle costs one, both neighbors must cost at least two. If it costs two, one neighbor must cost at least two. There is no price-one deletion. Projecting onto each triple gives the lower bound. Resetting the middle at two would accept both unit neighbors.

For attainment use Lemma 1 on $(ED)^q$, with $E$ in role $Y_0$ and $D$ in role $X_0$. The seams inside the pairs are positive. Insert each missing middle block by a closed price-three script checked in the breadth-first search program. The closed insertion argument works unchanged since the prefix is restored and the local insertion weight is $2\cdot17+3$. This proves the equality. The guarded family gives $L\ge N+\lceil 5q/2\rceil$, with coefficient $83/78$, below $13/12$.

## 6. Audit and reproduction

Run the following from the repository root with Bash, Python 3.10 or later, and a C++17 compiler. The first command verifies the previously used small-defect lemma. The second runs the new calculations. The last checks the single-block sign data for $C,D,E,M$.

~~~bash
set -eo pipefail
bash pancake/capacity/run.sh | diff -u pancake/capacity/results.txt -
bash pancake/modes/run.sh | diff -u pancake/modes/results.txt -
python3 -B pancake/special.py
~~~

The [transcript](results.txt) includes the following checks.

* [census.cpp](census.cpp) extends partial permutations and checks every individual classification by breadth-first search with the good-contact potential. This includes the zero-price blocks omitted by the original permutation loop and its doubled-zero depth-first search.
* [check.py](check.py) checks the original certificates and the three additional script columns. [expand.py](expand.py) independently expands each of the 281,282 recorded roles paired with a fixed partner. [assemble2.py](assemble2.py) replays 696 mixed, reflected and insertion histories in the original projected graph. These tests supplement the induction.
* [reverse.py](reverse.py) obtains the counts independently by reading from the other end. It checks every listed exception against both alternating phases and every possible omission, and verifies distinctness. The two counts agree at each defect through eleven. A separate audit of the two-skip extension counted 4,529,003 and 2,164,207,982,281,137 lists after the deletion shortcut at defects 12 and 13. It matched the residual counts and verified all 746 instances of adjacent double insertion in the two-omission stream.
* [fit.cpp](fit.cpp) uses [194 seed histories](seeds.txt) to generate a short binary stream, one path per request. The first byte gives the cut count, the next bytes give the cut lengths in the doubled word, and the final one or two bytes identify the omitted positions in increasing order, starting from zero. The two-omission run also uses the [earlier seeds](../capacity/templates.txt). The [separate replay program](replay.cpp) reads the requests and this stream. It rejects missing or surplus data. The seeds and the heuristics used to find them do not have to be exhaustive. In the direct and deletion data the last field encodes cuts by character code minus 64.
* The two stride searches agree on 3,495,546 and 1,535,306 reachable states. The price masks are $0,8,14$ at prices zero, one and two, with bit indices in the order $++,+-,-+,--$.

The port model and deletion argument are Shapko's. The new results concern the composition of the projected histories and the scope of this particular erasure and packing method. A literature search on prefix reversals, the $13/12$ bound and overlapping block histories did not identify an earlier statement of these composition results. That priority assessment is provisional. The proof has been checked with separate implementations and an independent computational review within this project. It has no external peer review or proof-assistant certification.

The capped result leaves open zero-baseline blocks, the other size-twelve blocks and larger blocks. The uncapped results leave out many mixtures even within $\mathcal A$. On $\mathcal A$, a strict improvement requires at least three surplus endpoints on a window of defect at least 14 and a list outside each of the three uncapped alphabets.
