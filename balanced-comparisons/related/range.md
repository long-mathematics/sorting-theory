# From incomparability degree to rank variance

**Research draft · 8 December 2026 · For independent review**

Let $f$ be a uniformly random linear extension of a finite nonempty poset $P$, viewed as a rank function. Write

```math
\pi(P)=\max_{x\in P}|\{y:y\parallel x\}|,\qquad
\sigma(P)=\max_{x\in P}\mathrm{sd} f(x).
```

**Proposed quantitative bound.** There is an absolute constant $C$ such that

```math
\pi(P)\le C(1+\sigma(P))^6. \qquad \text{(1)}
```

[Aires and Kahn, Theorem 1.3](https://arxiv.org/pdf/2510.26134v1#page=2) prove the qualitative implication $\pi(P)\to\infty\Rightarrow\sigma(P)\to\infty$. This note adapts their proof in [§§3–4](https://arxiv.org/pdf/2510.26134v1#page=5). The main changes are to work with bands of constant probability around the means, retain the aspect ratio of their incomparable rectangle, and track **additive decreases of inverse slopes**. The exponent in (1) is a deduction proposed here. No claim of optimality is intended.

The maxima in (1) can occur at different points. For example, in two disjoint chains of equal length $n$, a first point has $n$ incomparable points but bounded rank variance. Its probability of rank greater than $j$ is at most $2^{-j}$.

## 1. A quantitative estimate for two chains

Use $u\prec v$ for precedence in the random extension. Let $`X=(x_1<\cdots<x_m)`$ and $`Y=(y_1<\cdots<y_n)`$ partition the poset. Assume all cross relations have the form $`x_i<y_j`$. Call a pair of sets incomparable if every point of one is incomparable with every point of the other. Fix $\mu=1/4$. Suppose $A\subseteq X$, $B\subseteq Y$ are nonempty, incomparable, and

```math
|A||B|\ge\mu |A_0||B_0|\quad\text{for every incomparable pair }(A_0,B_0),
 \qquad |B|\ge\mu |A|.
```

Define $M,N$ by $`\min A=x_{m-M+1}`$ and $\max B=y_N$. Then the final $M$ points of $X$ and the first $N$ points of $Y$ are incomparable. In particular

```math
|A|\ge\mu M,\quad |B|\ge\mu N,\quad N\ge\mu^2 M. \qquad \text{(2)}
```

Put $`g_i=|\{y\in Y:y\prec x_i\}|`$, $h_i=\mathbb E g_i$, $q_i=\max_j\Pr(g_i=j)$. Thus $f(x_i)=i+g_i$. We prove that for $`0<\eta\le1/8`$ and some absolute $C_1$,

```math
N\ge C_1\eta^{-3}\quad\Longrightarrow\quad
 |\{x_i\in A:q_i\le\eta\}|\ge |A|/2. \qquad \text{(3)}
```

Here are the inputs from Aires and Kahn.

* [Corollary 2.4](https://arxiv.org/pdf/2510.26134v1#page=4) gives $`\mathrm{sd} g_i\le A_*/q_i`$ with an absolute $`A_*\ge1`$, by log-concavity of the rank law. Only the upper bound is needed.
* [Theorem 4.1, the Graham–Yao–Yao inequality](https://arxiv.org/pdf/2510.26134v1#page=6), implies that imposing more relations from $X$ to $Y$ can only decrease each $\Pr(y_j\prec x_i)$, and hence each $\mathbb E g_i$.
* [Observation 4.2 and Lemma 4.3](https://arxiv.org/pdf/2510.26134v1#page=7) concern conditioning at specified positions and bounding single atoms. Specifying $g_i=j$ fixes the set of points preceding $x_i$. Conditional on feasible specifications at two points, the segment strictly between them is uniform on its induced order, since any extension of the segment can be combined with the same outside orders. This also holds when a specified point is in $Y$ and its number of preceding $X$ points is fixed.

For a free interleaving of $r$ points of $X$ and $s$ points of $Y$, the expected number of $Y$ points preceding the point $x_i$ is $is/(r+1)$, by exchangeability of the $r+1$ gaps. The probability of exactly $j$ preceding $Y$ points in a unidirectional rectangle is at most $i/(i+j)$ for $`j>0`$. Indeed, condition on the point $x_i$ preceding the point $`y_{j+1}`$, omitting this condition if $j=s$. The desired event then asks that $y_j$ precede $x_i$. Drop all other cross constraints by Graham–Yao–Yao. In this free interleaving with the one condition, the first $i+j$ positions contain at least $i$ points of $X$. Given exactly $i$, the chance the last of these positions is in $X$ is $i/(i+j)$, and if there are more than $i$ the event is impossible. In a free rectangle reversing both chains also gives the upper bound $(r-i+1)/(r-i+1+s-j)$ when $`s>j`$.

### 1.1. The aspect ratio and the spacing of the means

Call $i$ bad if $`m-M<i\le m`$ and $`q_i>\eta`$. Take

```math
D=\lceil 10A_*/\eta\rceil,\qquad
 \ell=\max(0,m-\lceil8M/\mu\rceil),\qquad g_0=0.
```

Assume $N\ge C_1\eta^{-3}$, with $C_1$ sufficiently large that $N\ge100$ and $D\le N/20$. Every bad $i$ has

```math
\Pr(|g_i-h_i|\le D)\ge0.99 \qquad \text{(4)}
```

by Chebyshev's inequality. Also $g_\ell\le N/4$ deterministically. For $`\ell>0`$ we must have $`x_\ell<y_{\lceil N/4\rceil}`$, since otherwise the last $m-\ell$ and first $\lceil N/4\rceil$ points of the two chains would form an incomparable pair with product greater than $MN/\mu$.

For $i$ in the last $M$ positions of $X$ we have

```math
q_i\le C_2 M/N. \qquad \text{(5)}
```

For an atom $`g_i=j>N/2`$, condition on $g_\ell$, then use the single-atom bound above in the suffix. The new indices satisfy $i-\ell\le9M/\mu$ and $`j-g_\ell>N/4`$. For $j\le N/2$, condition on $`g_{m-M}=j'`$ and on the number $i'$ of $X$ points preceding $y_N$. The atom requires $j'\le j$ and $i'\ge i$. Between $`x_{m-M}`$ and $y_N$ there is a free rectangle with $r=i'-(m-M)\le M$ and $s=N-1-j'\ge N/2-1$ points. Use the forward or reversed single-atom bound according to which of $j-j'$ and $s-(j-j')$ is larger. The resulting bound is at most $2M/s$. A left boundary indexed by zero just means the beginning of the extension. This proves (5), so the existence of any bad index implies $M/N\ge\eta/C_2$.

For bad $`a<b`$ we claim

```math
h_b-h_a\ge\gamma \frac{N}{M}(b-a),\qquad \gamma=\mu/100. \qquad \text{(6)}
```

If $h_b\ge N/2$, condition on $g_b=k$ within $D$ of $h_b$ and $g_\ell=j$. The intervening rectangle has $b-\ell-1$ points of $X$ and $k-j$ of $Y$. Dropping its cross relations can only increase the expectation of $g_a$. Hence

```math
\mathbb E[k-g_a\mid g_b=k,g_\ell=j]
 \ \ge\ (k-j)\frac{b-a}{b-\ell}
 \ \ge\ \frac{N}{5}\frac{b-a}{9M/\mu}.
```

If $`h_b<N/2`$, then $h_a\le h_b$. Condition on $g_a=j$ within $D$ of $h_a$. In the suffix, additionally imposing $x_m\prec y_N$ can only lower the expectation of $g_b$. This condition is feasible and leaves a free interleaving of $`x_{a+1},\ldots,x_m`$ with $`y_{j+1},\ldots,y_{N-1}`$, followed by the remaining $Y$ points. Consequently

```math
\mathbb E[g_b-j\mid g_a=j]\ge
 (N-1-j)\frac{b-a}{m-a+1}\ge \frac{N}{3M}(b-a).
```

In either case the band used has probability at least $0.99$, and $g_b-g_a\ge0$ everywhere. Averaging proves (6).

### 1.2. A decrease at every interior selected index

Set

```math
U=1/(\gamma\mu^2),\qquad K=10^6(1+U),\qquad
 L=\left\lceil \frac{K D^2 M}{\gamma N}\right\rceil,\qquad H=100D.
```

Select an inclusion-maximal subset of the bad indices with successive gaps at least $L$. For consecutive selected indices $`a<b`$, write $`u_{ab}=(b-a)/(h_b-h_a)`$. By (2) and (6),

```math
h_b-h_a\ge K D^2,\qquad 0 < u_{ab}\le U.
```

For three consecutive selected indices $`a<b<c`$, we show

```math
u_{ab}-u_{bc}>\frac1{10H}. \qquad \text{(7)}
```

Fix feasible values $g_a=r$, $g_c=s$ within $D$ of their respective means. Consider a possible $g_b=k$ with $|k-h_b|\le D$. The conditional rectangle between the endpoints has parameters

```math
m'=c-a-1,\qquad n'=s-r,\qquad i=b-a,\qquad j=k-r.
```

The atom is the event that exactly $j$ of the $n'$ points of $Y$ precede the point $x_i$. Here $`j>H`$ and $`n'-j>H`$. As for the single-atom bound, its probability is at most the corresponding atom in the free rectangle conditioned on $`x_i\prec y_{j+1}`$, with indices local to the rectangle.

Let $p_v$ denote the probabilities of counts $v$ in this last conditional law. For $0\le v\le j$ they are proportional to $\binom{i-1+v}{i-1}\binom{m'-i+n'-v}{m'-i}$, by counting orders before and after the point $x_i$. Thus [Aires and Kahn, equation (12)](https://arxiv.org/pdf/2510.26134v1#page=8) gives

```math
\frac{p_{v-1}}{p_v}
 =\frac{1+(m'-i)/(n'-v+1)}{1+(i-1)/v}\qquad (j-H < v\le j).
```

The two fractions added to $1$ differ from $`u_{bc}`$ and $`u_{ab}`$, respectively, by at most

```math
\frac{1+104UD}{KD^2-104D}\le \frac1{20H}.
```

Indeed, their numerators are each one less than the corresponding index gap, and the denominators differ from the mean gaps by at most $2D+H+1\le104D$. If (7) fails, the ratios are all at least $1-1/(5H)$. Therefore $`p_{j-h}\ge(1-1/(5H))^h p_j\ge4p_j/5`$ for $0\le h\le H$, whence $p_j\le5/(4(H+1))$.

This upper bound holds for each central atom $k$ and each feasible pair of good endpoint values. A union bound for the two exceptional endpoints gives

```math
\Pr(|g_b-h_b|\le D)
 \le 0.02+(2D+1)\frac{5}{4(H+1)}<0.99,
```

contradicting (4). This proves (7).

If $t$ indices were selected, (7) implies $t\le2+10HU=O(\eta^{-1})$. By maximality there are at most $2Lt$ bad indices. If any exist, (5) absorbs the rounding in $L$, giving $L=O((M/N)\eta^{-2})$. Hence the number of bad indices is at most $C_3(M/N)\eta^{-3}$. Taking $C_1\ge2C_3/\mu$ makes this at most $\mu M/2\le |A|/2$, as required in (3).

## 2. Passing to arbitrary posets

We include the reduction from [Aires and Kahn, proof of Theorem 3.1](https://arxiv.org/pdf/2510.26134v1#page=5) to track the losses in (1). Assume $`\pi(P)>0`$. Choose an incomparable pair $(A,B)$ maximizing $|A||B|$, with $|B|\ge |A|$. Then $|B|\ge\sqrt{\pi(P)}$ by comparison with a point and all its incomparable points.

Let $C$ consist of points outside $A\cup B$ below a point of $A\cup B$, and let $D$ be the remainder outside $A\cup B\cup C$. Every relation between distinct parts starts in $C$ or ends in $D$. For example, if $`a<c<a'`$ with $a,a'\in A$ and $c\in C$, then $c$ is incomparable with every point of $B$, contrary to maximality. A relation from $A$ through $C$ to $B$ is already impossible. The same argument applies with $A,B$ exchanged, and $D$ is a filter.

First condition on the internal order of each of the four parts. Choose a middle point $a$ of $A$ and a middle point $b$ of $B$. Reverse the entire order for this conditional argument if necessary so $\Pr(b\prec a)\ge1/2$, interchanging the roles of $C,D$ under reversal. Rank variances are invariant under reversal. Now condition also on the internal orders of $X=C\cup A$ and $Y=B\cup D$. Each conditional law is uniform on two chains with all cross relations from $X$ to $Y$. With conditional probability at least $1/2$ over this second conditioning, $a$ and $b$ remain incomparable, since no relation $`b<a`$ can be imposed and the event $b\prec a$ requires incomparability.

In every such favorable rectangle take $A'$ to be the points of $A$ at or above $a$ and $B'$ the points of $B$ at or below $b$. They are incomparable and each retains at least half its original set. Their product is at least one quarter of the original maximum, which cannot increase under added relations. Also $|B'|\ge|A'|/2$. Thus (3) applies to $(A',B')$ with $\mu=1/4$ whenever $|B|/2\ge C_1\eta^{-3}$.

For an integer-valued variable with largest atom at most $\eta\le1/8$, the interval of radius $1/(8\eta)$ about its mean has probability at most $1/4+\eta$, so the variance is at least $c\eta^{-2}$ for an absolute $`c>0`$. In each favorable rectangle at least $|A|/4$ points of $A$ have that much conditional rank variance. Sum the law of total variance over $A$ through the two successive conditionings. The probability of a favorable rectangle is at least $1/2$, so

```math
|A|\sigma(P)^2\ge\sum_{x\in A}\mathrm{Var} f(x)
 \ge c |A|\eta^{-2}/8.
```

For sufficiently large $|B|$ take $\eta=(2C_1/|B|)^{1/3}$. This yields $\sigma(P)\ge c'|B|^{1/3}\ge c'\pi(P)^{1/6}$. Bounded $|B|$ is absorbed by the constant in (1).

## 3. Consequence for logarithmic rates

Since the rank of any point ranges over an interval of length at most $\pi(P)$ and $w(P)\le\pi(P)+1$, (1) gives

```math
\log(2+\max\{w(P),\sigma(P)\})=\Theta(\log(2+\pi(P))).
```

Thus the [proposed logarithmic rate](aires-extensions.md) transfers to $\pi(P)$ with the same exponents. The proof of (1) is independent of that rate.
