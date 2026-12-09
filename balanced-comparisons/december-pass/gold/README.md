# A sharp two-comparison bound at large incomparability degree

Research note, 9 December 2026. In a finite nonchain choose two comparisons in advance. Along each possible path let $`t_i`$ count the linear extensions left after $`i`$ answers. Define $`g(P)`$ as the minimum, over ordered choices of the two comparisons, of the worst value of $`(t_1+t_2)/t_0`$. A forced answer leaves the count unchanged. Peczarski’s conjecture is $`g(P)\le1`$. Write $`\pi(P)`$ for the largest number of elements incomparable with a single element. [Peczarski, pp. 106–107](https://cdm.ucalgary.ca/article/download/62349/46785/178291#page=2)

**Theorem.** The sharp asymptotic upper bound is

```math
\lim_{D\to\infty}\sup_{P:\,\pi(P)\ge D} g(P)=\frac67.
```

The example giving sharpness has width two. The upper bound applies to every sequence with width tending to infinity as well. The proof uses two posted theorems of Aires and of Aires–Kahn. It is independent of the proposed logarithmic rate and of the width-three certificates. [Aires, Theorem 2](https://arxiv.org/pdf/2609.30895v1#page=2) · [Aires–Kahn, Theorems 1.3 and 2.6](https://arxiv.org/pdf/2510.26134v1)

## Large width

Under the uniform order on four labels, asking about two disjoint pairs leaves one half and then one quarter of the possibilities. Under uniform insertion of a point into a fixed chain of six, compare it first with the third chain element and then with the fifth. The first answer isolates either three or four of the seven slots. The second leaves the three-slot branch intact and divides the four-slot branch in half. Both worst sums are six slots.

Aires's Theorem 2, with four labels in its first alternative and six chain elements in its second, supplies one of these two laws within total variation $`\tau`$ when the width is sufficiently large as a function of $`\tau>0`$. Each first-answer event and each joint-answer event changes by at most $`\tau`$, including answer patterns of zero ideal mass. Therefore $`g(P)\le6/7+2\tau`$. This handles all widths above a fixed threshold for the desired accuracy.

## Bounded width and a prescribed quantile

Fix a width bound $`w`$. For a point $`x`$ let $`q`$ be the largest atom of its rank in a uniform extension. For each other point $`y`$ put $`p_y=\Pr(y\prec x)`$. Include 0 and 1 in the list of these numbers. **Each gap between consecutive distinct entries is at most $`q^{1/w^2}`$.**

To see this, adjoin a universal minimum and maximum, which shifts the rank of $`x`$ by one and supplies actual entries 1 and 0. For a gap with endpoints $`l,h`$, let $`D`$ be the points other than $`x`$ with $`p_y\ge h`$ and $`U`$ those with $`p_y\le l`$. Monotonicity makes $`D`$ an ideal and $`U`$ a filter. Each maximum $`a`$ of $`D`$ and minimum $`b`$ of $`U`$ satisfies

```math
 \Pr(a\prec x\prec b)\ge p_a-p_b\ge h-l .
```

Both sets of extremal elements have at most $`w`$ members. Theorem 2.6 of Aires–Kahn gives probability at least $`(h-l)^{w^2}`$ that every point of $`D`$ precedes $`x`$ and every point of $`U`$ follows it. This fixes the rank of $`x`$ at $`|D|+1`$ in the augmented poset, proving the bound. In particular, an interior target at distance greater than $`q^{1/w^2}/2`$ from both endpoints can be approximated within $`q^{1/w^2}/2`$ by an actual comparison. The proof applies to any quantile.

Put $`a=q^{1/w^2}`$ and assume $`a\le1/8`$. Choose a comparison with $`x`$ whose answer has probability $`s`$ within $`a/2`$ of $`3/7`$. On this branch the sum of the first and second counts, divided by $`t_0`$, is at most $`2s\le6/7+a`$. The other branch has probability $`r=1-s`$. The law conditioned on this branch is uniform on the order obtained by adjoining the comparison. Its width is at most $`w`$, and each rank atom of the **same point** $`x`$ now has mass at most $`q/r`$. Apply the quantile bound to this poset with target $`1/2`$, and fix the resulting second comparison before observing either answer. On the branch of mass $`r`$ the cost is at most

```math
 r\left(\frac32+\frac12(q/r)^{1/w^2}\right)
 \le \frac67+\frac54 a .
```

Here $`r\le4/7+a/2`$, and $`r^{1-1/w^2}\le1`$. Thus both questions can use the same pivot in the bounded-width argument. In particular $`q^{1/w^2}\le 4/35`$ suffices for gold on a finite poset, since $`6/7+(5/4)(4/35)=1`$. By Aires–Kahn Theorem 1.3 and Corollary 2.4, as $`\pi(P)`$ tends to infinity some $`x`$ has largest rank atom tending to zero. For any fixed accuracy, use the large-width argument above its width threshold and this quantile estimate below it. This proves the upper bound with the quantifiers in the stated order.

## Sharpness

Let $`P`$ consist of a chain and an isolated point, with $`N`$ equiprobable insertion slots. Every informative comparison is a threshold on the slot. A fixed second threshold leaves one branch of the first threshold unsplit. If its mass is $`u`$, the two worst-path costs are bounded below by $`2u`$ and $`3(1-u)/2`$. Their maximum is at least $`6/7`$, the value at $`u=3/7`$. A forced question also satisfies this lower bound. If $`N=7k`$, use cuts after slots $`3k`$ and $`5k`$. They attain $`6/7`$ exactly and $`\pi(P)=7k-1`$ tends to infinity.

Allowing the second question to depend on the first answer gives a different sharp asymptotic value, $`3/4`$. Along the larger first branch and its larger child, the surviving counts sum to at least $`t_0/2+t_0/4`$. Conversely the [two-round near-half result](../../related/large-degree.md#consecutive-comparisons-on-every-branch) gives two conditional splits with larger side at most $`1/2+\varepsilon`$ throughout the tree when $`\pi(P)`$ is sufficiently large. The worst sum is then at most $`((1/2+\varepsilon)+(1/2+\varepsilon)^2)t_0`$.

There are also arbitrarily large connected orders of degree two for which the optimal ratio is exactly one, even with adaptive choice of the second comparison. [The Fibonacci path calculation](../balance/degree-two.md)

## A finite reduction for failures of gold

The [pivot-delay lemma in the width-three paper, Lemma 2.5](https://hexagonmath.org/pdf/2612.00793v1) also admits the following extension. It permits any number of predecessors outside a common lower ideal and any width.

Fix a linear extension as a reference order. Write $`S`$ for its initial segment before a pivot $`v`$, and let $`T`$ consist of points after $`v`$ that are incomparable with $`v`$. Write $`H`$ for the probability in a *random* uniform extension that $`v`$ beats all of $`T`$ and $`G_x`$ for the probability of that event together with $`x\prec v`$. Suppose $`S`$ is the disjoint union of an ideal $`B`$, a set $`J`$ of $`d`$ predecessors of $`v`$, and a nonempty set $`R`$ of points incomparable with $`v`$ and lying above every point of $`B`$. For $`x`$ maximal in $`R`$ put $`\beta_x=|R|\Pr_R(x\text{ last})`$. Then

```math
 \frac{G_x}{H}\le\frac{d+1}{\beta_x+d+1} .
```

Use the stopping rule and moment estimate of that lemma. Stop immediately before the first point outside $`S\cup\{v\}`$. Given the stopped set, all legal internal orders are uniform. The event of mass $`H`$ is exactly that the stopped set contains $`v`$. To contribute to $`G_x`$ it must also contain $`x`$, hence all of $`B`$ and $`J`$. Fix the initial word through the last point of $`B`$ (the empty word for empty $`B`$). If $`v`$ has already occurred there is zero contribution. Otherwise the remaining stopped set contains an ideal $`I`$ of $`R`$ with $`x\in I`$, the pivot, and a residual set of $`d'\le d`$ predecessors from $`J`$. Under the uniform order-polytope law on $`I`$, the moment estimate is $`\mathbb E T_x^k\ge\beta_x/(\beta_x+k)`$ for positive integers $`k`$. Its proof by deleting maxima uses only the dual of Fishburn's inequality and holds for every width.

Write $`u`$ for the pivot time and $`t`$ for the times of $`I`$. Scale the time of each residual predecessor by writing it as $`u z_j`$. The allowed $`z`$ range is the order polytope of these $`d'`$ predecessors, intersected with the constraints $`u z_j\le t_i`$ whenever $`j<i`$ in the poset. There can be no relation from $`I`$ to a predecessor of $`v`$. Thus the integrated joint density is proportional to $`u^{d'} f(u,t)`$, where $`f`$ is the volume of this intersection. It decreases in $`u`$ and increases in each $`t_i`$. For fixed $`t`$ the chance that $`u>t_x`$ is therefore at most $`1-t_x^{d'+1}`$. The marginal weight on $`t`$ is increasing, so by positive association on the order polytope its weighted mean of this decreasing upper bound is at most the ordinary mean. The moment bound gives $`(d'+1)/(\beta_x+d'+1)`$, which is increasing in $`d'`$. Averaging proves the inequality.

If gold fails, its strict majority tournament orders all points transitively. Use this reference order. Put $`p=\Pr(v\prec x)`$, $`s=1-p`$ and $`m=|\min T|`$. If $`m\ge1`$, the two-event criterion and common-pivot inequality from Sections 2.1–2.2 of the paper give

```math
 G_x>s\max(1/2,p/s)^m,\qquad H-G_x\le p .
```

For $`0<z=p/s<1`$, $`z/\max(1/2,z)^m\le 2^{m-1}`$. Hence $`G_x/H>1/(1+2^{m-1})`$. If $`m=0`$, then $`H=1`$ and $`G_x=s>1/2`$. Combining with the delay bound gives, with $`c_m=2^{\max(0,m-1)}`$,

```math
 \beta_x < c_m(d+1),\qquad |R| < |\max R|\, c_m(d+1).
```

The second conclusion sums the rates of the possible last elements of $`R`$. In width $`w\ge2`$, take the last minimal element in majority order after stripping any forced initial singleton summands. Every preceding point is incomparable with it. Take $`B=J=\varnothing`$, $`R=S`$. Both $`m`$ and $`|\max R|`$ are at most $`w-1`$. Thus a failure of gold in width $`w`$ has **fewer than $`(w-1)2^{w-2}`$ points before its last minimum**. In width four there are at most eleven. This bounds a search for the initial segment. The possible continuations still require a proof.

## Exact checks

Run `python3 -I -S -B check.py` from this directory. It compares the delay bound by exact extension counts for all natural labellings on seven points, including choices with $`d\ge2`$. It checks the quantile gap on every pivot for two through six points, and the sharp insertion examples by testing every ordered pair of cuts on two through 77 slots. [Recorded output](verified.txt)
