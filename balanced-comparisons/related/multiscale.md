# A refinement using several distance scales

**Proposed strengthening of [the logarithmic rate](aires-extensions.md) · 8 December 2026**

This argument replaces the choice of a single center in §4 of the linked note. The preliminary version there is useful because its proof only needs one net and one polynomial. With the extra argument below, the proposed bound becomes

```math
\boxed{\displaystyle \frac12-\delta(P)=O((\log U)^{-1/7})},
\qquad U=\max\{w(P),\sigma(P)\}\to\infty.
```

The [separate range estimate](range.md) would also allow $U=\pi(P)$. This is a draft for review. In particular the claimed exponent is our deduction, outside the scope of the [audit of Aires](aires-audit.md).

## 1. Choose many centers with nearly the same target

Use §§1–3 of the [rate argument](aires-extensions.md), with $X=1/\varepsilon$, $\lambda=X^2$, $\log N\le C\lambda$, $\eta=c\varepsilon$ and $s=\eta/4$. Assume no comparison has bias at most $\varepsilon$. Write $\mu$ for counting measure divided by $R$. We will use (C) for a window with $\log T=O(\lambda)$ and accuracy $\log(1/\zeta)=O(X^5)$. Its constants will be chosen below.

The interval $|b_p|\le s/4$ has mass at least $s/4$. For every such $p$ choose $`v_p\in\{x,y\}`$ with $d_0(v_p,p)\ge1/2$, and take a median $`h_p\in[-4,4]`$ of $`b_{v_p}+W_{v_p}-W_p`$ as in §6. Divide the median range into intervals of length at most $s$ using $O(1/s)$ intervals. A set $E$ of mass at least $c_1\eta^2$ has a common choice $v$ and a common median interval, with midpoint $h$. In particular $|h_p-h|\le s/2$ on $E$.

Every vertex $z$ with $|b_z-h|\le s$ must satisfy $d_0(z,p)\ge\eta$ for **every** $p\in E$. Otherwise $`|b_z-h_p|\le3s/2<\eta`$. The exponential-tilt argument of §6 gives a comparison of bias at most $C\eta$ with $v$. This contradicts the assumption after fixing $c$ small enough. The perturbed threshold costs at most $(j+2)\eta$ on strip $j$, just as there.

Fix a sufficiently small absolute $`\kappa>0`$. Take a maximal $\kappa\eta$-separated set $\mathcal P$ for $d_0$ inside $E$. This covers $E$ at that radius. Write $t_j=2^j\eta$ for $0\le j\le J$, with $J$ the least integer such that $`2t_J>2C_0`$, increasing the constant $C_0$ in (D) to at least one. Thus $J=O(\log X)$.

For every $z$, even outside the source height interval, the number of centers $p$ with $d_0(z,p)\le2t_j$ is at most

```math
\exp(C_\kappa(j+1)\lambda). \qquad \text{(1)}
```

Indeed their mutual $d_0$-distances are at most $4t_j$ and their height span is at most $s/2$. They lie in an $\ell_0$-ball of radius $5t_j$ around any one of them. Covering by balls of radius less than $\kappa\eta/2$ proves (1) by doubling, with $C_\kappa=O(1+\log(1/\kappa))$. In particular the total number of centers is at most $\exp(O_\kappa(\lambda\log X))$ by (D).

## 2. One polynomial for each center, then a sum

At each $p\in\mathcal P$ and scale $j$, cover the points satisfying

```math
|b_z|\le T,\qquad t_j\le d_0(z,p)\le 2t_j
```

by an $\ell_0$-net of resolution $t_j/8$ consisting of points of the set. Split into height intervals of length $t_j$. Within one interval the $\ell_0$-diameter is at most $5t_j$, so the number of representatives needed is at most $(2+2T/t_j)N^{C}$ over all intervals. Its logarithm is $O(\lambda)$ for $\log T=O(\lambda)$. This estimate pays for just one relative scale.

Let $`\Pi_{pj}`$ project onto the span of $W_p$ and the fluctuations of these representatives. Put $`D_{pj}(z)=\|\Pi_{pj}(W_z-W_p)\|_2^2`$. On the indicated shell it is at least $(7t_j/8)^2$. Everywhere it is at most $d_0(z,p)^2$. By (F) of the linked note, $`D_{pj}`$ is a quadratic in admissible velocities with coefficient sum at most $\exp(O(\lambda))$. Its dimension may vary with $p,j$. There is no need to use the same variables for different factors.

Fix $B=100(C_0+1)^2$. Put $a_j=t_j^2/2$ and $m_j=\lceil K(j+1)\lambda/t_j\rceil$ for a large constant $K$. Define

