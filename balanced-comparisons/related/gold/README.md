# Gold partitions for posets of width at most three

**Research draft · 8 December 2026 · Proposed computer-assisted proof**

Let $P$ be a finite poset and let $e(P)$ count its linear extensions. All probabilities use the uniform extension. Write $u\prec v$ for precedence in that random order, $`u<v`$ for an imposed relation, and $D(v)$ for the full set of strict predecessors. An ideal contains every predecessor of each of its points.

**Claim.** If $P$ is a nonchain of width at most three, two comparisons can be specified in advance so that for every possible outcome sequence, the numbers of extensions left after zero, one and two answers satisfy $t_0\ge t_1+t_2$.

This is the width-three case of [Peczarski's Gold Partition Conjecture](https://doi.org/10.1007/s11083-006-9033-1). See also [Gupta, §§1.3 and 5](https://arxiv.org/pdf/2607.23926). An answer already forced at the second step leaves the count unchanged. A half split at the first step suffices by itself. The claim implies the ordinary balance bound since on the larger branch some second outcome has $t_2\ge t_1/2$. The proof below is independent of the earlier width-three certificates.

For prior work, [Fathi (version 23, Sections 1, 7 and 29–31)](https://doi.org/10.5281/zenodo.24357683) also formulates a gold certificate through two minority events as in (1) below, and reports gold for nonchains with no two disjoint three-element antichains. His Lemma 30.1 gives the common suffix probabilities used below. The [consolidated paper](../../manuscript/) gives precise references. The [literature notes](../README.md#earlier-work-on-width-three) compare the hypotheses.

The [proof audit](../../audit/README.md#gold-partition-theorem) gives a separate check of the case coverage, waiting argument and strict inequalities.

## 1. What failure would imply

Assume a counterexample. There are no ties. Orient every pair in its majority direction. For any two minority events $A,B$, including repeats, we have

```math
\Pr(A)+\Pr(A\cup B)<1. \qquad \text{(1)}
```

Indeed ask the comparison with larger minority mass $m$ first. Its small side works with any second comparison because $`2m<1`$. On the large side the other minority accounts for at most $m$. Failure forces the outcome with neither minority to have mass greater than $m$. This proves (1) in either order.

The majority tournament is transitive. In a directed triangle at least one edge must fail in each extension. Choose the largest minority $A$, of mass $m\ge1/3$, and call the others $B,C$. The events avoiding $A,B$ and avoiding $A,C$ are disjoint, since no order respects all three edges. Each has mass greater than $m$ and their sum is at most $1-m$, impossible. Thus there is a **majority order**, a linear extension of $P$.

For $p=\Pr(A)$ and $s=1-p$, put $K_0=\max(1/2,p/s)$. Then

```math
\Pr(B^c\mid A^c)>K_0. \qquad \text{(2)}
```

Indeed the mass avoiding both exceeds $p$ and also exceeds $\Pr(B)$, hence exceeds the mass of $B\setminus A$. For a forced majority this bound holds directly.

## 2. Two correlation facts

Here are derivations from the standard FKG inequality. The order polytope of a poset $Q$ consists of times in $`[0,1]`$ increasing along all relations. Its volume is $V(Q)=e(Q)/|Q|!$ by partition into ordering simplices. Uniform times give a uniform extension independent of the sorted values. Uniform measure on a full-dimensional bounded region closed under coordinatewise minimum and maximum, cut out by the difference inequalities used below, is positively associated. Apply finite FKG on successively finer product grids with the indicator of the region, then take Riemann limits. The functions below have discontinuity sets of measure zero.

* **Common pivot (Shepp's XYZ inequality).** Events $w\prec u_i$ have joint probability at least the product of their probabilities, also after imposing any consistent additional relations. Use coordinates $r=-t_w$ and $v_i=t_i-t_w$ for $i\ne w$. The constraints $-1\le r\le0$, $r\le v_i\le r+1$ and the order inequalities with $v_w=0$ are closed under both operations. The Jacobian has absolute value one and each event is increasing. Apply association repeatedly.
* **Fishburn inequality.** For two filters (upward-closed sets) $U,W$,
  $V(U\cup W)V(U\cap W)\ge V(U)V(W)$, where $V(\cdot)$ denotes volume. Conditional on times in their intersection, the two differences have no cross relations. The available volumes for these differences are increasing functions of the intersection times, since all cross constraints give upper bounds. Association proves the inequality. The same holds for ideals by duality. Replacing volumes by counts preserves the inequality since $`|U\cup W|!\,|U\cap W|!\ge |U|!\,|W|!`$.

In particular for two distinct minima $u,v$ of an $n$-point order $Q$,

```math
e(Q)e(Q-\{u,v\})\ge \frac{n}{n-1} e(Q-u)e(Q-v).
```

Thus deleting another minimum increases the first probability of $u$ by at least the factor $n/(n-1)$. Use the dual for maxima. See [Shepp](https://projecteuclid.org/euclid.aop/1176993791) and [Virtanen, §2](https://arxiv.org/pdf/2610.25227#page=4) for the correlation results.

## 3. How late can a pivot occur?

For a pivot $w$ let $S$ be all points earlier in majority order, and $T$ all later points incomparable with $w$. Write $H$ for the probability that $w$ precedes all of $T$. For $g\in S-D(w)$ put

```math
p=\Pr(w\prec g),\quad s=1-p,\quad
G_g=\Pr(g\prec w,\ w\text{ precedes all of }T).
```

Let $m=|\min T|$. The minima form an antichain with $w$, so $m\le2$. Conditional on $g\prec w$ we have the uniform law with that relation imposed. Apply (2) to the minima, then the common-pivot inequality. For $`m>0`$ this yields $`G_g>sK_0^m`$. For $m=0$ we have $G_g=s$. Thus in all cases

```math
G_g>sK_0^2,\qquad
G_g>\max(s/4,p/2,1/6),\qquad G_g>H/3. \qquad \text{(3)}
```

For the middle inequality use $K_0^2\ge (p/s)/2$, and either $s\ge2/3$ or $p\ge1/3$. For the last use $`H-G_g\le p<2G_g`$. If $m\le1$ we also have $`G_g>\max(s/2,p,1/3)`$.

### A cutoff with a common lower set

Suppose $S$ is the disjoint union of an ideal $B$, a set $J$ of $d=0$ or $1$ predecessors of $w$, and a nonempty set $R$ incomparable with $w$. Require every element of $R$ to be above all of $B$. For $x$ maximal in $R$ put $\beta=|R|\Pr_R(x\text{ last})$. We claim

```math
G_x/H\le\frac{d+1}{\beta+d+1},\qquad
\beta<2(d+1),\qquad |R|<4(d+1). \qquad \text{(4)}
```

First take an ideal $I$ of $R$ containing $x$, with $j=|I|$. Under its uniform order-polytope law the time $T_x$ satisfies, for positive integers $k$,

```math
\mathbb E_I T_x^k\ge\frac{\beta}{\beta+k}.
```

Delete maxima outside $I$ successively. The factorial inequality gives $\Pr_I(x\text{ last})\ge\beta/j$. The largest time has moment $j/(j+k)$. Conditional on its label and value, the other times rescaled by it are uniform on the smaller polytope. Induction gives the lower bound

```math
\frac{j}{j+k}\left[\frac{\beta}{j}+
\left(1-\frac{\beta}{j}\right)\frac{\beta}{\beta+k}\right]
=\frac{\beta}{\beta+k}.
```

If $x$ is necessarily last this follows from $j\ge\beta$.

On the event counted by $H$, stop just before the first point outside $`S\cup\{w\}`$, or at the end. Equivalently the stopped prefix contains $w$, since no successor can precede it. Given its set, every order of the prefix has the same completions with this stopping rule. If $x$ is missing there is no contribution to $G_x$. Otherwise the prefix contains $B$ and $J$. Condition further on the exact word through the last element of $B$, taking the empty word if $B$ is empty. No point of $R$ has yet appeared. If $w$ has appeared the desired event fails. Otherwise the remaining prefix has the uniform order on an ideal $I$ of $R$ containing $x$, together with $w$ and $d'\le d$ remaining predecessors in $J$.

In this order write $u$ for the time of $w$ and $t$ for the times on $I$. Integrating out a remaining predecessor by setting its time to $ur$ gives density proportional to $u^{d'} f(u,t)$ relative to independent uniform $u$ and uniform order-polytope times on $I$. Here $f=1$ if $d'=0$. Otherwise $f$ is the length of the set of $`r\in[0,1]`$ with $ur\le t_i$ for each successor $i$ of that predecessor in $I$. It decreases weakly in $u$ and increases weakly in $t$. For fixed $t$ the chance that $`u>t_x`$ is at most $1-t_x^{d'+1}$ by the opposite monotonicities. The marginal weight of $t$ is increasing, so by association the weighted mean of this decreasing bound is at most its unweighted mean. The moment estimate gives at most $(d'+1)/(\beta+d'+1)$. Averaging proves the first part of (4).

Now (3) gives the strict bound on $\beta$. There are at most two maxima of $R$, since each is incomparable with $w$. Their $\beta$ values sum to $|R|$, proving (4).

## 4. The three initial possibilities

Remove successive unique minima. Each is a forced singleton prefix, so failure persists and a nonchain remains. Choose the last minimum $a$ in majority order as pivot. Here $B=J=\varnothing$ and $R=S$, so $1\le |S|\le3$ and every maximal rate $\beta$ is strictly below two. A greatest element is impossible if $|S|\ge2$. For size three there are at most two maxima. A two-point chain with an isolated point has rate two at the chain top. This leaves just one bottom below two maxima. Therefore the longer possible initial segments are

* $b,x,a$ with three minima, or
* $b,x,y,a$ with minima $b,a$ and $`D(x)=D(y)=\{b\}`$.

If $|S|=1$, the order starts $b,a$ with exactly these minima. After $b$ the choices are $a$ and at most two points with sole predecessor $b$. Write $`[v]`$ for the probability of the initial word $v$. We have $`[ba]=[ab]\le[a]`$ by swapping, and $`[a]<1/2`$. With no other choice this contradicts $`[b]>1/2`$. With only one other choice $x$, we get $`1\le2[a]+\Pr(x\prec a)`$. But $a$ beats $x$, and the minority events $a\prec b$ (equivalent to starting with $a$) and $x\prec a$ are disjoint. This contradicts (1). Thus the third possibility is

* $b,a$ with $`D(x)=D(y)=\{b\}`$, where $x$ beats $y$. Other points could occur between $a$ and $x$ or between $x$ and $y$.

## 5. Enumerating only the necessary information

A state records a full initial segment $L$ of majority order, followed by $C=\min(P-L)$ in its relative majority order. The set $M=L\cup C$ is a marked ideal. All predecessor sets in $M$ are known. Every exterior point lies above a member of $C$. Only the first member of $C$ is guaranteed to be next.

To advance, move the first member $g$ of $C$ into $L$. Keep the other members. Introduce zero or more new minima up to the width limit of three. Each has as predecessors an ideal of the enlarged $L$ containing $g$, since it has just become minimal. Enumerate all such choices independently, labelling new points in their relative majority order, and all interleavings preserving the two internal orders. This covers every continuation, even if some generated states are impossible.

For each longer start in §4 advance twice, retaining precisely the states consistent with that specified start. The initial states are $L=\varnothing,C=bxa$ and $L=b,C=xya$. This gives 24 states in total. For the third possibility start at $L=b,C=axy$. The second certificate file says when to advance and when to close a branch. The verifier regenerates all children and requires a proof for every child. There is no assumed depth cutoff on $P$.

## 6. The three prefix censuses

For some branches we can exclude a delayed pivot without knowing any more of the poset. Use a word of predecessor masks to describe $S$ in majority order. The first position is bit zero. Write $bax$ for the set of those letters when specifying a predecessor set. Lowercase letters below have the meanings assigned by the branch, so the pivot varies.

| Code | Initial segment of $S$ | Pivot and predecessors | $B$ | $J$ | Maximum size of $S$ | Surviving words |
| --- | --- | --- | --- | --- | ---: | ---: |
| Y | $bax$ | $D(y)=b$ | empty | $b$ | 8 | 4 |
| W | $baxyt$, $D(t)=bax$ | $D(w)=a$ | empty | $a$ | 8 | 4 |
| W | $baxyt$, $D(t)=bax$ | $D(w)=ba$ | $b$ | $a$ | 9 | 5 |
| Z | $baxyw$, $D(w)=D(t)=bax$ | $D(z)=by$ | $bax$ | $y$ | 11 | 51 |
| Z | same | $D(z)=bay$ | $bax$ | $y$ | 11 | 95 |

Here $D(x)=D(y)=b$, and in Z the order puts $w$ before $t$. For W with $D(w)=ba$, after $ba$ the three minima $x,y,w$ exhaust the available choices. Every remaining point is above $b$. For Z, after $baxy$ the three minima $w,t,z$ exhaust the choices. Any point after this segment but earlier than $z$ is one of $w,t$ or above one of them. Hence it is above all of $bax$. In every row $R=S-(B\cup J)$ satisfies (4), so $|R|\le7$. In the last two rows $a$ or $x$ may be incomparable to $z$ even though it is included in $B$. The argument conditions on having consumed $B$ and does not require $B\subseteq D(z)$.

The first mask word is $(0,0,1)$ in Y and $(0,0,1,1,7)$ otherwise. Generate longer words by adjoining any nonempty ideal of the preceding word as a predecessor mask, containing $B$. Only $a,b$ can be minimal. Among earlier points incomparable with the pivot and outside the proposed mask, every two must be comparable, or there would be a four-element antichain with the new point and pivot. This test is only necessary. Allowing spurious words is safe. The Z enumeration can omit requirements on the position of $t$, giving a superset.

**Exact slot test.** Write $v$ for the pivot and $D=D(v)$. For each ideal $I$ of $S$ containing $D$, consider the stopped prefix $`I\cup\{v\}`$ of §3. If $J'$ is the set preceding $v$ within this prefix, the number of orders is $e(J')e(I-J')$ for each ideal $D\subseteq J'\subseteq I$. Sum these numbers to obtain $N_I$ and sum those with $g\in J'$ to obtain $`N_{Ig}`$ for each maximal point $g$ of $S$ outside $D$. There are one or two such points. Conditional on this stopped set the chance of $g\prec v$ is $`N_{Ig}/N_I`$.

By (3) a common mixture must make every coordinate of the vectors $`(3N_{Ig}-N_I)_g`$ strictly positive. Rescaling each vector by the positive $N_I$ does not affect existence of such a mixture, since one can reweight and renormalize. A vector with no qualifying maximum has all coordinates negative and can be discarded. With two coordinates either a single vector works, or a segment joining $(x,y)$ and $(z,t)$ with $`x,t>0`$ and $y,z\le0$ works exactly when $`xt>yz`$. To see sufficiency of segments, extend a ray from zero through a feasible point to the outer boundary of the convex hull, where a point lies on a vertex or edge. This also covers a lower-dimensional hull.

[The census](census.py) applies this test at every size, continuing to extend even failed words. The Y tails after the starting word are empty, $(2)$, $(2,10)$ or $(3)$. The W tails are empty, $(9)$, $(11)$ or $(13)$, with $(9,41)$ also possible for $D(w)=ba$. The Z words are computed at runtime.

A census leaf is valid only if no surviving word can describe the earlier points. The known initial segment before the pivot stays fixed. Earlier members of the frontier must appear in their relative order with precisely their recorded predecessor sets. Every unmarked position must lie above a marked frontier point. When the pivot is already in the fixed segment or first on the frontier, its earlier set is exact. The independent replay tests this criterion directly for all three types. The main verifier uses the displayed short lists for Y and W, and tries all increasing placements for Z. For example, the two-point W tail has its second point above the first, so the second cannot be marked without the first.

## 7. Polynomial certificates for the other leaves

### Prefix variables

For each ideal $I$ of the marked set $M$ define $F_I=e(P-I)/e(P)$, the probability of **one specified legal ordering** of $I$ as the initial word. With $`I+j=I\cup\{j\}`$ and $A_I=\min(M-I)$ put

```math
E_I=F_I-\sum_{j\in A_I} F_{I+j}.
```

Thus $E_I\ge0$ counts probability per fixed word of leaving $M$ immediately after it, including termination. In particular $`E_M=F_M>0`$. If $I$ misses $C$, no exterior choice is available. Also, if any marked ideal $J'\supseteq I$ has three available marked choices, an exterior point available after $I$ would still be available after $J'$, violating width. Set these two kinds of $E_I$ to zero. All other ideals are called active. The recursion expresses every $F_I$ as an integer linear form in active $E$ variables. In particular $F_\varnothing=\sum_I e(I)E_I=1$.

For ideals $I,J'$ we use Fishburn on their complementary filters to obtain

```math
F_{I\cap J'}F_{I\cup J'}-F_I F_{J'}\ge0.
```

This includes the two-choice case. For $j\in A_I$ we also have $`F_I E_{I+j}-F_{I+j}E_I\ge0`$. Indeed, the chance of each currently available exterior point coming first cannot decrease upon deleting $j$. Summing gives the assertion, including any newly available exterior choices or termination.

### Witnessed and unresolved outcomes

For $s,t$ incomparable in marked majority order with $s$ earlier, the edge $(s,t)$ denotes the minority $t\prec s$. An exit word witnesses it if $t$ occurs before $s$, including $t$ present and $s$ absent. For an event list $\mathcal K$ let $v_I(\mathcal K)$ be the number of words of $I$ witnessing none. Compute it by peeling a maximal last letter, disallowing removal of $t$ when the corresponding $s$ is absent. Equivalently enumerate all words. The mass already witnessing at least one listed event is

```math
Q(\mathcal K)=\sum_I (e(I)-v_I(\mathcal K))E_I .
```

For each ordered pair of minority events $A,B$, including equal events, (1) gives the strictly positive linear row

```math
R_{AB}=F_\varnothing-Q(A)-Q(A,B)>0.
```

Select one of the two events $Z=(t\prec s)$ and let $Z'$ be the other. Retain active sets $I$ with both letters absent and $D(t)\subseteq I\cup D(s)$. For such sets define

```math
m_I=\mathbf1_{\{Z=A\}}e(I)+v_I(Z'),
```

and set $m_I=0$ elsewhere. If any weight is positive put $`J_0=D(s)\cup\bigcap_{m_I>0} I`$. This is an ideal omitting $s,t$ with $D(t)\subseteq J_0$. We impose

```math
R_{AB}F_{J_0}-F_{J_0+t}\sum_I m_I E_I\ge0. \qquad \text{(5)}
```

To justify (5), reveal the first exterior letter following a retained exit word, then wait until all predecessors of $s$ have occurred. The exterior letter cannot be $s$ or $t$. Stop immediately after that letter if the predecessors were already present. If $t$ has occurred by then it precedes $s$. Otherwise the consumed set contains $J_0$ and omits $s,t$. At this stopping history the suffix is uniform. Since $t$ was available after $J_0$, deleting the additional consumed points can only increase its first probability from $`F_{J_0+t}/F_{J_0}`$. Thus this ratio is a lower bound for eventual success on every retained word. If $Z=A$, success adds a missing count for $A$. If the other event had no witness it also adds a missing count for the union. When $A=B$ this correctly adds two counts. Each choice of $Z$ gives a separate inequality, without adding the two lower bounds for the same union. This proves (5).

### Additional strict rows for the third start

For a pivot $w$ in $L$ or first on $C$ its earlier set $S$ is fully known. For $g\in S-D(w)$ the exact mass in (3) is

```math
G_g=\sum_{I\subseteq S,\ g\in I,\ D(w)\subseteq I} e(I)F_{I+w},
```

over ideals, by specifying the set before $w$. No exterior point can belong to this set on the counted event. All minima of $P-S$ are marked, since every unmarked point is above a member of $C$ outside $S$. Hence $m=|A_S|-1$.

Use the strict rows $`6G_g>1`$, $`4G_g>s`$, $`2G_g>p`$ from (3). For $v=1/2,2/3,3/4,1$, use also

```math
G_g>p^2/(1-p)\ge(2v+v^2)p-v^2
```

by expanding $(p-v(1-p))^2$. When $m\le1$ add $`3G_g>1`$, $`2G_g>s`$, $`G_g>p`$. In these linear rows replace $p,s$ on the right by their witnessed lower bounds and the constant one by $F_\varnothing$. Clear denominators. All resulting differences remain strictly positive.

### Verification and conclusion

Each polynomial leaf supplies a list of nonnegative integer multipliers with row indices. The rows are the quadratic inequalities above followed by each strict linear row multiplied by each active $E_I$. The two verifiers construct the rows in the same deterministic order. The certificates were found by computational search. Replaying a proof requires neither the search procedure nor a numerical optimizer. Every resulting sum has all coefficients nonpositive after collecting like monomials. In addition, either the coefficient of $E_M^2$ is negative, or a strict linear row multiplied by $E_M$ has a positive multiplier. The former makes the sum negative despite its nonnegative summands, and the latter makes it positive despite its nonpositive coefficients. Either is impossible.

Run from this directory with Python 3.11 or newer. Only the standard library is used.

~~~sh
python3 -I -S -B check.py
python3 -I -S -B replay.py
~~~

| File | Role |
| --- | --- |
| [check.py](check.py) | Recurrences on ideals and collected monomial coefficients |
| [replay.py](replay.py) | Independent enumeration of marked words, direct event counts, ordered coefficient matrix and full placement tests |
| [census.py](census.py) | Exhaustive enumeration in §6 for the first checker |
| [gold_weights.json](gold_weights.json) | 24 certificates for the longer starts |
| [fork_weights.json](fork_weights.json) | Tree for the third start, including 66 advances, 417 polynomial leaves and 34 Y, 68 W and 81 Z exclusions |

Both runs passed. The certificate tree has no unresolved leaves. Together with §§1–6 this yields the proposed contradiction for every finite nonchain of width at most three. The verifiers use the same certificate files. They implement the census separately. The replay counts orders by deleting the last letter, with and without the additional relation $`g<v`$. It tests feasibility by looking for a separating nonnegative normal whose coordinates sum to one. In two dimensions this amounts to intersecting closed intervals. Direct comparison gave identical sets of surviving words in all five rows. The analytic reductions, the translation into inequalities and the code remain subject to independent review. This is not a proof-assistant formalization.
