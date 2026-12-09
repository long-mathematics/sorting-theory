# Exact balance when each element has at most two incomparable elements

Let $`P`$ be a finite poset, and let $`\pi(P)`$ be the maximum degree of its incomparability graph. For a uniformly random linear extension, the balance of a pair is the smaller probability of its two orders. Write $`\delta(P)`$ for the maximum pair balance, taking $`\delta(P)=0`$ for a chain. Use Fibonacci numbers $`F_0=0`$, $`F_1=1`$, $`F_{n+1}=F_n+F_{n-1}`$.

**Theorem.** Among finite nonchains with $`\pi(P)\le 2`$, the set of balance constants is exactly

```math
\left\{\frac{F_{n-1}}{F_{n+1}}:n\ge2\right\}.
```

The value $`1/3`$ occurs precisely for ordinal sums of singletons and three-point orders with one relation, with at least one three-point summand. For every other nonchain in this class, $`\delta(P)\ge 3/8`$. The five-point path attains the bound, so the gap above $`1/3`$ is exactly $`1/24`$.

## Incomparability components

An element comparable with both ends of an incomparability edge lies above both or below both, by transitivity. Thus an element outside an incomparability component is on the same side of every vertex of that component. Applying this observation in both components shows that the components form an ordinal sum. Linear extensions concatenate in component order, so their counts multiply and the balance constant is the largest component constant.

Every connected graph of maximum degree two is a singleton, a path, or a cycle. In a cycle of length $`n\ge5`$, the vertices comparable with a given vertex form a connected path in the incomparability graph. All its comparabilities therefore point in the same direction. The comparability graph would be bipartite, with the vertices having only upward edges on one side and those having only downward edges on the other. For $`n=5`$ that graph is a five-cycle. For $`n\ge6`$ it contains the triangle on cyclic indices $`1,3,5`$. This leaves only the cycles of lengths three and four. The first is the three-element antichain. The second is the disjoint union of two two-element chains. Both have six extensions and balance $`1/2`$, by symmetry between two minimal elements.

For a path with vertices $`x_1,\ldots,x_n`$ in path order, the nonneighbor suffix $`x_{i+2},\ldots,x_n`$ is connected, so $`x_i`$ lies on one side of the entire suffix. Consecutive nonempty suffixes have the vertex $`x_{i+3}`$ in common. The incomparable vertices $`x_i,x_{i+1}`$ must then lie on the same side of $`x_{i+3}`$. Up to duality, the relations are exactly $`x_i<x_j`$ for $`j\ge i+2`$.

## Counting path extensions

Call this path order $`Q_n`$. The only inversions of the identity order that a linear extension can make are swaps of adjacent indices. Two consecutive edges cannot both be inverted, since that would reverse a comparable pair at distance two. Conversely, any matching of the path gives a unique extension by swapping its pairs in the identity order. Matching the first vertex with the second or leaving it unmatched gives $`e(Q_n)=F_{n+1}`$, with the empty and single-vertex paths each counted once.

Using the edge at positions $`i,i+1`$ leaves independent paths with $`i-1`$ and $`n-i-1`$ vertices. Hence

```math
\Pr(x_{i+1}\text{ precedes }x_i)=\frac{F_i F_{n-i}}{F_{n+1}}.
```

For positive $`a,b`$, the identity $`F_{a+b-1}=F_aF_b+F_{a-1}F_{b-1}`$ follows from the Fibonacci recursion. Thus every numerator is at most $`F_{n-1}`$, with equality at either end of the path. As $`F_{n+1}=2F_{n-1}+F_{n-2}`$ for $`n\ge2`$, every displayed probability is at most one half. This proves $`\delta(Q_n)=F_{n-1}/F_{n+1}`$. The paths of sizes two, three and four give $`1/2`$, $`1/3`$ and $`2/5`$. For $`n\ge5`$ the recursion gives

```math
8F_{n-1}-3F_{n+1}=F_{n-5}.
```

It follows that $`\delta(Q_5)=3/8`$ and $`\delta(Q_n)>3/8`$ for $`n\ge6`$. Every listed value is attained by its path. Taking component maxima completes the proof, including the ordinal-sum characterization. In particular, equality at $`3/8`$ requires at least one five-point path, with every other component a singleton or a path of size three or five.

## The exact two-comparison cost on the paths

