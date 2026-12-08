# Gold partitions from many incomparable points

**A deduction from results of Aires and Aires–Kahn · 8 December 2026**

Write $\pi(P)$ for the maximum number of points incomparable with one point of a finite poset. Write $\delta(P)$ for the largest smaller-side probability of any comparison in a uniform linear extension, taking it to be zero on a chain. Put $\varphi=(1+\sqrt5)/2$.

**Corollary.** There is an absolute integer $N$ such that every finite poset with $\pi(P)\ge N$ admits a gold partition, with both comparisons specified in advance. In particular every counterexample has bounded maximum degree in its incomparability graph.

The input is [Aires, Theorem 3](https://arxiv.org/pdf/2609.30895#page=2), which follows from his Kahn–Saks theorem and [Aires–Kahn, Theorem 1.7](https://arxiv.org/pdf/2510.26134#page=2). It gives $\delta(P)\to1/2$ as $\pi(P)\to\infty$. The [audit](aires-audit.md) reviews Aires's Theorem 1. Here the earlier implication in Theorem 1.7 is taken as an external result.

## How many incomparabilities can one answer remove?

Let $a,b$ be incomparable. Write $`Q=P+(a<b)`$, including transitive closure, $q=e(Q)/e(P)$ and $D=\pi(Q)$. Then

```math
\pi(P)\le 2D+(D+1)\frac{1-q}{q}.
\qquad \text{(1)}
```

In particular $q\ge1/2$ implies $\pi(P)\le3D+1$.

**Proof.** Let $U$ consist of the points $z\ge_P b$ incomparable with $a$ in $P$, including $b$. In every extension of $Q$, all of $U$ follow $a$, with $b$ first among them.

Fix a strict successor $y$ of $a$ in $P$. Each $z\in U$ following $y$ in the extension is incomparable with $y$ in $Q$. Indeed $`y<_P z`$ would give $`a<_P z`$, and no new relation can start at $y$ since all new relations start weakly below $a$ in $P$. The reverse relation contradicts the order being considered. Consequently at most $D$ points of $U$ follow $y$. In particular at least $|U|-D$ points of $U$ occur before the first original strict successor of $a$. If there is no such successor all of $U$ qualify.

Group extensions by the word left after deleting $a$. For each word arising from $Q$, the number of slots producing an extension of $Q$ is at most $D+1$, since the possible ranks of $a$ in $Q$ span at most that many positions. There are at least $\max(0,|U|-D)$ different slots producing an extension of $P$ with $b$ before $a$. Starting from any valid placement in $Q$, move $a$ immediately after each qualifying member of $U$ in turn. This crosses no original successor and leaves all original predecessors before $a$. Different slots and different deletion words produce different extensions. Summing gives

```math
\frac{1-q}{q}\ge \frac{\max(0,|U|-D)}{D+1}.
```

The same estimate holds by duality for $`V=\{z\le_P a:z\parallel_P b\}`$. All new relations have the form $x\le_P a,\ b\le_P z$ with $x\parallel_P z$. In such a relation $z\in U$ and $x\in V$, by transitivity and $a\parallel_P b$. No point belongs to both sides. Each point therefore loses at most $\max(|U|,|V|)$ incomparable partners. Adding its at most $D$ surviving partners proves (1). $\square$

## Choosing the two comparisons

Choose $M\ge1$ so that $\pi(P)\ge M$ implies $\delta(P)\ge1/\varphi^2$. Take $N=3M-1$. For $\pi(P)\ge N$ choose a most balanced comparison and name its more likely answer $`a<b`$ (break a tie either way). Then $1/2\le q\le1/\varphi$. By (1), $3D+1\ge3M-1$, whence the integer $D$ is at least $M$. Choose a most balanced comparison of $Q$ as the second comparison **before seeing either answer**.

On the larger side the uniform conditional law is the uniform law on extensions of $Q$. Thus

```math
\frac{t_1+t_2}{t_0}\le q(1+1/\varphi)\le 1/\varphi+1/\varphi^2=1.
```

On the smaller side even a forced second answer gives $(t_1+t_2)/t_0\le2(1-q)\le1$. This is a gold partition. $\square$

The same proof with $1/\varphi^2$ replaced by $1/2-\varepsilon$ yields an upper bound $(1/2+\varepsilon)+(1/2+\varepsilon)^2$ on the larger branch. On the smaller branch the allowed sum may still be as high as one.

## Width alone

There is a shorter version using just [Aires, Theorem 1](https://arxiv.org/abs/2609.30895). An antichain in $P$ splits into its points weakly below $a$ and its remaining points. Each part stays an antichain in $Q$, by the form of the new relations. Hence $w(Q)\ge\lceil w(P)/2\rceil$. If width $W$ suffices to ensure $\delta\ge1/\varphi^2$, width $2W-1$ suffices for gold.

These arguments yield existence thresholds. They give no small numerical value of $M$ or $W$. Even bounded incomparability degree permits arbitrarily many points. The reduction alone does not settle the general conjecture.

## Consecutive comparisons on every branch

Fix a positive integer $r$ and $`0<\varepsilon\le1/10`$. Choose $M_\varepsilon\ge1$ so that $\pi(P)\ge M_\varepsilon$ implies $\delta(P)\ge1/2-\varepsilon$. If

```math
\pi(P)\ge 4^{r-1}M_\varepsilon,
```

there is an adaptive comparison tree of depth $r$ with both conditional probabilities at every node in $`[1/2-\varepsilon,1/2+\varepsilon]`$. Indeed, use a most balanced comparison. For either answer $q\ge2/5$, so (1) gives $\pi(P)\le(7D+3)/2$. If $\pi(P)\ge4m$ for an integer $m\ge1$, then $D\ge m$, since $D\le m-1$ would give $`\pi(P)\le(7m-4)/2<4m`$. Induct on the remaining depth. In particular every leaf has mass between $(1/2-\varepsilon)^r$ and $(1/2+\varepsilon)^r$. This statement allows different future comparisons on the two branches, while gold uses a common second comparison.

For a shorter proof of gold alone, apply the [general balance bound](https://arxiv.org/pdf/2609.30888#page=2) $c=(5-\sqrt5)/10$ on the larger side, provided that side is a nonchain. It suffices that the initial minority probability be at least $`(1-c)/(2-c)<1/2`$, which follows for sufficiently large $\pi(P)$ from Aires's Theorem 3. A chain on the larger side means both sides have one extension and the conclusion is automatic. The deletion bound (1) is useful for the stronger consecutive-comparison statement.

**Finite check.** Run `python3 -I -S -B check_degree.py` in this directory. [The script](check_degree.py) enumerates all naturally labelled orders on two through seven points by successively adjoining a maximum over an ideal. It computes comparison probabilities by exact prefix counts, takes the transitive closure after each orientation, and checks (1) by integer multiplication. There were 2,422,412 oriented tests, including 2,336,072 on seven points. This check supplements the counting proof.

## How many rounds can grow with the poset?

Here is a quantitative consequence **conditional on the proposed** [multiscale bound](multiscale.md) and [sixth-power range estimate](range.md). Put $n=\pi(P)$ and let $n$ tend to infinity. For the first $\lfloor\frac12\log_4 n\rfloor$ rounds, always ask a most balanced comparison in the current poset. Uniformly over every answer history, each conditional outcome probability is

```math
\frac12+O((\log n)^{-1/7}).
```

Indeed, whenever the current maximum incomparability degree is at least $\sqrt n$, the proposed rate gives this estimate and hence both probabilities are at least $2/5$ for large $n$. By (1) the new degree is at least $`(2\pi_{\mathrm{old}}-3)/7\ge\pi_{\mathrm{old}}/4`$ once the old degree is at least 12. Induction gives the stated horizon.

Two different senses of closeness are useful for sorting.

* For $r=o((\log n)^{1/7})$ every answer string of length $r$ has probability $(1+o(1))2^{-r}$. Multiply the conditional probabilities, with the relative error bounded by $\exp(O(r(\log n)^{-1/7}))-1$.
* For $r=o((\log n)^{2/7})$ the entire law of the answer string converges in total variation to $r$ independent fair bits. The relative entropy of a Bernoulli variable of bias $u$ against a fair bit is at most $4u^2$ by $\log(1+x)\le x$. The relative entropy chain rule gives a sum of at most $O(r(\log n)^{-2/7})$. Pinsker's inequality gives the conclusion.

These are comparison-count statements. Computing a most balanced pair is a separate algorithmic problem.
