# Audit of Max Aires’s proof of the Kahn–Saks conjecture

**Verdict.** I found no gap that invalidates the large-width conclusion in Theorem 1. My confidence rests on the derivations below and the external inputs identified explicitly. This is a mathematical review of [arXiv:2609.30895v1](https://arxiv.org/pdf/2609.30895v1), dated 25 September 2026. I concentrated on the proof of Theorem 1, including the stronger Theorem 2 on which it relies. The separate tuple estimates and constructions of Sections 4–5 and the separate Theorem 3 fall outside that dependency chain.

**Statement.** For a uniform linear extension let $\delta(P)$ be the maximum, over pairs, of the smaller orientation probability. For every fixed $`\varepsilon>0`$, sufficiently large width forces $\delta(P)\ge 1/2-\varepsilon$, uniformly in the number of points. Theorem 2 with $k=2,t=1$ suffices because both target laws on two points are the fair coin.

The [proposed quantitative extensions](aires-extensions.md) are separate from this review. The original rate is checked in the appendix below.

**Issues worth clarifying.**

* In Section 3 the cited finite-alphabet theorem has an inconsistent alphabet symbol in the earlier preprint. Its proof uses the required alphabet. A direct argument appears below.
* Page 16 refers to Stage 3 for the construction of copies. Stage 5 completes that construction using the interval counts established in Stage 3.
* On page 22 the number of representatives can depend on the poset. A maximum over finitely many possible counts gives a threshold uniform in the poset.
* On page 24 the last step must transfer the selected tuple from the padded order back to the original. A deterministic pair would cost at least $1/(t+1)$ in total variation, so the transfer is valid.
* The paper states the five-logarithm rate (49) without a derivation. The optional calculation at the end of this audit supplies one for Theorem 1.

## Sections 2–3. Inputs to the width argument

**Coordinates and fibers, pages 4–5.** In each simplex of the order polytope the coordinates are sorted independent uniforms assigned according to a linear extension. The simplex volumes coincide. Therefore conditional on rank $i$, the expected scaled coordinate is $i$ and the spacings have the Dirichlet law used later. Conditioning instead on all coordinates except $x$ leaves a uniform interval of length $L=R_x-Q_x$, with expected length $2c_x$. Total variance and Jensen give $\mathrm{Var}(F(x)-F(y))\ge (2c_x)^2/12$ for $y\ne x$. Symmetry yields (5). For the fourth-moment bound, integrating $4t^3 e^{1-t}$ over the positive half-line gives $24e$, as required. The argument needs only the density and tail bounds for nondegenerate one-dimensional marginals, with constant random variables handled directly.

**Antichain budget (6).** I verified the normalization against [Aires and Kahn, Theorem 5.4](https://arxiv.org/pdf/2509.11549#page=12). Here is a geometric derivation. Write $K$ for the chain polytope and $`K_{-x}`$ for the facet $z_x=0$. The map $`z_x=F(x)-\max_{y<x}F(y)`$, with maximum zero for a minimal point, has inverse given by maximizing sums over chains ending at $x$. It maps the uniform law to the uniform law on $K$ by its piecewise triangular Jacobian of absolute value one. Hence $\mathbb E z_x=c_x$. The marginal density is bounded by $`|K_{-x}|/|K|`$ since increasing a coordinate shrinks its sections. The least possible mean of a nonnegative variable with density bounded by $D$ is $1/(2D)$, by integrating the bound $`\Pr(Z>u)\ge 1-Du`$ up to $1/D$.

For an antichain $A$ the indicator vector $\mathbf1_A$ belongs to $K$. The pyramids from this point to the coordinate facets indexed by $A$ have disjoint interiors. Indeed the ray from the apex hits the first zero coordinate at a unique facet except on ties. Each pyramid has volume $`|K_{-x}|/n`$. Thus $`\sum_{x\in A}|K_{-x}|\le n|K|`$, and Cauchy–Schwarz gives $`\sum_{x\in A}c_x\ge |A|^2/(2n)`$.

**Selection, pages 5–6.** Theorem 8 bins the variables after truncating at $T$. For each selected tuple the union bound costs $kA/T^2+\binom{k}{2}Bh$ for tail events and within-bin ties. These can sum to at most $\varepsilon/2$. If the strict bin-order probabilities differ by at most $\varepsilon/2$, the smallest is at least $(1-\varepsilon/2)/k!-\varepsilon/2$. Passing to the original variables preserves every strict bin order.

The cited [Aires–Kahn Theorem 8.1](https://arxiv.org/pdf/2509.11549#page=16) introduces $k,K$ and prints an alphabet of size $k$ in the statement while [its proof](https://arxiv.org/pdf/2509.11549#page=19) uses $K$. For completeness the needed statement for any fixed finite alphabet follows from finite Ramsey. Color increasing $k$-tuples by the joint probability table rounded down to mesh $\xi$. Pass to a homogeneous subsequence of length $km$, partitioned in order into $k$ blocks of size $m$. For a symbol $a$, let $U_i(a)$ be its empirical fraction in block $i$. By also homogenizing the ordered two-point laws, all distinct-index probabilities of seeing $a$ twice differ by at most $\xi$. Consequently

```math
\mathbb E\big(U_i(a)-U_j(a)\big)^2\le 2/m+2\xi.
```

Indeed the diagonal terms in the two squares cost at most $2/m$, and the off-diagonal averages and cross average lie in an interval of length $\xi$. Choosing one index uniformly from each block gives word probabilities $\mathbb E\prod_i U_i(a_i)$, within $\xi$ of the original homogeneous tuple law at that word. Replacing all the block fractions by those in the first block costs at most $k\sqrt{2/m+2\xi}$ by telescoping. The resulting expression is symmetric in the symbols. Summing over the finitely many words of any strict order, taking $m$ large and then $\xi$ small, proves the required comparison of permutations without independence assumptions on the original variables.

**Doubling, Lemma 9.** For positive radius $r$, a packing at separation $r/2$ inside one height bin of length $r/8$ has fluctuation distance at least $3r/8$. Subtract the central coordinate and divide by $r$. The resulting second moments are at most one, and the density bound gives an absolute small-ball constant, for example $16\sqrt2/3$. Theorem 8 applied with tolerance $\varepsilon/(2k!)$ contradicts the assumed absence of a tuple within total variation $\varepsilon$ of uniform if the bin contains too many points. Only constantly many bins are needed. A maximal separated set supplies the cover. This establishes doubling independently of poset size. A radius-zero ball is a singleton.

## External inputs and notation for Sections 6–7

I take as inputs the order-statistic coupling and log-concavity facts of Section 2, in particular (3)–(6) and the squared triangle inequality (9), and the doubling conclusion of Lemma 9. I checked that the external ideal bound (11) agrees with [Haqi, Theorem 4.1, equation (2)](https://arxiv.org/pdf/2608.12678v2). Applying it to an ideal and to the complementary ideal in the dual gives (12), since dual expected ranks sum with the original ranks to $n+1$. The marginal and tail bounds used later also agree with [Lovász and Vempala, Theorem 5.1 and Lemmas 5.5(a), 5.7](https://faculty.cc.gatech.edu/~vempala/papers/logcon.pdf). The latter applies after centering and rescaling to second moment one. This audit does not independently prove all of the cited external results. The separate results about tuples and constructions in Sections 4–5 are unnecessary for the deduction below.

Write $Z_z=(n+1)F(z)$, with $F$ uniform in the order polytope, $h(z)=\mathbb E Z_z$, $\Delta(u,v)=|h(u)-h(v)|$ and $d(u,v)=\mathrm{sd}(Z_u-Z_v)$. The gap $G$ includes both endpoints. The scale $R$ is the maximum of 1 and the pair distances satisfying $\Delta\le d$. Absence of an $\varepsilon$-pseudo antichain means every induced $k$-order law has total variation distance greater than $\varepsilon$ from uniform.

One can check (9) directly using the continuous FKG inequality. Fix the intermediate vertex $y$, set $u=-F(y)$ and $v_j=F(j)-F(y)$ for $j\ne y$. This change has Jacobian of absolute value one. The constraints are $-1\le u\le0$, $u\le v_j\le u+1$, and order inequalities on the $v_j$ with $v_y=0$. Every such difference inequality is preserved by coordinatewise minimum and maximum. The uniform law on this transformed polytope is therefore log-supermodular. FKG gives $\mathrm{Cov}(v_x,v_z)\ge0$. Expanding the variance of $v_x-v_z$ and multiplying by $(n+1)^2$ proves (9).

## Section 6. Reducing to the case $`G<R`$

**Lemma 11, pp. 11–12, lines 627–650.** If an antichain has $m$ elements, at least half have $(n+1)c_z\ge m/4$. Otherwise applying (6) to the remaining $`q>m/2`$ elements yields $`q^2/2<qm/4`$. Equation (5) separates the retained points by $m/(4\sqrt3)$ in $d$. Their diameter in $\ell=\Delta+d$ is at most $T=H(B)+D(B)$. Iterating Lemma 9 down to balls of diameter strictly below the separation bounds $m$ by $C(1+T/m)^p$. Splitting at $T=m$ gives the exponent $p/(p+1)$. The assumption on $\delta_k$ implies the required absence of a pseudo antichain by applying the total variation bound to a singleton order event.

**Lemma 12, pp. 12–13, lines 658–720.** Let $M=\max(R,G)$. The threshold construction uses at most $1+\Delta/M$ steps of height at most $2M$, including the last step and tied heights. Since $d\le\max(R,\Delta)$ on each step, iterating (9) gives $d^2\le4M(\Delta+M)$. The square on the left of (9) is essential. For the counting assertion, fixing the extension and the anchor rank gives a subset of the positive beta spacing densities, whose full sum after scaling is $n/(n+1)$. Negative spacings obey the same bound on the opposite half-line. Thus the expected number of other coordinates within $2M$ of the anchor is at most $4M$. Each point with mean height in the same interval of length $M$ contributes at least $1/2$, by its second moment about the anchor. The resulting bound is $8M+1$.

**Lemma 13, pp. 13–14, lines 721–791.** For height difference $H\gg M$, (4) and (29) bound the wrong-order probability by $C\exp(-c\sqrt{H/M})$. Summing over bands of size $M$, starting at $A M\log^2 M$, costs at most $C M(1+\sqrt A\log M)\exp(-c'\sqrt A\log M)$. An absolute $A$ suffices for an $M^{-4}$ bound, independent of the number of vertices. Conditioning on all the added comparisons simultaneously gives the uniform order-polytope law for the enlarged order. For every cross-gap pair use (10) on its **difference**, whose standard deviation divided by its mean is bounded in terms of $\theta$ by (29). Thus the gap remains at least $g/2$, with no additional union bound. The original lower side remains an ideal. Its new maxima and the upper side's new minima each form an antichain in the original order, because adding relations cannot turn comparable vertices into incomparable ones. By (12) one of these sets has size at least $g/4$. Its original height span is at most $A M\log^2 M$ and its $d$-diameter is $O(M\log M)$. Lemma 11 now gives $o(M)$, a contradiction.

**Theorems 2 and 1, pp. 14 and 2.** Adjoining universal endpoints fixes the endpoint gaps at one. By (5) each vertex's $(n+1)c_z$ is at most $\sqrt3 M$, by pairing it with a neighbor in height order. Equation (6) gives $w\le2\sqrt3 M$. A large $M=G$ is excluded by Lemma 13 with $\theta=1$, since $\delta_k\ge1/k!-\beta$ would imply total variation at most $k!\beta$. Theorem 14 applies to the remaining case. Removing the universal vertices is justified by the same marginal argument given below for Stage 6. Taking $k=2,t=1$ proves Theorem 1.

## Section 7. Theorem 14

### Stages 1–2, pp. 15–17, lines 872–1019

Padding with two chains of length $m^2$ preserves every old rank difference. Conditional on a rank gap of magnitude $s$, the variance of its scaled uniform spacing is $s-s(s+1)/(n+2)$, increasing in the ambient size. Thus padding can only increase $R$. It preserves $G$ because the old endpoint gaps become internal and the additional gaps are one. For a mixed pair the rank difference has fixed sign and variance at most $m^2$. If it qualifies for $R$, (31) gives $d^2\le m^2+d$. A pair of added vertices never qualifies. Consequently $R\le m+1$ and one may choose the anchor $x$ in the old poset when $`R>1`$.

For (35) the conditioning is on the extension, **without** conditioning on the sampled coordinate of $x$. Exchangeable uniform spacings give the binomial count stopped at the number of available ranks on that side. Each side has capacity at least $m^2$, so for distance $u$ in the normalized coordinates, truncation costs at most $4u/R$. The variance of the unstopped count is at most $uR$. A grid and monotonicity handle all intervals and endpoint conventions including the anchor atom $1/R$.

Write $A_z=(Z_z-Z_x)/R=b_z+W_z$, with $W_z$ centered. For centered log-concave $V$, interpolation between first and fourth moments gives $`\mathbb E|V|\ge c_0\|V\|_2`$ with $c_0=(24e)^{-1/2}$. The sign measurements at the net points in Stage 2 therefore separate a vertex at distance at least $\eta$ from $p$ by at least

```math
\tfrac12[c_0(\eta-r_0)-r_0]\ge r_0,\qquad r_0=c_0\eta/4.
```

The cluster diameter gives at most $r_0/2$ on the reference cluster. The net size and reciprocal cluster mass are uniformly bounded by doubling. The statement at lines 953–954 that Stage 3 finds the copies should point to **Stage 5**, equation (47).

### Stage 3, pp. 17–20, lines 1020–1218

The uniformity in the weight $g$ in (39) is substantive. The following checks address it.

1. Bands of unit width have at most $18R$ vertices when sorted by $|b_z|$. The fourth moment on a band grows at most quadratically by (33) and (4). The norm's fourth-power weight decays quartically. Hence the expected tail beyond $T$ is $O(1/T)$, independently of dimension. Replacing each coordinate on a bounded window by a net representative adds at most $`576e\,\xi^4`$ in expected fourth power. Markov's inequality, the finite union bound over representatives, and rounding give the claimed finite cover. Its cardinality is independent of the poset.
2. The joint law can be singular in the ambient space because $W_x=0$. Integrating on its affine support as on p. 19 is valid. Prékopa's theorem makes the mass $\Phi(c)$ of the translated ball log-concave. Equivalently its superlevel set is convex. Discarding light balls loses at most $2\alpha$ including uncovered mass. The conditional $g$-weighted barycenter $v$ on the retained superlevel set has $\Phi(v)\ge\alpha/K$ by Jensen. The normalized retained mass is at least $1-4\alpha$, and (40) gives $`\|u_g-v\|_*\le20B_*\sqrt{\alpha}\le r/4`$. This yields the **same** lower bound $\tau=\alpha/K$ on the small-ball probability for every admissible $g$.
3. Apply (35) with failure probability below $\tau/2$. For *each* $g$ one can then choose a possibly different realization within $r$ of $u_g$ satisfying the counting bound. This needs no union over an infinite family of weights. The cutoff in (36) excludes distant deterministic coordinates from the target window. Any distant random coordinate entering the enlarged window consumes at least $1/(256R)$ of the fourth power of the error norm. The remaining large displacements consume at least $`\delta^4/[R(1+B)^4]`$ each. The stated $r$ pays for at most $\zeta/4$ normalized exceptions. Enlarging and shrinking intervals gives $`2\delta+\zeta/2<\zeta`$.

### Stages 4–5, pp. 20–23, lines 1219–1465

For (44) write the signed crossing count at $s$ as the sum of $w_z/R$ times the difference between the final and initial indicators of being above $s$. Its values at two thresholds differ by at most twice the counting error, by subtraction of the two interval counts. Integrating over $I$ gives signed trajectory lengths in $I$. Using full displacements of points starting in $I$ changes the integral by at most $\tau M(4c\tau M+2\varepsilon)$, because only the two endpoint strips contribute. Divide by $|I|$, compare the averages for $I,J$, and multiply by $|I|/\tau$. This recovers (44) for intervals of positive length. Singleton count bounds follow by shrinking positive-length intervals around the point. For (45), the window cutoff is valid for every interpolated weight $1+\lambda(g-1)$. The two half-length intervals have velocity sums differing by at most $1/8$. Dividing by the lower bound $3/8$ for normalized mass and allowing one unit of within-window variation gives $1+(3/4)/(3/8)=3$.

For Stage 5 the two updates have positions $x_z(a+\tau e_i)$ and $x_z(a-\tau e_i)+\tau$. Thus the available radius decreases by $\tau$. The window margin 3 covers both the translation and the strips in (44). In replacing the reference count at $a$ by that at zero, use the two strips about $\pm L$ of length 2 in the **initial** $b$-coordinates, with $w'\le w$. Their normalized weight is at most $4c+2\varepsilon$. This gives the printed bound

```math
16\tau+4\varepsilon+4H_1\varepsilon/\tau+10H_1/L.
```

The backward choices on p. 22 bound the first and last terms by $\varepsilon_j/4$ each and the middle two together by $\varepsilon_j/2$. Total loss of parameter radius is at most $1/64$. The initial count bound follows by taking $g_a=1+\sum a_i(g_i-1)/6$ and translating by $\sum a_i/2$. Equation (45) applies on the large but fixed cutoff window.

**Uniform choice of threshold, p. 22, lines 1394–1416.** The actual net size $q$ may vary with the poset. There are only $Q$ possible integers $1\le q\le Q$. Compute the windows, errors and required thresholds for each possible $`D=n_*q`$, then take the maximum of those thresholds. All other estimates are uniform in the representatives and $g$. This removes possible circularity.

Equation (46) holds for each complete string of coin outcomes. The acceptance subset of strings depends on $p$ but is common to all vertices. Comparing the two equal-length intervals cancels the unknown density for each string, leaving a summed error at most $`2^{n_*q}2\varepsilon_D\le\alpha/4`$. The Chebyshev bound is $`144q/(n_*r_0^2)\le\gamma`$. If there were no close copy, the accepted mass would be at most $\alpha/8$, contradicting its lower bound $\alpha/2$. This proves (47).

### Stage 6, pp. 23–24, lines 1468–1511

The triangle inequality ensures the chosen $V$ has standard deviation at least $1/2$, so its density is at most $K=2\sqrt2$. Chebyshev puts the target quantiles inside the chosen window. The density bound forces spacing at least $`1/[K(t+1)]`$. Supposing $h=\sqrt\eta$ is below half this spacing, the coupling fails only if a copy error exceeds $h$ or $V$ approaches a quantile within $h$. The sum of the individual bounds is $2t\eta+2Kt\sqrt\eta$. No independence is needed.

**Removing the padding, p. 24, lines 1509–1511.** An added vertex is comparable to every other vertex. If any selected point were added, one comparison between the distinguished insertor and a leaf would be deterministic. Under the target law both orientations of that comparison have probability at least $1/(t+1)$. Total variation therefore cannot be below $`\varepsilon<1/[2(t+1)]`$. All selected points are old and the original extension marginal is unchanged.

## Optional quantitative check of (49), p. 24, lines 1514–1518

The paper states a rate without the calculation. Here is an independent way to obtain the stated order of magnitude. Only $k=2,t=1$ are needed. Set $X=1/\varepsilon$ for a sufficiently small target error, and let $E_1(u)=e^u$, $`E_{j+1}(u)=\exp(E_j(u))`$. Constant-factor changes in the error in Section 6 affect only the absolute constants below.

### A quantitative substitute for Lemma 9 when $k=2$

Inside a separated height bin in Lemma 9 the variables satisfy $\mathbb E V_i^2\le1$ and $\mathbb P(|V_i-V_j|\le h)\le B h$ for an absolute $B$. Suppose every pair has bias greater than $\rho$ from $1/2$, with $\rho$ a fixed positive multiple of $\varepsilon$. Partition $`[-2/\sqrt\rho,2/\sqrt\rho]`$ into bins of length at most $\rho/(2B)$ and add the two tails. There are $L=O(\rho^{-3/2})$ bins. For a given pair the probability of a tie after binning is at most $\rho$, by the two second-moment bounds and the small-interval bound. Thus, after orienting every edge by its original majority, the expected signed bin comparison along each edge is at least $2\rho-\rho=\rho$.

A tournament on $n'$ vertices has a transitive subtournament of size $m\ge\lfloor\log_2 n'\rfloor$, by recursively retaining the larger of a vertex's two neighborhoods and inserting that vertex at the appropriate end. List this subtournament in forward order. Let $U_i$ be the random coordinate unit vector of its bin, and set $`A_{ab}=\mathrm{sgn}(b-a)`$. Then $`\|A\|_{\mathrm{op}}\le L`$ by the Frobenius bound. The skew matrix $`H_{ij}=1/(j-i)`$ for $i\ne j$, zero on the diagonal, has operator norm at most $\pi$. Indeed the nonzero Fourier coefficients of $\mathrm i(\pi-\theta)$, $`0<\theta<2\pi`$, are $1/k$ for integer $k\ne0$ by integration by parts, and the constant coefficient vanishes. Compress multiplication by this bounded function to the first $m$ Fourier modes, changing the sign if needed. This gives $H$ up to sign and proves the norm bound.

Using skew symmetry of both matrices and the operator norm on the direct sum of the $m$ copies of $\mathbb R^L$ gives

```math
2\rho \sum_{i < j}\frac1{j-i}
 \ \le\ \mathbb E\sum_{i\ne j}H_{ij}\langle U_i,A U_j\rangle
 \ \le\ \pi Lm .
```

The sum on the left before the factor $2\rho$ is at least $m(\log m-1)$, so $\log m=O(\rho^{-5/2})$. This bounds $n'$ by $E_2(CX^{5/2})$. The number of height bins in Lemma 9 is absolute. Hence the doubling constant $N$, enlarged to at least 2, satisfies the same bound with an adjusted $C$.

### Propagating the constants

1. **Section 6.** For $\theta=1$, the antichain from (30) has size $m\ge M/4$ and $\ell$-diameter $O(M\log^2 M)$. Repeating the separation argument of Lemma 11 directly bounds $M/8$ by $N^{O(1+\log\log M)}$. In particular, for large $M$, setting $y=\log M$ gives $y\le C\log N(1+\log y)$, hence $y=O((1+\log N)^2)$ by $1+\log y=O(\sqrt y)$. The resulting threshold is at most $E_2(CX^3)$.
2. **Stages 2 and 6.** Take $H=1+2\sqrt2$ and $\eta=c\varepsilon^2$ with a sufficiently small absolute $`c>0`$ so (48) is below the required error. The reciprocals of $s,r_0$ are $O(X^2)$. Both $K_0$ and $Q$ are bounded by $N^{O(1+\log X)}$ using the fixed-radius windows. It follows from the formulas on p. 22 that $`\alpha^{-1},\gamma^{-1},n_*,D`$ and $\log(1/\varepsilon_D)$ are at most $E_2(CX^3)$, uniformly for $q\le Q$. Here $\alpha,\gamma$ are the Stage 5 parameters.
3. **Backward recursion in Stage 5.** Let $Y_j=\log(H_j/\varepsilon_j)$. Since $H_j\ge1$ and $\varepsilon_j\le1$, the recursion gives $`H_{j-1}\le43H_j/\varepsilon_j`$ and $`1/\varepsilon_{j-1}=1024D H_j/\varepsilon_j^2`$. Thus $`Y_{j-1}\le3Y_j+\log(44032D)`$. Iterating yields $Y_0\le 3^D(Y_D+O(1+\log D))\le E_3(CX^3)$. Both $H_0$ and $1/\varepsilon_0$ are at most $E_4(CX^3)$. This also bounds the window sizes $T$ and reciprocal accuracies $1/\zeta$ required of (39), since the additional demand in (45) is polynomial in the cutoff $B$.
4. **Stage 3.** For clarity call the cover's exceptional parameter $\alpha_c$, and the norm truncation radius $T'$. In the proof of (39), $r^{-1}$ is bounded by a polynomial in $1+T+1/\zeta$, taking $\zeta\le1$. In (42), $\alpha_c^{-1}$ is polynomial in $1+1/r$. The cover at radius $r/4$ on p. 18 then needs only $T'$ and $1/\xi$ polynomial in $1+1/r+1/\alpha_c$. Thus all these quantities are bounded by $E_4(CX^3)$. The number of representatives satisfies $K_1\le N^{O(1+\log(1+T'/\xi))}$. Its logarithm is at most $E_3(CX^3)$, so $K_1\le E_4(CX^3)$. The number of possible rounded values per representative is polynomial in $K_1,1/r,1/\alpha_c,1+T'$. Raising that number to $K_1$ yields a cover of cardinality $K\le E_5(CX^3)$. Hence $1/\tau=K/\alpha_c$ in (42) is at most $E_5(CX^3)$.
5. **Stage 1.** For (35) the required $R$ is polynomial in $`1+T+1/\zeta+1/q_{\mathrm{fail}}`$. Indeed there are $O((1+T/\zeta)^2)$ grid intervals. Each fixed endpoint uses the truncation and variance bounds of p. 16, of order $O((1+T)(1+\zeta^{-2})/R)$ after enlarging $R$ polynomially to absorb the anchor and the binomial mean error. Take $`q_{\mathrm{fail}}=\tau/2`$ and the prescribed constant-factor tightening of $\zeta$. This costs at most $E_5(CX^3)$. The threshold in Section 6 is smaller, and the final conversion from $M$ to width is linear.

In particular a sufficient width threshold is bounded by $E_5(CX^4)$, allowing slack in the exponent. Taking five logarithms and choosing $\varepsilon$ a sufficiently large constant times $(\log^{(5)}w)^{-1/4}$ gives (49) for large width. This estimate applies only to the pair theorem. No quantitative Komlós bound for general $k$ is used.
