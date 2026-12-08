# A proposed logarithmic rate for Kahn–Saks and a broader structural dichotomy

**Research draft · 8 December 2026 · For independent review**

This note builds on [Max Aires, *Proof of the Kahn Saks Conjecture*, v1](https://arxiv.org/pdf/2609.30895v1). All numbered references to lemmas, stages and equations without a named author refer to that paper. The [audit](aires-audit.md) reviews the original proof separately. This note uses its geometric estimates and parts of its proof of Theorem 14. The quantitative argument below replaces several steps.

Let $P$ be finite, $w$ its width, $f$ a uniform linear extension written as a rank function, and $\delta(P)$ the largest smaller-side probability of any pair. Write $\sigma=\max_x\mathrm{sd} f(x)$ and $`\pi=\max_x|\{y:y\parallel x\}|`$.

The [multiscale refinement](multiscale.md) removes the numerator in (A) by changing the construction in §§4–5. The proof here gives a simpler intermediate estimate.

**Proposed rate.** With $U=\max(w,\sigma)$ tending to infinity,

```math
\frac12-\delta(P)
=O\left(\frac{(\log\log U)^{2/7}}{(\log U)^{1/7}}\right).
\qquad \text{(A)}
```

The [range argument](range.md) proposes $\pi\le C(1+\sigma)^6$. With that additional result, (A) holds with $U=\pi$ as well.

Aires's remark (49) gives an inverse fourth root of the fifth iterated logarithm of width. Our argument gives a single logarithm in the denominator. It does not furnish a practical numerical threshold. The proof of (A) below is a proposed improvement, distinct from the conclusions of the audited paper.

**Structural extension.** For every fixed $k\ge2,t\ge1$ and $`\varepsilon>0`$, sufficiently large $\pi$ forces either a $k$-set with order law within total variation $\varepsilon$ of uniform, or a $(t+1)$-set with law within $\varepsilon$ of a uniform insertion into a fixed order of $t$ points. This extends the hypothesis in Theorem 2 in the same direction as Theorem 3 extends Theorem 1. It does not specify in advance the vertex to be inserted.

## 1. The scale already controls rank fluctuations

Let $Z_x$ be the time coordinate of $x$ in a uniform order-polytope sample, scaled by $|P|+1$. Put $h_x=\mathbb E Z_x=\mathbb E f(x)$, $\Delta(x,y)=|h_x-h_y|$, $d(x,y)=\mathrm{sd}(Z_x-Z_y)$, and $\ell=\Delta+d$. Let $G$ be the largest consecutive height gap including the two endpoints $0,|P|+1$. Set

```math
R=\max\big(\{1\}\cup\{d(x,y):\Delta(x,y)\le d(x,y)\}\big),\qquad M=\max(G,R).
```

Adjoin a universal minimum and maximum at the outset. Rank standard deviations, width, incomparability degrees and order laws on old vertices are unchanged. From the proof of Theorem 2, $`w\le2\sqrt3\,M`$. In fact

```math
\sigma\le C M. \qquad \text{(B)}
```

To see this, fix $x$ and sort the vertices by height, breaking ties deterministically. The difference between the actual rank of $x$ and its fixed position is a signed sum of inversion indicators involving $x$. For $j\ge0$ there are at most $18M$ points with $`jM\le\Delta(x,y)<(j+1)M`$ by Lemma 12. The same lemma gives $d^2\le4M(\Delta+M)$. Hence for $j\ge1$ an inversion requires a deviation of at least $c\sqrt j$ standard deviations. The log-concave tail estimate (4) bounds its probability by $C e^{-c\sqrt j}$. The triangle inequality in $L^2$ bounds the norm of the signed sum by $`CM(1+\sum_{j\ge1} e^{-c\sqrt j/2})`$. Standard deviation is at most this norm. This proves (B).

By [Aires and Kahn, Theorem 1.3](https://arxiv.org/pdf/2510.26134#page=2), $\pi\to\infty$ forces $\sigma\to\infty$, so $M\to\infty$. Take a tolerance $`\gamma<\min(\varepsilon,1/2,1/(t+1))`$. If $`G=M>1`$, the gap is internal, and Lemma 13 with $\theta=1$ gives a $k$-set with each order probability at least $1/k!-\gamma/k!$. Its total deficit from uniform is at most $\gamma$. If $`G<M`$, Theorem 14 gives one of the two required laws. A padded point in the selected set would force a deterministic comparison, costing at least $1/2$ in the uniform case or $1/(t+1)$ for a comparison with the insertor. This proves the structural extension independently of the quantitative argument.

Two consequences follow. In width at most $b$, use $k=b+1$ and error below $1/2$ to force the insertion alternative alone. Also, any prescribed distribution on a fixed finite list of insertion slots can replace the uniform slot law in the dichotomy. Approximate the desired probabilities by positive integer multiples of $1/n$ summing to one, use $n$ uniform slots, then retain just the leaves at the desired cumulative cut positions. Restricting orders cannot increase total variation. Allocate half the tolerance to rounding and half to the input theorem.

## 2. A quantitative packing bound for pairs

For (A) assume $`\delta(P)<1/2-\varepsilon`$ with $X=1/\varepsilon$ sufficiently large. All constant rescalings of $\varepsilon$ below are harmless. Define

```math
b_*=X^2,\qquad r=X^2\log X .
```

The doubling constant $N\ge2$ for $\ell$ can be taken with $`\log N=O(b_*)`$. In the proof of Lemma 9, take a separated packing in a ball and partition into the constant number of height bins used there. Within one bin the normalized variables $V_i$ have $\mathbb E V_i^2\le1$ and $\Pr(|V_i-V_j|\le h)\le C h$ for distinct indices. All pair comparisons have bias greater than $\varepsilon$ from $1/2$.

Partition the real line into bins $`[j a,(j+1)a)`$ of length $a=\varepsilon/(2C)$, increasing $C$ if necessary. Binning changes the expected signed comparison by at most $\varepsilon$ since ties have probability at most $C a$. We bound the information in a bin using an extra random choice at the leaves of a binary tree.

Orient the tournament by the original majorities. In any subtournament of size $n\ge8$, fewer than $n/4+1$ vertices have outdegree less than $n/8$, by counting edges inside that set. The same holds for indegree. Thus there is a pivot whose two sides each have size at least $n/8$. Split at such a pivot at each node, omitting the pivot and retaining the corresponding side. Put $m_0=\lceil1/a\rceil$. If $n\ge m_0$ we can take $m=\lfloor\log_8(n/m_0)\rfloor$ full levels with at least $m_0$ survivors at every leaf. Smaller $n$ already satisfies the desired bound.

Let $B_1,\ldots,B_m$ be independent fair bits specifying a leaf. Choose an index uniformly among its survivors. All these choices are independent of the random configuration $\omega$ of the binned variables. Let $Z$ be the bin number of the selected index. Given $\omega$, $Z$ and the earlier bits, predict the next bit by comparing $Z$ to the bin of the pivot at the current node, tossing a fair coin for a tie. For each fixed path and chosen survivor the expected signed advantage after binning is at least $\varepsilon$, so the error probability is at most $(1-\varepsilon)/2$, also averaged over paths and survivors.

By the chain rule for mutual information, with natural logarithms and binary entropy $h_2$,

```math
I(B;Z\mid\omega)
=\sum_{j=1}^m I(B_j;Z\mid\omega,B_{ < j})
\ge m\left(\log2-h_2((1-\varepsilon)/2)\right)
\ge m\varepsilon^2/2.
```

Indeed the conditional entropy of a bit is at most the entropy of the prediction error, since the observed data and the error determine the bit. Independent tie randomness can be included in the observed data. The last inequality follows from $h_2''(p)\le-4$.

For the upper bound, $H(Z)\le\log(1/a)+O(1)$. Compare its law with the probability mass proportional to $a/(1+a^2 j^2)$ on the integers. The normalizer is bounded, $\mathbb E a^2 Z^2=O(1)$, and entropy is at most cross-entropy. Fix a path. Given $\omega$, the collision probability of two independent uniform survivors landing in the same bin is the sum of squared bin frequencies. Averaged over $\omega$ it is at most $1/m_0+C a$, by separating the chance of picking the same index and using the small-ball bound for distinct indices. The entropy of a discrete law is at least minus the logarithm of its collision probability by Jensen's inequality. Applying Jensen once more over configurations gives $H(Z\mid\omega,B)\ge\log(1/a)-O(1)$. Therefore

```math
I(B;Z\mid\omega)\le H(Z)-H(Z\mid\omega,B)=O(1).
```

Thus $\log n=O(X^2)$. Combining the constant number of height bins and taking a maximal separated packing gives the asserted doubling bound.

If $M=G$ is large, the localization argument preceding (30) in Lemma 13 gives an antichain of size at least $M/4$ and $\ell$-diameter $O(M\log^2 M)$, with absolute constants for $\theta=1$. At least half of it is separated by a constant times $M$ as in Lemma 11. Doubling gives $M/8\le N^{O(1+\log\log M)}$. Thus $`\log M=O(b_*\log(2+b_*))`$, already sufficient. We may take $`M=R>G`$.

## 3. The cost of moving the mean coordinates

Apply the chain padding at the start of §7 of Aires. It cannot decrease $R$ and preserves the absence of a balanced pair. Use his notation for the padded scale $R$, anchor $x$, companion $y$, means $b_z=(h_z-h_x)/R$ and centered fluctuations $W_z=(Z_z-Z_x)/R-b_z$. In particular $W_x=0$, $|b_y|\le1$, $`\|W_y\|_2=1`$. Write $`d_0(z,p)=\|W_z-W_p\|_2`$ and $\ell_0=|b_z-b_p|+d_0(z,p)$ with arguments understood. All sums below are divided by $R$, so a unit interval has mass about one.

For $0\le g\le2$ with $\mathbb Eg=1$, write $`u_g(z)=\mathbb E[g W_z]`$. We will use the following cost estimate for (39) and (45). For $T\ge2$ and $`0<\zeta<1/2`$ it suffices that

```math
\log R\ \ge\ C\log N\ \log(2+T+1/\zeta) \qquad \text{(C)}
```

to have both $|u_g(z)|\le3$ for $|b_z|\le T$ and

```math
\left|R^{-1}\#\{z:b_z+u_g(z)\in I\}-|I|\right|\le\zeta
\quad (I\subset[-T,T])
```

for every admissible $g$. Here and below a sufficiently large absolute constant is understood on a sufficient lower bound.

**Verification of (C).** The essential change is the failure probability in (35). Conditional on the extension, the one-sided count at a grid endpoint $0\le u\le T$ is a binomial of mean $nuR/(n+1)$ truncated at a level at least $R^2/4$, by Stage 1. Once $R\ge C(T+1)/\zeta$ the mean differs from $uR$ by less than $\zeta R/64$ and the upper end of the acceptable binomial interval is below the truncation. Bernstein's binomial tail bound and a grid of mesh $\zeta/64$ on both sides give failure probability at most

```math
C(1+T/\zeta)\exp(-c\zeta^2R/(T+1)).
```

As in (35), include the anchor and sandwich arbitrary intervals by grid intervals. Thus it suffices to take $R$ polynomial in $2+T+1/\zeta$ times $1+\log(1/q)$ for failure probability $q$.

For clarity put $Y=2+T+1/\zeta$. In Stage 3 the radius in the proof of (39) has reciprocal polynomial in $Y$. The exceptional mass parameter in (42), the truncation height and the reciprocal net resolution likewise cost at most a fixed power of $Y$ (for the exceptional mass this refers to its reciprocal). By doubling the net has $K_1\le N^{O(\log Y)}$ representatives. Rounding each representative in the fourth-moment argument gives $K\le (Y K_1)^{C K_1}$ possible centers. The log-concave small-ball argument of (42) gives a probability $\tau\ge Y^{-C}/K$ around each weighted mean. The preceding binomial estimate with $q=\tau/2$ costs at most $Y^C(1+\log K)$ in $R$, so its logarithm is $O(\log N\log Y)$. Each $g$ can use a different realization. There is no union bound over the set of weights. The displacement estimate and sandwich in Stage 3 now give (39). Stage 4 obtains (45) using a window $T+3$ with reciprocal accuracy $O(1+T)$, covered by enlarging the constant in (C).

One useful consequence is

```math
\|W_z\|_2\le C_0\quad (|b_z|\le T). \qquad \text{(D)}
```

Indeed take $g=1+(\mathrm{sgn}W_z-\mathbb E\mathrm{sgn}W_z)/2$. Then $u_g(z)=\mathbb E|W_z|/2$. The first absolute moment of a centered log-concave variable dominates an absolute multiple of its standard deviation by the fourth moment bound in Stage 2.

## 4. Detecting a copy by one bounded polynomial

Fix $H=4$ and a small $\eta=c\varepsilon$ with absolute $`c>0`$ to be chosen at the end. Write $s=\eta/4$. We will find a point $p$ with $|b_p|\le s/4$ and show that for each $|h|\le H$ there is a point $z$ satisfying

```math
|b_z-h|\le s,\qquad d_0(z,p)<\eta. \qquad \text{(E)}
```

All applications of (C) below fit a single window and tolerance with $\log(2+T+1/\zeta)=O(Xr^2)$. In particular the construction can use (D) on that entire window. Its size will be specified independently of the particular vertices.

Cover $|b_z|\le H+1$ in $\ell_0$ at radius $X^{-6}$ by a net of its own points. This set lies in a ball of absolute radius about $x$ by the distance bound in Stage 1. Doubling allows at most $Q=\lceil\exp(C_1 r)\rceil$ representatives for a sufficiently large absolute $C_1$. Partition the points with $|b_z|\le s/4$ by a nearest representative. By (C) with $g=1$, this interval has normalized mass at least $s/4$. A largest part has mass at least $\alpha=s/(4Q)$. Choose $p$ in it. Points of this part have $d_0(z,p)\le2X^{-6}$.

Work in the real $L^2$ space spanned by the $W_z$. Every centered unit vector $e$ in that span gives an admissible weight $g$ with

```math
u_g(z)=a_0\langle e,W_z\rangle\quad\text{for every }z, \qquad \text{(F)}
```

where $`a_0>0`$ is absolute. Indeed the orthogonal projections onto this span of the set $`\{g-1:0\le g\le2,\ \mathbb Eg=1\}`$ form a compact convex set, by weak compactness in $L^2$ and finite dimension of the span. Its support in direction $e$ is at least $\mathbb E|e|/2$ using the centered sign. Every such $e$ is a linear function of the joint log-concave vector, so the same fourth moment estimate as in (D) bounds this below by $a_0$. Separation gives containment of the ball of radius $a_0$, proving (F).

Let $\Pi$ project onto the span of the net's fluctuations and $W_p$, of dimension at most $Q+1$. Applying (F) to an orthonormal basis gives coordinates $u_i$ with

```math
D_z=\|\Pi(W_z-W_p)\|_2^2
=a_0^{-2}\sum_i (u_i(z)-u_i(p))^2.
```

In the target window, $\sqrt{D_z}\ge d_0(z,p)-X^{-6}$ by the net. On the entire larger window of (D), $0\le D_z\le B$ for an absolute $`B>4C_0^2+1`$.

Take $a=\eta^2/2$ and use the Chebyshev polynomial $T_m$ of the first kind. Define

```math
P_z=\left[
\frac{T_m((B+a-2D_z)/(B-a))}
     {T_m((B+a)/(B-a))}
\right]^2,\qquad m=\lceil C_2 Xr\rceil,\quad d=4m .
```

Here $C_2$ is a sufficiently large constant. On $`[0,B]`$ this polynomial of $D_z$ lies in $`[0,1]`$. For $D_z\ge a$ the numerator before squaring has magnitude at most one. The denominator is at least $\tfrac12\exp(c_1 m\eta)$ by $T_m(\cosh u)=\cosh(mu)$. Thus the far points in the target window, where $d_0(z,p)\ge\eta$, have $P_z\le\alpha/100$ for suitable $C_2$. On the selected part $P_z\ge1/2$ for large $X$. Indeed its value is one at $D_z=0$, its derivative in $D_z$ is at most $C m^2$ on $`[0,B]`$ by the polynomial Markov inequality, and $D_z\le4X^{-12}$.

As a polynomial in the raw $u_i(z)$, $P_z$ has degree at most $d$ and sum of absolute coefficients at most $\exp(C_3 d r)$. To see this, $D_z$ has coefficient sum $O(Q+1)$ by (C). The Chebyshev recurrence bounds the coefficient sum after substitution by $(C(Q+1))^m$ before squaring. The denominator is at least one. This bound will apply to the differential tests below. The bounded value $0\le P_z\le1$ is crucial for the separate correction at distant heights.

## 5. Transporting polynomial weights in a single step

The aim is to compare the weighted counts near zero and near $h$. The proof uses a smooth bump and a correction with vanishing moments. This avoids the recursive loss of precision in Stage 5.

Choose a continuous function $\psi$ between zero and one, supported in $`[-s,s]`$, identically one on $`[-s/4,s/4]`$, with $`\|\psi^{(d)}\|_\infty\le(Cd/s)^d`$. For example take a continuous piecewise linear plateau equal to one for $|u|\le s/2$, zero for $|u|\ge3s/4$, and convolve with $d$ uniform probability densities on $`[-s/(4d),s/(4d)]`$. Differentiating a distinct box at each step gives the bound.

**Moment correction.** Take interpolation nodes $j=-d,\ldots,d$ and their cardinal polynomials $L_j$. For $A\ge 2H$ put $c_j=L_j(h/A)-L_j(0)$. For $|\theta|\le1/2$,

```math
L_0(\theta)=\prod_{i=1}^d(1-\theta^2/i^2),\qquad
|L_j(\theta)|=|L_0(\theta)|\,
\frac{|\theta|}{|\theta-j|}\frac{(d!)^2}{(d-j)!(d+j)!}\quad(j\ne0).
```

Thus $\sum_j|c_j|\le C H\log(2d)/A$. Choose $A$ so this is at most $\alpha/100$ with $\log A=O(r)$. The function

```math
f_h(u)=\psi(u-h)-\psi(u)-\sum_{j=-d}^d c_j\psi(u-Aj)
```

annihilates every polynomial of degree at most $2d$ under integration. Indeed integrating a translated bump against any such polynomial gives a polynomial of the same or smaller degree in the translation, and interpolation reproduces its value at $h/A$ and zero. Put $L=Ad+H+3$. We have $\log L=O(r)$, support in $`[-L,L]`$, $`\|f_h\|_1\le C`$ and $`\|f_h^{(d)}\|_\infty\le(Cd/s)^d`$.

**Test a monomial.** For $1\le k\le d$, let $F_k$ be the $k$-fold primitive of $f_h$ from $-\infty$. It is supported in $`[-L,L]`$ because the first $k$ moments vanish. Its total variation is at most $C(2L)^k$ by integrating on that window. Let $v_1,\ldots,v_k$ be any of the raw coordinates $u_i$, allowing repetitions. Write $\langle a\rangle=R^{-1}\sum_z a(z)$ only in this section. We claim that for arbitrarily large fixed $C_4$ one can obtain

```math
\left|\left\langle f_h(b_z)\prod_{i=1}^k v_i(z)\right\rangle\right|
\le \exp(-C_4 d r). \qquad \text{(G)}
```

Use (C) with $T=100(L+2)$ and $\zeta=\exp(-C_6 d r)$ and let $\tau=\exp(-C_5 r)$, with $C_5$ large relative to $C_4$, then $C_6$ large relative to $C_5$. These choices satisfy $d^2\tau\le1$. For $j=1,\ldots,d$ take the $k$-fold forward difference with increments $j\tau v_i(z)$ at $b_z$, divided by $(j\tau)^k$. Call the result $B_j(z)$. Each of its $2^k$ translated evaluations is at $b_z+u_g(z)$ for an admissible $g$, because the coefficients of the chosen coordinates are nonnegative with sum at most $kj\tau\le1$. The remaining weight goes to the constant one. The normalized sum of each translated $F_k$ differs from its Lebesgue integral by at most $`\zeta\,\mathrm{Var}_{\mathrm{total}}(F_k)`$ by integration against interval discrepancies. The common integral cancels. Hence

```math
|\langle B_j\rangle|\le C \zeta (4L/\tau)^k.
```

For a fixed point the fundamental theorem of calculus gives

```math
B_j(z)=\left(\prod_i v_i(z)\right)
\int_{[0,1]^k}f_h\left(b_z+j\tau\sum_i t_i v_i(z)\right)\,dt .
```

Use the same expression at $j=0$. The combination $`\sum_{j=1}^d(-1)^{j-1}\binom dj B_j`$ differs from $B_0$ by a $d$-th forward difference inside the integral. For $|b_z|\le T$ its error is at most $3^k(3k\tau)^d(Cd/s)^d$ by (C). For $`|b_z|>T`$ all terms vanish, since each displacement has magnitude at most $2\sqrt{1+|b_z|}$ by Stage 2 and cannot reach $`[-L,L]`$. The mass inside the window is at most $2T+1$. It follows that

```math
|\langle B_0\rangle|
\le C2^d\zeta(4L/\tau)^k
+(2T+1)3^k(3k\tau)^d(Cd/s)^d .
```

This proves (G), since $\log L=O(r)$ and $\log(d/s)=O(\log X)$. The constant monomial is controlled directly by (C), the vanishing integral and the bounded variation of $f_h$ (convolution does not increase the variation of the original plateau).

**Recombine before charging the correction.** Take $`C_4>C_3+2`$. Summing (G) with the actual coefficients shows $|\langle P_z f_h(b_z)\rangle|\le\alpha/100$ for large $X$. Each translated bump in the correction has weighted mass at most $2s+\zeta\le1$ because $0\le P_z\le1$ throughout its support. Consequently

```math
|\langle P_z\psi(b_z-h)\rangle-\langle P_z\psi(b_z)\rangle|
\le \alpha/50.
```

The second mass is at least $\alpha/2$ by construction. If no copy as in (E) exists, the first mass is at most $(2s+\zeta)\alpha/100$. This contradiction proves (E). All parameter choices can use the upper bound $Q$ and lower bound $\alpha$ fixed in §4. None depends on the actual number of representatives or the location of a particular $p$.

## 6. From a copy to a comparison

Choose $v$ from $x,y$ with $`\|W_v-W_p\|_2\ge1/2`$. The variable $V=b_v+W_v-W_p$ has mean of magnitude at most one and standard deviation between $1/2$ and $1+s$. Its median $h$ belongs to $`[-4,4]`$ by Chebyshev. Use (E) at that height. The copy $z$ is distinct from $v$. The order of $v,z$ compares $V$ with $b_z+W_z-W_p$.

We need error linear in $\eta$ even though the threshold and the compared variable are dependent. Write $Y=(W_z-W_p)/\eta$. This centered variable has standard deviation at most one. For a small absolute $`c_0>0`$, (4) bounds $\mathbb E e^{\pm2c_0 Y}$ by an absolute constant. Under either tilt with density proportional to $e^{\pm c_0Y}$, the marginal of $V$ remains log-concave. Its variance is bounded below by a positive constant. Indeed for every real $a$,

```math
\mathbb E[(V-a)^2e^{\pm c_0Y}]
\ge\frac{(\mathbb E|V-a|)^2}{\mathbb E e^{\mp c_0Y}}\ge c_2>0.
```

The last inequality uses the bounded original density of $V$ by (3), which rules out arbitrarily small mean distance to any point. The normalizing factor for either tilt is bounded. Thus (3) bounds both tilted densities by absolute constants. For any interval $I$ and $j\ge0$ this gives

```math
\Pr(V\in I,\ |Y|\ge j)\le C |I|e^{-c_0 j}.
```

On $`j\le|Y|<j+1`$ a changed comparison with the median requires $|V-h|\le(j+2)\eta$. Summing the last bound shows that the actual comparison has bias at most $C\eta$. Taking the constant in $\eta=c\varepsilon$ small enough contradicts the assumed absence of a pair with bias at most $\varepsilon$. Since all added points are universally comparable, this pair is original.

## 7. Parameter count

All constants can be fixed in this order. Choose the absolute constant in $\eta$ from §6, the covering bound $C_1$ from §2, the degree constant $C_2$ from the required suppression in §4, and finally the accuracy constants $C_4,C_5,C_6$ of §5. The values of $Q,\alpha,d,A,L,T,\zeta$ can be fixed from $X$ alone. No optimization over a poset is needed in choosing the threshold.

The result of §§4–5 is that $\log T=O(r)$, $d=O(Xr)$ and $\log(1/\zeta)=O(dr)$. Thus the sufficient lower bound on $\log R$ in (C) is $`O(b_* Xr^2)`$. The large-gap case in §2 costs less. Since $\max(w,\sigma)\le CM$ before the final padding, a sufficient condition for a pair of bias at most $\varepsilon$ is

```math
\log U\ge C X^7\log^2 X .
```

Taking $X$ a sufficiently small constant times $(\log U/(\log\log U)^2)^{1/7}$ proves (A).

**Scope of verification.** The proof is analytic. It relies on the indicated portions of Aires's argument, in particular the localization estimate and the weighted small-ball construction. No numerical experiment could establish these asymptotic estimates. The most useful checks for an independent reader are the entropy bound, the dependence of (C) on the failure probability, and the order of summation in (G). The correction is charged only after the monomials have been recombined.