In Peczarski's gold partition problem, let $`t_0=e(P)`$ and let $`t_1,t_2`$ count the extensions consistent with the first and second answers. Write $`g(P)`$ for the least worst-case value of $`(t_1+t_2)/t_0`$ over two comparisons fixed in advance. A forced answer preserves the previous count. [Peczarski, *The Gold Partition Conjecture*, Order 23 (2006), 89–95](https://doi.org/10.1007/s11083-006-9033-1).

**Proposition.** Every $`Q_n`$ with $`n\ge2`$ has $`g(Q_n)=1`$, even when the second comparison may depend on the first answer.

For $`n\ge3`$, ask about edges 1 and 2 in that order. If edge 1 is swapped, the second answer is forced and $`t_1+t_2=2F_{n-1}\le F_{n+1}`$. Otherwise $`t_1=F_n`$, and the two counts after the second question are $`F_{n-1}`$ and $`F_{n-2}`$. The worst sum is $`F_n+F_{n-1}=F_{n+1}`$. For $`n=2`$, ask twice about the unique edge.

For the lower bound, follow the identity extension. A forced first question already leaves $`t_1=t_0`$. If the first question tests edge $`i`$, it removes exactly $`t_0-t_1=F_i F_{n-i}`$ matchings, at most $`t_0/2`$. A forced second answer therefore gives $`t_1+t_2=2t_1\ge t_0`$. For a distinct second edge $`j<i`$, the surviving matchings avoid edges $`j`$ and $`i`$. Cutting at both edges gives

```math
t_2=F_{j+1}F_{i-j+1}F_{n-i+1}\ge F_i F_{n-i}=t_0-t_1.
```

Here the recursion gives $`F_{j+1}F_{i-j+1}-F_i=F_{j-1}F_{i-j-1}\ge0`$. Reflection of the path covers $`j>i`$. This argument applies to whichever second comparison the algorithm chooses on the identity branch. Thus connected examples with unbounded extension counts attain cost one, while the [large-degree theorem](../gold/README.md) gives the sharp asymptotic cost $`6/7`$ as $`\pi(P)`$ tends to infinity.

## The classical sorting example

Along the identity extension of $`Q_n`$, a comparison algorithm has to query every adjacent pair. If it omits one, swapping just that pair gives an extension with the same answers. Querying all adjacent pairs suffices because all other pair orders are prescribed. The exact worst-case comparison count is $`n-1`$. Since $`e(Q_n)=F_{n+1}`$, its ratio to $`\log_2 e(Q_n)`$ tends to $`1/\log_2\varphi`$, where $`\varphi=(1+\sqrt5)/2`$.

The sorting depth for a general degree-two order is the sum of $`n-1`$ over its path components of size $`n`$, plus three per cycle. Each cycle has six possible extensions, so two binary comparisons cannot suffice. Three comparisons sort three arbitrary keys or merge two chains of length two. Sorting the ordinal components separately achieves the sum. For the reverse bound, a comparison within one component leaves all other extension choices available. An adversary in that component can always preserve all but at most one unit of its remaining optimal worst-case depth. The sum of the remaining depths therefore decreases by at most one per query.

Peczarski's workshop problem credits Linial's 1984 paper with the tight family for the golden-ratio sorting bound. [Linial, *The Information-Theoretic Bound is Good for Merging*, SIAM Journal on Computing 13 (1984), 795–801](https://doi.org/10.1137/0213049). [Peczarski and Kézdy, Louisville workshop statement (2010), problem 1](https://dwest.web.illinois.edu/regs/UL2010.pdf#page=1).

Igarashi and Wood gave the Fibonacci enumeration and exact comparison count for these orders as the case of 1-sorted sequences. Brightwell, Felsner and Trotter used the same finite path orders for the asymptotic sorting lower bound. [Igarashi and Wood, *Roughly Sorting: A Generalization of Sorting*, University of Waterloo report CS-87-55 (1987), Theorems 5.1 and 5.4](https://cs.uwaterloo.ca/research/tr/1987/CS-87-55.pdf#page=14). [Brightwell, Felsner and Trotter, *Balancing Pairs and the Cross Product Conjecture*, Order 12 (1995), 327–349, p. 348](https://trotter.math.gatech.edu/papers/97.pdf#page=22).

The [exact checker](degree_two_check.py) enumerates every naturally labelled order on up to seven vertices, filters by degree, and compares actual extension counts, pair probabilities and optimal sorting depths with the formulas. On every connected path it also evaluates the optimal adaptive two-question cost and the prescribed first-two-edges strategy. Run `python3 -I -S -B degree_two_check.py` from this directory. The [expected output](degree-two-verified.txt) gives the size, number of eligible labelled orders, and counts by balance constant.
