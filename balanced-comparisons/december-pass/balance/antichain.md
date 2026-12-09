# Gold from an antichain with few external incomparabilities

Research note, 9 December 2026. Let $`A`$ be an antichain of size $`k\ge3`$ in a finite poset. Suppose each member of $`A`$ is incomparable with **at most one** element outside $`A`$. The order induced by the exterior can have arbitrary size and width.

**Theorem.** Two comparisons inside $`A`$, both specified in advance, give a gold partition of the whole poset. Moreover some comparison inside $`A`$ has smaller-side probability at least

```math
 \frac12-\frac{k}{2(k^2+k-1)(\lceil k/2\rceil-1)} .
```

For example the bound is $`4/11`$ for $`k=3`$ and $`15/38`$ for $`k=4`$. In particular the theorem applies whenever the width $`k\ge3`$ is at least the maximum number of incomparable partners of a point. For the gold partition convention see [Peczarski (2006)](https://doi.org/10.1007/s11083-006-9033-1) and [Peczarski (2017), pp. 106–107](https://cdm.ucalgary.ca/article/download/62349/46785/178291#page=2). Equivalently, in any counterexample to ordinary balance or gold, every antichain of size at least three must contain a point with at least two incomparable partners outside the antichain. The proof is independent of the width-three certificates.

## Encoding the extensions

If an exterior point is incomparable with two members of $`A`$, those two have identical comparisons with every other exterior point. Indeed both are comparable with every other exterior point, and opposite directions would make them comparable to each other. Transposing the two is an automorphism. Their comparison splits the extensions exactly in half, which suffices.

In all other cases each exterior point is comparable to at least $`k-1`$ members of $`A`$. Its comparisons with these members run in the same direction. Let $`L`$ contain the exterior points below their comparable members, and let $`U`$ contain those above. Every element of $`L`$ is below every element of $`U`$, since they share at least $`k-2\ge1`$ comparable members of $`A`$. Call a label in $`A`$ lower if its possible exterior incomparable partner belongs to $`L`$, and upper if it belongs to $`U`$. Assign labels with no such partner to either class.

Start with an extension of $`L`$, a permutation of $`A`$, and an extension of $`U`$, concatenated in this order. One may swap the last lower point with the first antichain point if they are incomparable. Independently one may swap the last antichain point with the first upper point if that pair is incomparable. Every extension occurs uniquely. Indeed any antichain point preceding some lower point must be its unique incomparable antichain partner. That antichain point follows all other lower points, and the exceptional lower point precedes all other antichain points. This gives the specified adjacent swap. The upper boundary follows by duality. Each extension recovers the three internal words and which swaps were applied.

## Two comparisons fixed in advance

Choose three labels, two of the same class. Use the dual order when necessary so that $`a,b`$ belong to the lower class. Let $`c`$ be the third. We will name $`a,b`$ in the order that makes $`a\prec b`$ the larger first answer, using either order in a tie. The second comparison is $`b`$ versus $`c`$. Here $`\prec`$ denotes precedence in the extension.

In the concatenation description, fix the two exterior words, the three base positions of $`a,b,c`$ in the permutation of $`A`$, and the letters at every other base position. Sum over the two boundary-swap choices. If the first global antichain position lies outside the chosen three, the lower multiplicity factor is constant. Otherwise it is one or two according to the label in the first of the three positions. The same applies at the upper boundary. Neither swap changes the order restricted to $`A`$.

If $`c`$ is upper, the six counts in this class are proportional to the first row below; if $`c`$ is lower, they are proportional to the second row. The entries $`u,v,w`$ lie in $`[1,2]`$. For instance, $`u`$ is two exactly when the first global antichain position is among the three and $`a`$ can swap there. A factor common to all six orders cancels.

| Type of $`c`$ | $`abc`$ | $`acb`$ | $`bac`$ | $`bca`$ | $`cab`$ | $`cba`$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Upper | $`uw`$ | $`u`$ | $`vw`$ | $`v`$ | $`1`$ | $`1`$ |
| Lower | $`u`$ | $`u`$ | $`v`$ | $`v`$ | $`w`$ | $`w`$ |

On the $`a\prec b`$ branch the two children have counts $`abc`$ and $`acb+cab`$. Each is at most $`bac+bca+cba`$, the count of the other first answer, within every fixed class. In the first row this holds since $`uw\le2w\le w+2\le vw+v+1`$ and $`u+1\le3\le vw+v+1`$. In the second row $`u\le2`$ and $`u+w\le v+v+w`$. These linear inequalities survive summation over the classes.

Thus on the larger first branch either second answer leaves at most the size of the smaller first branch. On the smaller first branch even two copies of its count are at most the original total. This is the gold condition on every path. Naming the labels used only unconditional probabilities in the original poset.

## How close to one half?

Let $`l_i`$ be the probability that the lower swap actually occurs with antichain label $`i`$ and define $`r_i`$ for the upper swap. Condition on the exterior words. Let $`B,C\in\{0,1\}`$ record whether the last lower point and first upper point, respectively, have an incomparable antichain partner. The two possible partners are distinct. Counting permutations and allowed choices of swaps gives

```math
 N=k!+(B+C)(k-1)!+BC(k-2)! .
```

The number with the lower swap is $`B(k-1)!+BC(k-2)!`$. With $`B=1`$ the resulting conditional probability is at most $`k/(k^2+k-1)`$, the value at $`C=1`$. The dual estimate holds for an upper swap. In particular every $`l_i`$ and $`r_i`$ lies between zero and this same bound after averaging over the exterior words.

Take two members $`i,j`$ of the lower class. Given the exterior words and which boundary swaps actually occur, the antichain permutation is uniform subject to the possible prescribed first and last letters. If neither $`i`$ nor $`j`$ participates in the lower swap their relative order is fair, since neither can be prescribed last. Otherwise their order is fixed by the first letter. It follows that $`2\Pr(i\prec j)-1=l_i-l_j`$. For two upper-class members the analogous difference is $`r_j-r_i`$.

Some class has $`m\ge\lceil k/2\rceil`$ members. Among $`m`$ numbers in an interval of length $`k/(k^2+k-1)`$ two consecutive numbers differ by at most $`k/((k^2+k-1)(m-1))`$. The corresponding comparison gives the stated bound.

## Exact checks

Run `python3 -I -S -B antichain_check.py` in this directory. The checker enumerates naturally labelled orders through six points, their uniform extensions, and every antichain satisfying the hypotheses. It tests the stated probability bound and the gold strategy for every admissible triple in both orientations. It also compares the boundary-swap description to the exact number of extensions. [Recorded output](antichain-verified.txt)
