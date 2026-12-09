# Equality in the 1/3–2/3 conjecture through width three

Research addendum · 8 December 2026 · Proposed computer-assisted proof

For a finite poset $P$, let $p(s,t)$ be the probability that $s$ precedes $t$ in a uniformly random linear extension. Let $\delta(P)$ be the largest value of $\min(p(s,t),p(t,s))$ over distinct pairs, with value zero for fewer than two points. Write $E$ for the three-point order with a single relation. In an ordinal sum every point of each earlier block precedes every point of every later block.

**Proposed theorem.** For $P$ of width at most three, $\delta(P)\le 1/3$ if and only if $P$ is an ordinal sum of singletons and copies of $E$. Consequently every finite poset of width exactly three has $`\delta(P)>1/3`$.

Aigner proved the equality classification in width two. The argument below uses the counting reductions and certificates of our [width-three draft](../papers/width-three.pdf), Sections 1–6. It gives a strict inequality for each width-three poset. The [ten-point example](../related/README.md) refutes the proposed width-three bound $14/39$. The [9 December proof](../december-pass/balance/) obtains a uniform positive gap at width exactly three. The optimal size of the gap remains open. [Aigner (1985)](https://doi.org/10.1007/BF00333131) · [Sah, §1](https://arxiv.org/pdf/1811.01500)

## 1. Allowing equality in the majority comparisons

Assume $\delta(P)\le 1/3$. Orient each pair toward the later element, so $s$ beats $t$ when $p(s,t)\ge 2/3$. This tournament is transitive. In a directed triangle the expected number of its arrows respected by a random extension would be at least two. Every order respects at most two. Each edge would therefore have probability exactly $2/3$, so the three points would be incomparable. Every order on that antichain extends to a linear extension, including one respecting only one arrow. This contradicts the expectation bound.

A unique minimal point lies below every other point and can be removed as a singleton block. Suppose at least two minima remain. Use the last minimum $w$ in the majority order as in the draft. Let $S$ consist of the $h$ points beating $w$.

Three details justify the use of the original argument with weak majorities.

1. **Greatest element, Section 2.** In the draft's notation, $H\ge 2$ gives $z\le 1/6$ and $s\ge 2/3$. With at most one minimum of $T$ we would have $s\le z+1/3\le 1/2$. With two minima, $`t=re>0`$ and $`d>0`$. The same counts give $d(2+3t)\le1$ and $r\ge1/3+t(1+d)$. Multiplying the second bound by $1-d$ and using $r(1-d)=t+z$ gives $(1-2d)/6\le td^2$. The first bound gives $`d<1/2`$ and $`(1-2d)/6\ge td/2>td^2`$. This also justifies the later applications of this argument with a nonminimal pivot.
2. **Two maxima, Sections 3–4.** Replace each strict probability bound by its weak counterpart. In particular $B\le4/9$, and the five closed intervals for $32z$ still cover $z\le4/27$ in the exceptional case of size three. The 6,309 original linear certificates already use weak inequalities. Each gives a strictly negative coefficient on every variable, contradicting normalization.
3. **Two successors, Section 5.** The rows for minority probabilities already use $`R_{st}\ge0`$. The coefficient of $E_D^2$ in each certified quadratic is strictly negative, and $`E_D>0`$. The greatest-element cases use item 1. The original 354 quadratic certificates thus work for weak majorities.

Items 1 and 2 imply $h=1$. There are exactly two minima, say $b,a$, in that majority order, with $w=a$. The sole point before $a$ in majority order is $b$.

## 2. Three equally likely beginnings

Write $D(i)$ for the strict predecessors of $i$. Let $X$ consist of points with $`D(i)=\{b\}`$. Immediately after an initial $b$, the choices are $a$ and the members of $X$. Width gives $|X|\le2$ and item 3 excludes two.

Let $`[v]`$ be the probability that the extension begins with the word $v$. Since $b,a$ are the only minima, $`[b]=p(b,a)\ge2/3`$. Swapping the first two elements gives $`[ba]=[ab]\le[a]\le1/3`$. Hence $X$ is nonempty. Write $`X=\{x\}`$. Since $a$ beats $x$,

```math
2/3\le [b]=[ba]+[bx]\le [a]+p(x,a)\le 1/3+1/3.
```

Consequently $`[ab]=[ba]=[bx]=1/3`$ and $`[a]=[ab]`$. Every start with $a$ continues with $b$, because every legal finite prefix has positive probability. Thus $b$ is below every point except $a$ and itself.

The majority order begins $b,a,x$. Indeed, for each remaining point $y$, either $`x<y`$ or $`a<y`$, since the minima after deleting $b$ are $a,x$. In the second case $y$ can precede $x$ only on $ab$ or $ba$, and the legal prefix $bax$ has positive probability. Thus $`p(y,x)<2/3`$, forcing $x$ to beat $y$.

## 3. Either a block splits off or two successor types occur

Set $`R=P-\{b,a,x\}`$ and $M=e(R)$, where $e$ counts linear extensions. By the equal prefix probabilities,

```math
e(P-\{b,a\})=e(P-\{b,x\})\ge M.
```

On the left, taking $x$ next accounts for $M$ extensions. The count exceeds $M$ exactly when some point has predecessor set $`\{b,a\}`$. On the right, taking $a$ next accounts for $M$, and the excess is positive exactly when some point has predecessor set $`\{b,x\}`$.

If both counts equal $M$, every minimum of $R$ lies above all three initial points. Then $P=E\oplus R$. Otherwise both exclusive predecessor sets occur. Each minimum of $R$ has one of the three predecessor sets

```math
\{b,a\},\quad \{b,x\},\quad \{b,a,x\}.
```

List these minima in their relative majority order. Width permits two or three entries. There are two words of length two and $3^3-2\cdot2^3+1=12$ of length three containing both exclusive types.

For these 14 initial cases apply Section 5 of the main draft with initial majority segment $L=(b,a,x)$ and frontier $C=\min R$. The hypotheses for the exit variables hold because $L$ is an ideal and every exterior point is above a member of $C$. The same advance rule enumerates every legal continuation. The [certificates](weights.json) close the trees with 81 quadratic combinations, 11 advances and two applications of item 1. The verification uses only the ordinary weak majority rows, so it even permits arbitrary prefix probabilities at these roots.

Only the block case survives. Linear extensions of an ordinal sum concatenate independently, so every comparison probability in $R$ is preserved. Induction on the number of points proves the decomposition, including the empty sum. Conversely each copy of $E$ has three extensions, splitting each incomparable pair one against two. Comparisons between blocks are forced. Thus a sum containing $E$ has balance exactly $1/3$, and a sum of singletons is a chain. Every such sum has width at most two.

## 4. Reproduction and scope

From this directory run the following with Python 3.11 or later.

```bash
python3 -I -S -B check.py
```

The [driver](check.py) rechecks the original linear and fork certificates and then checks the new trees. It enumerates the roots by filtering words and independently by permuting a required pair with an optional third entry. The [coefficient checker](../verify/adaptive_check.py) constructs integer quadratic forms. The [second implementation](../verify/adaptive_replay.py) enumerates prefix words and recovers coefficients by evaluating at unit vectors and their pairwise sums. Both use the same certificate file. The final counts are 81, 11 and 2.

To regenerate candidate weights using SciPy and NumPy, call the existing [generator](../verify/adaptive_generate.py) on each initial case. The following optional command writes a separate candidate file.

```bash
python3 -B - <<'PY'
import json
from pathlib import Path
from check import initial_cases, check_level
from adaptive_generate import node

trees = [node(case) for case in initial_cases()]
counts = [0, 0, 0]
check_level(initial_cases(), trees, counts)
print(counts)
Path("candidate.json").write_text(json.dumps(trees))
PY
```

The exact checks establish the algebraic contradictions and coverage of the encoded case trees. The combinatorial reductions in this note and the main draft require independent mathematical review.

## 5. A consequence for the gold partition question

The later [gold partition draft](../related/gold/README.md) addresses all width-three cases. Peczarski asks for two comparisons chosen in advance such that $t_1+t_2\le t_0$ on every consistent path, where $t_i$ counts the remaining linear extensions after $i$ answers. The following observation connects this question to the width results. [Peczarski (2006)](https://doi.org/10.1007/s11083-006-9033-1) · [Gupta, §5](https://arxiv.org/pdf/2607.23926#page=10)

Take a first comparison whose smaller side has fraction $p$. If $p=1/2$, the inequality follows from $t_2\le t_1$. Otherwise the larger side contains at least two extensions. Let $Q$ be the order obtained by adding that larger-side answer and taking transitive closure. Choose the second comparison in advance to attain $q=\delta(Q)$. This works on both branches whenever

```math
(1-p)(2-q)\le1.
```

Indeed, the smaller branch gives $t_1+t_2\le2pt_0$. On the larger branch the two counts sum to at most $(1-p)(1+1-q)t_0$. The same comparison can be redundant on the smaller branch. In fact, the displayed condition is necessary for this first comparison as well, since even the best second comparison on the larger branch retains at least a fraction $1-q$ in the worst case.

* **Width at most three.** Adding a comparison preserves the width upper bound. The proposed width-three theorem gives $q\ge1/3$, so $p\ge2/5$ suffices. At the other endpoint, every equality example admits a gold partition directly. In one block $`b<x`$ with isolated $a$, compare $b$ with $a$, then $a$ with $x$. The larger branch splits its two local orders evenly.
* **All sufficiently large widths.** Put $c=(5-\sqrt5)/10$. The Brightwell–Felsner–Trotter theorem gives $q\ge c$ in any finite nonchain. Hence $p\ge (1-c)/(2-c)$ suffices. This threshold is strictly below $1/2$, so Aires’s large-width theorem implies the gold partition property for every sufficiently wide finite poset. This deduction uses only those two results. [Brightwell, Felsner and Trotter (1995)](https://doi.org/10.1007/BF01110378) · [Aires, Theorem 1](https://arxiv.org/abs/2609.30895)
