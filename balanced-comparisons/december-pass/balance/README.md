# A uniform gap above one third at width three

Research note, 9 December 2026. This proof uses the direct and equality certificates in [the width-three release](https://github.com/long-mathematics/sorting-theory/releases/tag/width-three-v1.0.0), whose underlying arguments appear in [Long, Sections 3–4](https://hexagonmath.org/2612.00793v1). The result strengthens the pointwise strictness in that paper. The new arithmetic check is [margins.py](margins.py). The mathematical review of this argument is AI-assisted.

**Theorem.** There is an absolute positive number $`\eta`$ such that every finite poset of width exactly three has a comparison whose two orientations each have probability at least $`1/3+\eta`$ in a uniform random linear extension.

For a finite poset $`P`$, let $`\delta(P)`$ be the largest smaller-side probability of any comparison. Write $`\pi(P)`$ for the maximum number of partners incomparable with one element. The quantitative intermediate result is that for every integer $`D\ge2`$ and every width-three poset with $`\pi(P)\le D`$,

```math
 \delta(P)>\frac13+\gamma(D),\qquad
 \gamma(D)=\frac{1}{100(D+1)^{2D+24}}.
```

By Aires's Theorem 3 there is an absolute integer $`D\ge2`$ such that $`\pi(P)>D`$ implies $`\delta(P)>2/5`$. Taking $`\eta=\min(1/15,\gamma(D))`$ proves the theorem from the intermediate result. The argument supplies a formula given a degree bound and uses the existence of a threshold in Aires for the global constant. [Aires, Theorem 3](https://arxiv.org/pdf/2609.30895#page=2)

**Consequences and scope.** Combining the theorem with Sah's Theorem 1.4 gives a qualitative gap above one third for all finite posets of width at most three outside the ordinal sums of singletons and the three-point order with one relation. The ten-point example in Section 4.1 of the width-three paper gives the upper bound $`1/51`$ on a universal improvement for width exactly three. Determining the optimum, the proposed numerical gap near 0.348843, and whether there is a gap at arbitrary width remain open here. At larger widths the degree reduction alone permits connected orders of unbounded size. [Sah, Theorems 1.4 and 1.5](https://arxiv.org/pdf/1811.01500) · [Peczarski](https://doi.org/10.1080/10586458.2017.1368050)

## Two elementary bounds for bounded degree

Put $`q=1/(D+1)`$. Every legal prefix of length $`k`$ has probability at least $`q^k`$. In fact, if $`x`$ is minimal, every extension after deleting $`x`$ has an insertion slot for $`x`$ in first position. There are at most $`D+1`$ legal slots, since every point placed before $`x`$ is incomparable with it. Thus its first probability is at least $`q`$. After a legal prefix the remaining extension is uniform on an induced poset with degree still at most $`D`$. Multiplication proves the bound. This also applies after removing any ideal.

The strict majority tournament of a finite poset with $`\pi(P)\le D`$ and $`\delta(P)<1/2`$ obeys the following alternative. Either it is transitive or

```math
 \delta(P)\ge 1/3+1/(2D+1)! .
```

A nontransitive tournament contains a directed triangle. Its labels are pairwise incomparable. Indeed if $`x<y`$, the event that $`y`$ precedes $`z`$ implies that $`x`$ precedes $`z`$, precluding a cycle using the edge from $`x`$ to $`y`$.

Write $`d_x`$ for the number of strict predecessors of $`x`$. Its position in every extension is between $`d_x+1`$ and $`d_x+D+1`$. For incomparable $`x,y`$, each predecessor of $`x`$ outside the predecessor set of $`y`$ is incomparable with $`y`$, hence $`|d_x-d_y|\le D`$. All three labels in the triangle therefore occupy a common, fixed interval of at most $`2D+1`$ ranks. Condition on the ordered word outside this interval. All linear extensions on the remaining labels are equally likely there. Every order of the three antichain labels extends to one of these extensions. Consequently each of the six orders has conditional probability at least $`1/(2D+1)!`$. Exactly three of them respect only one triangle edge and the others respect two. The expected number respected is at least $`3(1-\delta(P))`$ and at most $`2-3/(2D+1)!`$, proving the assertion.

## Reduction and greatest-element cases

Every finite poset is an ordinal sum of indecomposable ones, by successive splitting at nontrivial ordinal-sum cuts. The width and the balance constant are the maxima of those of its summands, since uniform extensions concatenate independently. We may pass to an indecomposable summand of width three with degree at most $`D`$.

Suppose its balance constant is at most $`f=1/3+\varepsilon`$, where $`\varepsilon=\gamma(D)`$. Throughout the proof $`q\le1/3`$. The arithmetic-geometric mean inequality gives $`(2D+1)!\le(D+1)^{2D+1}`$, so the preceding lemma gives a transitive majority order extending the poset. Each minority event has probability at most $`f`$, and each majority event has probability at least $`1-f`$. A unique least element would be an ordinal summand, so there are at least two minima.

We first bound the perturbation allowed by the greatest-element argument of [Section 3.1](../../manuscript/main.tex). In its notation $`S`$ is the initial majority segment preceding a pivot $`w`$, with size $`h`$. Suppose $`S`$ has a greatest element $`g`$ incomparable with $`w`$, and that the mean trailing length after the predecessors of $`w`$ in $`S`$ is at least two. Let $`r`$ be the mass of the initial set $`S`$, $`z`$ its mass when immediately followed by $`w`$, and $`s=\Pr(g\prec w)`$. Inserting $`w`$ earlier gives $`2z\le f`$, and $`s\ge1-f`$.

With at most one incomparable exit after $`S`$, the count $`s\le z+f`$ forces $`f\ge2/5`$, which exceeds our $`f`$. Otherwise let $`d,e`$ be the two exit probabilities after deleting $`S`$, labeled as in the greatest-element proof, and set $`t=re`$. The same disjoint event counts give

```math
 d(s+t)\le f,\qquad s-r+t(1+d)\le f,\qquad r(1-d)=z+t .
```

The first yields $`d(2+3t)\le1+6\varepsilon`$ since $`d\le1`$. From the second, $`r\ge1/3-2\varepsilon+t(1+d)`$. Multiply by $`1-d`$ and use $`z\le1/6+\varepsilon/2`$ to obtain

```math
 td/2-\varepsilon\le (1-2d)/6\le td^2+(5/2)\varepsilon .
```

Consequently $`td(1/2-d)\le(7/2)\varepsilon`$. The first inequality also gives $`1/2-d\ge(3/2)td-3\varepsilon`$. Combining them and using $`td\le1`$ yields $`3(td)^2\le13\varepsilon`$. But $`r\ge q^h`$ by the prefix bound and $`d,e\ge q`$, so this would require

```math
 \varepsilon\ge (3/13)q^{2(h+2)} .
```

For the first pivot, the last minimum in majority order, every preceding label is incomparable with it, so $`h\le D`$. At the later greatest-element leaves, all predecessors of the pivot belong to the marked initial segment. There are at most ten marked points (see the computation below), and all other points preceding it in majority order are incomparable with it. Hence at every use $`h\le D+10`$, which excludes the displayed alternative by the definition of $`\varepsilon`$.

## The two-maxima linear certificates

If at least two points precede the last minimum, then either the preceding greatest-element argument applies, or there are two maximal points in its preceding segment. In the latter case use the nine nonnegative variables and the box certificates of [Sections 3.2–3.3](../../manuscript/main.tex). Normalize as there so $`r+B+U+V=1`$. Every original row at $`1/3`$ takes value at least $`-\varepsilon`$ at the hypothetical configuration. Indeed the only changes are to upper bounds on minority events. In the ordered list in [the checker](../../verify/check.py) the entries containing the homogeneous constant $`f`$ each contain it once with coefficient one. The combinatorial identities, disjoint counts, rank estimates and choices of relaxed box endpoints hold at the new threshold. In the exceptional three-point shape, adding the two minority rows and using $`2(C+G)\le B`$ gives $`B\le4f/3`$. Thus $`32z\le32B/3\le128 f/9<5`$, so the same five closed buckets cover the parameter.

At a leaf let $`W`$ be the sum of the nonnegative row weights, and let $`c_j`$ be the coefficients of the original weighted combination in the nine variables. The minimum of $`-\max_j c_j/W`$ over all 6,309 leaves equals $`1/7{,}200{,}072`$. Since the sum of all nine variables is at least one, the weighted expression is at most $`-W/7{,}200{,}072`$ but at least $`-\varepsilon W`$, a contradiction. It follows that exactly one point precedes the last minimum. The majority order starts with the two minima $`b,a`$.

## The quadratic certificates

The ordinary fork and the possible equality continuations use the same quadratic row construction. At any such leaf let $`M`$ denote the marked ideal and $`E_I`$ the mass per fixed prefix order of leaving $`M`$ immediately after the marked ideal $`I`$. In particular $`E_M`$ is the probability of a fixed legal order of $`M`$ as a prefix, hence $`E_M\ge q^{|M|}`$. Write $`F_I`$ for the probability of a fixed prefix order of $`I`$. Every old weighted row, before multiplication by its certificate weight, takes value at least $`-3\varepsilon`$:

- The two deletion inequalities retain their nonnegative signs.
- For each minority tally $`A`$ before exit, $`R=1-3A`$ belongs to $`[-3\varepsilon,1]`$. Each product $`R R'`$ and $`R E_I`$ is at least $`-3\varepsilon`$, since all $`E_I`$ belong to $`[0,1]`$.
- In a waiting row, the witnessed minority mass together with the extra disjoint mass after exit is at most $`f`$. In [equation (3.9)](../../manuscript/main.tex) replacing $`1/3`$ by $`f`$ therefore adds $`3\varepsilon F_{H'}`$ to the left. Since $`F_{H'}\le1`$, the original row is at least $`-3\varepsilon`$. The stopping and deletion arguments give the same lower bound on the extra mass.

Let $`W`$ again count total weight. The coefficients are integers, all nonpositive. In units of $`W`$, the absolute value of the coefficient of $`E_M^2`$ is greater than $`1/6`$ at all 435 polynomial leaves. Every leaf has $`|M|\le10`$. The weighted expression therefore lies below $`-Wq^{20}/6`$ and above or equal to $`-3W\varepsilon`$, which is impossible. Greatest-element leaves have already been excluded. Each advance uses only structural facts about the actual majority order, so the branching rules are unchanged. Applied at the ordinary two-minimum fork this rules out two additional minimal choices after $`b`$.

## Detecting the equality block

Write $`[u]`$ for the probability of the specified prefix $`u`$. We have $`[b]\ge1-f`$ and $`[ba]=[ab]\le[a]\le f`$. With zero further choices after $`b`$ this is impossible. Hence just one other choice $`x`$ occurs, with sole predecessor $`b`$. Since $`a`$ precedes $`x`$ in majority order, $`[bx]\le f`$. Thus

```math
 [ba]=[b]-[bx]\ge1-2f,\qquad [a]-[ab]\le3\varepsilon .
```

Any allowed alternative to $`b`$ immediately after $`a`$ would have mass at least $`q^2>3\varepsilon`$. Hence $`b`$ is the unique minimum after $`a`$, and all remaining points lie above $`b`$. Now $`[a]=[ab]=[ba]`$ and $`[bx]=1-2[a]`$. Since $`[bx]\le f`$ and $`[a]\le f`$, we have $`|[ba]-[bx]|=|3[a]-1|\le3\varepsilon`$.

The third point in majority order is $`x`$. Every other remaining $`y`$ lies above $`a`$ or $`x`$. In the former case the event $`y\prec x`$ can occur only on starts $`ab`$ or $`ba`$ and excludes the legal prefix $`bax`$. It has probability at most $`2f-q^3<1-f`$. Thus $`x`$ beats $`y`$ in either case.

Let $`T=P-\{b,a,x\}`$. A minimum of $`T`$ has predecessor set $`ba`$, $`bx`$ or $`bax`$. Every extension beginning $`bax`$ corresponds by swapping its second and third letters to one beginning $`bxa`$, of equal probability. The difference $`[ba]-[bx]`$ is therefore exactly the difference between the two masses that ask for an alternative third letter on $`ba`$ and on $`bx`$. A positive alternative mass is at least $`q^3`$. The bound $`|[ba]-[bx]|\le3\varepsilon<q^3`$ shows that either both exclusive predecessor types occur or neither does. In the first case the frontier after $`b,a,x`$ is one of the 14 equality roots. Its quadratic or greatest-element leaves have already been excluded. In the second case the initial three points form an ordinal summand of width two. The whole order has width three and is indecomposable, a contradiction. This completes the proof.

## Reproducing the exact margins

Run the following command from this directory with Python 3.11 or later. It uses the released row constructors, checks every coefficient sign, reconstructs the absolute diagonal coefficients and includes every prescribed child. These calculations are additional to the independent certificate replays in the release.

~~~sh
python3 -I -S -B margins.py
~~~

| Certificate family | Weighted leaves | Greatest-element cases | Maximum marked size at leaves | Minimum coefficient margin per unit total weight |
| --- | ---: | ---: | ---: | --- |
| Linear | 6,309 | — | — | 1/7,200,072 (least of all nine negative coefficients in absolute value) |
| Ordinary fork | 354 | 10 | 10 | 7977928508287911/45441695342591645 (full-ideal diagonal) |
| Equality | 81 | 2 | 9 | 2/7 (full-ideal diagonal) |

The distinction between this result and the full balance conjectures remains substantive. For width four and above, the width-three case trees lack the necessary frontier branches. The triangle bound and the bounded-degree reduction apply there, but the proof of existence and the classification at exact equality still require an argument for those frontiers.

A separate [antichain argument](antichain.md) certifies unrestricted-width instances of ordinary balance and gold by two comparisons in a specified antichain, whenever each member has at most one incomparable partner outside it.

At maximum incomparability degree two, the [exact balance spectrum](degree-two.md) gives a sharp gap from one third to three eighths.
