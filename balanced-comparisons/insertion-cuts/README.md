# Gold partitions from insertion cuts

Research note · 11 December 2026 · Developed and checked with OpenAI Codex. This follow-up is separate from the [width-three manuscript](../manuscript/).

Fix a point $v$ of a finite poset $P$. Look at the possible ranks of each point incomparable with $v$, ordering just those points. **If every window of a specified length contains the entire rank range of some point, then two comparisons with $v$ give a gold partition.** Different windows may use different points. We give an explicit window length and a test using only the order relation.

The starting point is [@danwahl’s chain-insertion reduction](https://lefttosolve.com/r/53221) for the [1/3–2/3 conjecture at Left to Solve](https://lefttosolve.com/p/Conjecture_1_3_to_2_3.conjecture_1_3_to_2_3). Its [pinned Lean source](https://github.com/lefttosolve2/open-math-agents/blob/ce9248f87589fc3c6526d77dff23ad9a7d4f85e5/reductions/Conjecture_1_3_to_2_3.conjecture_1_3_to_2_3.R1.H3.R1.H2.R1.lean) gives the central-gap argument used below. We replace the chain by rank intervals and strengthen the conclusion to [Peczarski’s gold partition](https://doi.org/10.1007/s11083-006-9033-1). The general conjectures remain open.

## The test

Write $n=|P|$, let $Q$ be the induced order on the $q$ points incomparable with $v$, and put $c=n-1-q$. For $x$ in $Q$ write

```math
d(x)=|\{z\in Q:z\le x\}|,\qquad
u(x)=|\{z\in Q:x\le z\}|,\qquad
r(x)=q+1-u(x).
```

In an extension of $Q$ the earliest and latest possible ranks of $x$ are $d(x)$ and $r(x)$, respectively. Indeed we can put the strict predecessors first and then $x$, or use the dual construction. Use a final sentinel $`\top`$ with $`d(\top)=r(\top)=q+1`$. Define

```math
B(v)=\max_{0\le t\le q}
\left(\min_{y\in Q\cup\{\top\},\ d(y)>t} r(y)-t\right),
\qquad t\in\mathbb Z.
```

Equivalently, $B(v)$ is the least positive length such that each window of that length in ranks $`1,\ldots,q`$ contains some whole interval $[d(y),r(y)]$. The sentinel handles shorter suffixes. After computing the ranks, bucket the smallest $r$ by $d$ and take suffix minima. This takes linear time per pivot after the rank bounds are known.

**Theorem.** Write $N=e(P)$ and $M=e(P-v)$ for the numbers of linear extensions. Either of the following inequalities suffices, with the second implying the first.

```math
3B(v)M\le N,\qquad\qquad 3(c+1)B(v)\le n.
```

There are two distinct points in $Q$ such that comparing $v$ with them in a suitable fixed order leaves counts $`t_1,t_2`$ after the first and second answers satisfying $`t_1+t_2\le N`$ for every answer sequence. The first comparison is balanced, with each answer occurring in at least a third of the extensions. The structural test certifies existence. The proof choosing the points uses comparison probabilities.

### Proof of the first test

Write $`\prec`$ for precedence in a uniformly random extension of $P$. Give an initial sentinel $`\bot`$ rank zero, and put the sentinels before and after all actual points. Set $`p_x=\Pr(x\prec v)`$, so $`p_{\bot}=1`$ and $`p_{\top}=0`$.

Choose $x$ maximizing $d(x)$ among points of $`Q\cup\{\bot\}`$ with $`p_x\ge 1/2`$. Set $t=d(x)$. Choose $y$ attaining the inner minimum in the definition of $B(v)$ at $t$. Then $`p_y<1/2`$ and $`r(y)-d(x)\le B(v)`$. The first assertion follows from maximality of $t$, even if $x,y$ are incomparable.

Fix an extension of $P-v$. When reinserting $v$, all its predecessors must be before it and all its successors after it. Thus a legal slot is determined by the number of points of $Q$ before it. To have $`x\prec v\prec y`$, this number must be at least $d(x)$ and at most $r(y)-1$. Summing the slot bound over the $M$ extensions gives

```math
\Pr(x\prec v\prec y)\le (r(y)-d(x))M/N\le 1/3.
```

If $`x=\bot`$ this event has probability $`1-p_y>1/2`$. If $`y=\top`$ it has probability $`p_x\ge1/2`$. Hence both points are real and distinct.

Put $`A=\{v\prec x\}`$ and $`D=\{y\prec v\}`$. Each has probability at most a half and their union has probability at least two thirds. They may overlap. Let $s$ be the larger of their two probabilities, so $`1/3\le s\le1/2`$. Ask the comparison for this larger event first, then the other regardless of the answer. On the branch of mass $s$, the two surviving masses sum to at most $2s$. On its complement, the second answer leaves either a subset of the other event or the event that neither occurred. Both have mass at most $s$, so the sum is at most $(1-s)+s=1$. This is the [two-minority argument](../related/gold/README.md#1-what-failure-would-imply) applied at this cut.

### Why the structural test works

Here is the gap-transfer argument from the linked reduction. In an extension of $P-v$, the $c$ points comparable with $v$ appear as its predecessors followed by its successors. Fix their order and also the internal order of $Q$. Interleaving the two lists amounts to assigning the $q$ points to the $c+1$ gaps in order. Write $`g_i`$ for the occupancies and $j$ for the central gap, after all predecessors and before all successors. Exactly $`g_j+1`$ slots permit insertion.

For any other gap $i$ and positive integer $k$, transfer $k$ units of occupancy from $i$ to $j$ in every legal interleaving with $`g_i\ge k`$, preserving both internal orders. This is injective since the original occupancies can be recovered. If $`i<j`$, points of $Q$ move later past predecessors of $v$. No such point can be required to precede a predecessor of $v$, by transitivity. If $`i>j`$, the dual argument applies. Every image is legal and has $`g_j\ge k`$.

Summing over $k$ and the internal orders shows that under a uniform extension of $P-v$, the expected central occupancy is at least every other expected occupancy. Consequently

```math
N/M=1+\mathbb E g_j\ge 1+q/(c+1)=n/(c+1).
```

This proves the implication and completes the proof.

## Comparison with the chain test

Let $C$ be a chain of length $h$ in $Q$. The point at position $i$ has earliest rank at least $i$ and latest rank at most $q-h+i$. For $`t<h`$ use its point at position $t+1$ in the inner minimum. For $`t\ge h`$ use the sentinel. Thus $`B(v)\le q-h+1`$, recovering the sufficient condition $`3(c+1)(q-h+1)\le n`$ from the linked reduction. In this special case one can restrict the choice of both endpoints to the chain and sentinels throughout the proof, using the same rank bounds.

**Strict improvement at unbounded width.** Take $v$ isolated and $Q$ an ordinal sum of six antichains of size $`w\ge2`$. All points of an earlier block precede every point of a later block. The rank intervals are exactly the six blocks, so $B(v)=2w-1$. The new test passes since $`3(2w-1)\le6w+1`$. The longest chain has length six and $`3(6w-5)>6w+1`$ for $`w\ge2`$. At any other pivot there are only $w$ incomparable partners, so even $`3(c+1)>n`$. These orders have symmetries. The next examples remove that shortcut.

## Examples in both residual cases

The [two hypotheses](https://github.com/lefttosolve2/open-math-agents/blob/ce9248f87589fc3c6526d77dff23ad9a7d4f85e5/reductions/Conjecture_1_3_to_2_3.conjecture_1_3_to_2_3.R1.H3.R1.H2.R1.lean#L1681-L1709) split according to whether some minimal point has at least seven incomparable partners. The following orders meet the hypotheses on their respective sides, including rigidity and the strict swap bound. Both also meet the [separate condition on autonomous subsets](https://lefttosolve.com/p/Conjecture_1_3_to_2_3.conjecture_1_3_to_2_3.R3.H2). This verifies that the criterion removes cases from each branch. It does not settle either branch.

| Order | Degrees of minimal points | $q$ at $v$ | $q+1-h$ for a longest chain | $B(v)$ | Maximum fraction admitting a swap |
| --- | --- | --- | --- | --- | --- |
| [87 points](https://lefttosolve.com/p/Conjecture_1_3_to_2_3.conjecture_1_3_to_2_3.R1.H3.R1.H2.R1.H2) | 1, 5 | 84 | 43 | 9 | below 0.581 |
| [91 points](https://lefttosolve.com/p/Conjecture_1_3_to_2_3.conjecture_1_3_to_2_3.R1.H3.R1.H2.R1.H1) | 1, 9 | 88 | 45 | 9 | below 0.566 |

In each order $c=2$, so the structural threshold is $`3\cdot3\cdot9=81`$. The chain test fails at **every** pivot.

**Construction.** Start with $a$, then eleven blocks, then $b$, in ordinal sum. Each block is the disjoint union of chains of lengths 1, 3 and 4, except that the first block in the 87-point example omits the length-4 chain. Delete the following relations from the strict order.

* Delete the relation from $a$ to the singleton in the first block.
* At each boundary between blocks, delete the relation from the last point of the length-3 chain on the left to the first point of the length-4 chain on the right.
* Delete the relation from the last point of the final length-3 chain to $b$.

These are covers. Add $v$ with $`a<v<b`$ and incomparable with every block point. Taking $v$ and one point from each chain in the final block gives an antichain of size four.

**Exact checks.** [examples.py](examples.py) labels $a$ by zero, then labels the chains in the order listed, then $v,b$. It checks transitivity, the rank criterion and the longest-chain bound. The comparisons found are with labels 44 then 43 for pivot 85, and 47 then 46 for pivot 89. The [transcript](verified.txt) records exact worst costs, swap fractions and extension counts. Three details explain how the checks avoid enumerating all extensions.

1. Starting with one color, refine each vertex color using its old color and the multisets of predecessor and successor colors. Automorphisms preserve all rounds. Distinct final colors imply rigidity.
2. For each incomparable pair start with those two points and add every outside point that distinguishes a member from the first point by a strict comparison in either direction. Repeat to closure. Every autonomous set containing the pair must contain that closure. In both examples all such closures are the whole order, so every proper autonomous set is a chain.
3. Count paths through the ideals by adjoining one available point at a time. Prefix counts times suffix counts on edges inserting $v$ give the law of the set preceding $v$. To count extensions allowing a swap of $x,y$ with $x$ first, require both available when choosing $x$, allow only points incomparable with $x$ until choosing $y$, then count every completion. This is necessary and sufficient. The intervening points cannot precede $y$ in the poset since it was available, and cannot be above $y$ since they appeared first. Swapping gives a bijection with the reverse orientation, so double the count. The program compares these counts with literal swaps through five points.

### What remains

A counterexample to either conjecture would need, at **every** pivot, a window of length $`\lfloor N/(3M)\rfloor`$ containing no whole rank interval, with the empty window allowed for length zero. The absence of such a pivot certificate is possible even with the other restrictions. Keep just the first three blocks in each construction and apply the same rule at the new final boundary. The 23- and 27-point orders still meet the respective branch hypotheses and the autonomous-set condition. The program counts extensions again after each deletion and verifies $`3B(v)M>N`$ for every pivot of both orders. Direct counts nevertheless certify gold. Comparing pivot 21 with 12 and then 11 gives worst sum $44855/46533$ of the initial count. Comparing pivot 25 with 15 and then 14 gives $592702/596531$. Thus the uniform slot bound can fail even when the same rule for choosing comparisons succeeds.

## Reproduction and scope

Run from this directory with Python 3.11 or later and Lean 4.36.0. Both use only their standard libraries.

```bash
python3 -I -S -B check.py
python3 -S -B examples.py
lean InsertionCuts.lean
```

[check.py](check.py) enumerates every strict partial order compatible with the displayed label order through six points, by adjoining a new maximum label above an arbitrary ideal. Every isomorphism class is represented, with possible repetitions. For every pivot it checks the gap-transfer inequality, all slot bounds with increasing $d$, the comparison with the chain test and the four answer costs whenever the extension-count test succeeds. The output columns `chain`, `cut` and `ratio` count successful **order–pivot pairs** for the old structural test, the new structural test and the extension-count test, respectively.

[InsertionCuts.lean](InsertionCuts.lean) proves the abstract counting implication. Given consistent joint counts, the slot bound, coverage of each cut and $`3BM\le N`$, it obtains distinct nonsentinel endpoints, balance and all four gold inequalities in one of the two question orders. The derivation of these hypotheses from a poset, including gap transfer, is the written argument above. This file does not formalize the unrestricted conjecture or discharge a Left to Solve submission.