```math
P_{pj}(z)=\left[
\frac{T_{m_j}((B+a_j-2D_{pj}(z))/(B-a_j))}
{T_{m_j}((B+a_j)/(B-a_j))}
\right]^2,\qquad
P_p=\prod_{j=0}^J P_{pj},\qquad P=\sum_{p\in\mathcal P}P_p .
```

For $|b_z|\le T$, (D) ensures $`0\le D_{pj}\le4C_0^2<B`$, so every factor lies in $`[0,1]`$. There are two useful estimates, with absolute constants independent of $\kappa,K,T$.

* On shell $j$, $P_p(z)\le4\exp(-c_2 K(j+1)\lambda)$, from the denominator of factor $j$ and $\mathrm{arcosh}((B+a_j)/(B-a_j))\ge c_3 t_j$.
* If $d_0(z,p)\le\kappa\eta$, then $P_p(z)\ge\exp(-C_4 K\kappa^2\lambda)$. Indeed $`D_{pj}\le\kappa^2\eta^2\le a_j/2`$. The derivative in $u$ of $\mathrm{arcosh}((B+a_j-2u)/(B-a_j))$ has magnitude $1/\sqrt{(a_j-u)(B-u)}\le C/t_j$ on $`[0,a_j/2]`$. The logarithm of $\cosh$ has derivative of magnitude at most one. Hence the logarithmic loss in factor $j$ is at most $C m_j\kappa^2\eta^2/t_j$. Sum using $`\sum_{j\ge0}(j+1)4^{-j}<\infty`$ and the harmless ceiling terms.

Choose $\kappa$ so that $`C_4\kappa^2<c_2/8`$, then $K$ so large that $`C_\kappa<c_2K/4`$. In the target interval all centers are at distance at least $\eta$, so (1) and the shell bound give $P(z)\le \exp(-c_2 K\lambda/2)$ for sufficiently large $X$. On $E$ the covering gives $P(z)\ge\exp(-c_2 K\lambda/8)$. On the whole window the same shell sum plus the close centers counted by (1) gives $0\le P(z)\le\exp(C_5\lambda)$.

Normalize by dividing by $\exp(C_5\lambda)$ and call the result $\widehat P$. Its degree in all velocities is at most

```math
d=4\sum_{j=0}^J m_j=O(\lambda/\eta)=O(X^3).
```

The logarithm of the sum of absolute coefficients is at most $O(d\lambda+\lambda\log X)=O(X^5)$. Indeed the Chebyshev recurrence costs $O(m_j\lambda)$ in that logarithm for each factor, multiplication adds those bounds, and addition over centers costs at most $\log|\mathcal P|$ more. This is why a large total number of centers is affordable.

## 3. Transport and the threshold

Use the plateau $\psi$ of §5 with the new $d,s$. At the source its weighted mass is at least

```math
\alpha=c_1\eta^2\exp(-(C_5+c_2K/8)\lambda),
```

since $E$ lies in the plateau. At the target the mass is at most $`(2s+\zeta)\exp(-(C_5+c_2K/2)\lambda)<\alpha/10`$ for large $X$.

The interpolation correction of §5 needs $A$ of order $\log(2d)/\alpha$, up to an absolute factor, hence $\log L=O(\lambda)$ for $L=Ad+7$. Take $T=100(L+2)$. The choices through this point depend only on the doubling bound and absolute constants, without using the number of representatives in the extended window. The actual degree $d$ was defined by the scales alone. Thus the window can be fixed **before** the projections are constructed. Its size only affects the constant in the coefficient bound and hence the final accuracy parameters.

Apply (G) with $r$ there replaced by $\lambda$. The displayed difference estimate in §5 uses only $\log L=O(\lambda)$, $\log(d/s)=O(\log X)$, and $\tau=\exp(-C_6\lambda)$, $\zeta=\exp(-C_7d\lambda)$ with sufficiently large successive constants. In particular the per-monomial error can be made $\exp(-C_8d\lambda)$ for any fixed coefficient budget $C_8$, by choosing $C_6,C_7$ after $C_8$. As $d\lambda$ is of order $X^5$, the combined error is less than $\alpha/100$. The translated correction costs at most $\alpha/100$ using $0\le\widehat P\le1$ on the full window. This contradicts the two masses above.

Finally (C) costs at most $C\lambda\cdot d\lambda=O(X^7)$ in $\log R$. The large-gap estimate in §2 costs less. Taking $X$ a sufficiently small constant times $(\log U)^{1/7}$ proves the proposed refinement. The powers here depend on the full entropy cancellation in §2 and on estimating each shell in the entire correction window.
