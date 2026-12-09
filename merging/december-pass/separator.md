# Upper bounds by finding where a merge crosses a cut

A merge of two sorted lists is a lattice path from the southwest to the northeast corner of an $`m`$ by $`n`$ rectangle. Reading an A takes one step east. Reading a B takes one step north. We considered a family of merge algorithms that first identify one letter on this path, then merge the portions before and after it separately.

Choose a nonempty proper lower ideal of the grid vertices in coordinatewise order. It contains the southwest corner and omits the northeast corner. Every merge path leaves the ideal through exactly one edge. Its possible exit edges have a fixed order from northwest to southeast along the ideal boundary. Between consecutive exit edges lies the center $`(i-1/2,j-1/2)`$ of a unit square. Comparing $`A_i`$ and $`B_j`$ tells on which side the exit lies. Indeed, a merge path taking its $`i`$th east step before its $`j`$th north step passes southeast of that square center. The boundary moves east and south while the merge path moves east and north. Their unique crossing therefore lies southeast of the center when $`A_i`$ comes first. Thus any alphabetic binary search on the ordered exit edges uses legal comparisons.

Suppose an exit edge starts at $`(a,b)`$. Once it is known, merge the first $`a`$ keys of A with the first $`b`$ of B, emit the letter traversing the edge, then merge the remaining suffixes. If $`U`$ is a table of upper bounds on smaller rectangles, the continuation cost is at most

```math
 C_e=U(a,b)+U(m-a-1,n-b)
```

for an A edge. For a B edge the last term is $`U(m-a,n-b-1)`$. Given the crossing, every merge of these two smaller rectangles is possible independently.

**Optimizing the choice of cut.** For an exit edge of continuation cost $`C_e`$, put $`w_e=2^{C_e}`$. A total budget $`D`$ requires that the leaf for edge $`e`$ use at most $`D-C_e`$ comparisons. Equivalently, the ordered leaves must fit disjoint aligned binary blocks of lengths $`w_e`$ into $`[0,2^D)`$. A shorter codeword can be extended to the indicated length. Conversely the blocks give prefix codewords, and contracting unary nodes can only shorten the search. If the previous blocks end at $`p`$, the earliest possible end of the next block is

```math
 w_e\bigl(\lceil p/w_e\rceil+1\bigr).
```

This is increasing in $`p`$. Trace the boundary of the ideal in the dual grid from northwest to southeast, allowing east and south steps. A step crossing a primal grid edge adds the corresponding binary block. A step outside the rectangle adds nothing. Exclude the two extreme boundary paths, which represent the empty and full ideals. At each dual vertex keep the **least end** reached by any cut prefix. Monotonicity proves that this dynamic program minimizes the final end $`p_*`$ over all nontrivial cuts. Thus $`\lceil\log_2 p_*\rceil`$ comparisons suffice, with one update per dual edge. Filling the rectangle table in increasing dimensions allows the same construction in the continuation problems.

Starting with tape merge, the recurrence gives 59 comparisons at $`(19,44)`$. The moving-window upper bound there is 58. The cut calculation alone leaves the critical inequality undecided. At $`(2,5)`$ it gives five, which meets the leaf-count lower bound. For a fixed cut the coding problem is the classical alphabetic minimax tree problem. [Alphabetic Minimax Trees](https://doi.org/10.1137/0214039) · [Gagie](https://arxiv.org/abs/0810.5064)

The [verifier](separator.py) checks the dynamic result against every cut of every rectangle through four by four. For each cut it enumerates all merge words and checks every proposed threshold comparison against the actual exit edge. It also checks the information lower bound on the whole computed table. Run from this directory with Python 3.11 or later. [Expected output](separator.txt)

~~~sh
python3 -I -S -B separator.py | diff -u separator.txt -
~~~
