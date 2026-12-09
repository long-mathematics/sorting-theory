# A deadline for the last untouched key

**Theorem.** If an algorithm sorts 23 keys in 75 comparisons, then on some input it has compared every key by comparison 67. If it can defer touching the last key beyond comparison 66 on *every* input, then after comparison 66 a particular order on the other 22 keys, or its dual, must occur. It has 17 linear extensions and needs five further comparisons to sort those 22 keys alone.

Here “touch” means to use a key as an operand of a comparison. The simpler bound of 68 below has a short direct proof. A finite calculation strengthens it to 67 and identifies the two states at 66. The result applies to unrestricted adaptive comparison trees. The unrestricted optimum is still between 75 and 76. [Sorting numbers through 22, Table 7](https://arxiv.org/pdf/2206.05597)

## Inserting a fresh key

Let $`D(P)`$ be the worst-case number of comparisons needed to sort a known strict partial order $`P`$. Its incomparability graph joins two keys whenever their relative order is unknown. The connected components are totally ordered by the poset and give its decomposition into ordinal summands. Indeed an outside vertex comparable to both endpoints of an incomparability edge must be on the same side of both. Write $`c`$ for the number of components. With $`x`$ a new key unconstrained relative to $`P`$, we have

```math
D(P+\{x\})\ \ge\ D(P)+\lceil\log_2(c+1)\rceil .
```

To prove this, restrict the possible total orders by placing $`x`$ in one of the $`c+1`$ gaps between entire summands, including the two end gaps. The old extension and the chosen gap can vary independently. A comparison of two old keys conveys information only about the old extension. A comparison involving $`x`$ conveys information only about the gap. Answer queries in each problem according to an independent optimal worst-case adversary. Its remaining optimal depth decreases by at most one per relevant comparison. Both problems must be solved.

Also $`e(P)\ge |P|-c+1`$, where $`e(P)`$ counts linear extensions. The graph of linear extensions under adjacent incomparable swaps is connected, by bubbling letters into any desired extension order. Both orientations of every incomparable pair occur. A spanning tree must therefore contain an edge swapping each incomparable pair at least once, so there are at most $`e(P)-1`$ incomparable pairs. The incomparability graph has at least $`|P|-c`$ edges. In particular a connected $`m`$-point incomparability graph gives at least $`m`$ extensions.

## Simulating the first comparisons on 22 keys

Suppose every path leaves at least one key untouched through depth $`d`$. We can execute these $`d`$ comparisons on 22 actual keys. Map new labels as they first appear to unused actual keys. At depth $`d`$ designate one untouched label as the extra key $`x`$, and map any remaining labels to the remaining actual keys. The old comparisons then describe an order $`P`$ on the 22 actual keys, and the original 23-key algorithm must be able to sort $`P+\{x\}`$ with $`r=75-d`$ comparisons. Thus

```math
23e(P)\le 2^r,\qquad D(P+\{x\})\le r.
```

Some reachable $`P`$ must satisfy $`D(P)>r-5`$. Otherwise this simulation would sort 22 arbitrary keys using at most $`d+(r-5)=70`$ comparisons, contrary to $`S(22)=71`$. The fresh-key bound shows that this exceptional order has $`c\le15`$. It follows that $`e(P)\ge8`$. Taking $`d=68`$ would instead require $`23e(P)\le128`$. Thus comparison 68 is a deadline on some path even without a computational search.

### A deadline for any number of keys

The same proof gives a bound for a tree of height $`H`$ sorting $`N+1`$ keys, where $`N\ge1`$. Let $`h=H-S(N)`$, the budget above the optimal cost of sorting $`N`$ keys. If every input has an untouched key after comparison $`d`$, simulation gives a reachable $`N`$-key state $`P`$ with $`D(P)\ge S(N)-d`$. Otherwise the simulated prefix and its optimal continuations would beat $`S(N)`$. The insertion lower bound and $`D(P+\{x\})\le H-d`$ imply $`c\le 2^h-1`$. Combining $`e(P)\ge\max(1,N-c+1)`$ with the leaf bound for the $`N+1`$ insertion slots gives

```math
 2^{H-d}\ \ge\ (N+1)\max\{1,N+2-2^h\}.
```

Consequently some input has every key touched by comparison

```math
 H+1-\left\lceil\log_2\left((N+1)\max\{1,N+2-2^h\}\right)\right\rceil .
```

Here a path ending early has necessarily touched every key. For $`N=22`$ and $`H=75`$ the right side is $`76-\lceil\log_2(184)\rceil=68`$.

## The last two budgets

For $`d=67`$ test each order with $`c\le15`$, $`D(P)>3`$, and $`e(P)\le11`$ for the ability to sort $`P+\{x\}`$ in eight comparisons. For $`d=66`$ the corresponding thresholds are $`D(P)>4`$, $`e(P)\le22`$ and nine comparisons. The first test has zero survivors. The second has exactly the following dual pair. In each case $`P`$ is a six-key chain, followed in ordinal sum by a ten-key component and another six-key chain. Number the component in a linear extension from 0 through 9. Entry $`j`$ in its word encodes the strict predecessors of key $`j`$ as a bitmask, with bit $`i`$ representing key $`i`$.

~~~text
(0, 0, 1, 3, 11, 27, 59, 123, 251, 507)
(0, 0, 1, 5, 13, 29, 61, 125, 253, 255)
~~~

In both cases $`e(P)=17`$ and $`D(P)=5`$. The exact test gives $`D(P+\{x\})=9`$. The lower bound also follows from the 391 compatible orders. These are possible residual states. Whether a full 75-comparison tree can reach and exploit them is a separate question.

## Completeness of the finite test

Write $`m_i\ge2`$ for the sizes of nonsingleton components. Then $`\sum_i(m_i-1)=22-c\ge7`$ and $`\prod_i m_i\le e(P)\le22`$. There can be at most two such components. With three, the minimum product at deficit at least seven is $`2\cdot2\cdot6=24`$. Merging two sizes $`a,b`$ into $`a+b-1`$ preserves the deficit and decreases the product, so the bound covers larger numbers of components. The script enumerates the one- and two-component possibilities in both orders, placing the singleton chains before, between and after them.

To generate all connected orders up to the required extension bound, remove a maximal key $`z`$. In the remaining order let $`A`$ be its first ordinal component, and let $`B`$ be the remaining ordinal sum. The predecessor set of $`z`$ must be a proper ideal of $`A`$. In fact if it contained all of $`A`$, this first component would be isolated in the original incomparability graph. A predecessor in $`B`$ would force all of $`A`$ below $`z`$. Conversely, adding $`z`$ above any proper ideal of $`A`$ and incomparable with $`B`$ gives a connected incomparability graph, since $`z`$ meets $`A`$ and every component of $`B`$ by incomparabilities. For every extension of $`A\oplus B`$, at least $`|B|+1`$ gaps after $`A`$ accept $`z`$. This proves the pruning bound used for $`e(A)e(B)`$. A single vertex starts the recursion. The programs relabel generated orders canonically by minimizing their predecessor words over all their linear extensions. Every such relabelling is examined.

For each eligible $`P`$ the exact decision-tree calculation enumerates its linear extensions. For $`P+\{x\}`$ it places $`x`$ in each of the 23 slots of each old extension. A bit set records the total orders still possible. A set sorts within budget $`r`$ if it has at most one member, or some pair comparison splits it into two sets both sortable within budget $`r-1`$. More than $`2^r`$ members gives immediate failure. The depth $`D(P)`$ for an ordinal sum is the sum of the component depths by the same independent adversary argument. The same finite recursion verifies both the four-comparison obstruction on the exceptional old order and the nine-comparison upper bound after insertion.

Run the following command with Python 3.11 or later. It uses only the standard library, regenerates the orders and checks duality of the two survivors. [Source](last_key.py) · [Expected output](last-key-output.txt)

~~~sh
python3 -B last_key.py | diff -u last-key-output.txt -
~~~
