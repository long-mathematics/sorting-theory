# Balanced comparisons and gold partitions

Research notes · 8 December 2026 · [Consolidated paper and Hexagon status](../manuscript/)

| Question | Result and scope |
| --- | --- |
| Does width three force balance at least $14/39$? | **No.** The ten-point example below has balance $6/17$. |
| Can a width-three poset attain exactly $1/3$? | The [equality addendum](../equality/README.md) proposes an exclusion by exact certificates. |
| Are two comparisons enough for a gold partition? | [Proposed computer-assisted proof for width at most three](gold/README.md), including two exact verifiers. |
| What does large width buy? | [Audit of Max Aires's proof](aires-audit.md) and [gold partitions and repeated near-half splits](large-degree.md). The latter only requires one point with sufficiently many incomparable partners. |

The [9 December results](../../RESEARCH-2026-12-09.md) include a uniform positive gap at width three and the sharp asymptotic gold constant at large incomparability degree. These are research drafts. The unrestricted 1/3–2/3 conjecture, the general equality classification, Peczarski's proposed gap above $1/3$ and the unrestricted gold partition conjecture are not resolved here.

## Reproduction

From the repository root, run the following command with Python 3.11 or newer.

~~~sh
python3 -I -S -B balanced-comparisons/related/verify.py
~~~

The [runner](verify.py) uses only the standard library. The [expected transcript](verified.txt) includes the two separate implementations of the gold proof checks. The equality check also replays the relevant earlier certificates. None of the analytic asymptotic arguments depends on the success of those finite checks.

## Proposed extensions of Aires's theorem

For a uniform linear extension let $\sigma$ be the largest standard deviation of a rank and $\pi$ the greatest number of incomparable partners of one point. With $w$ the width, $\delta$ the balance constant and $U=\max(w,\sigma)$, the strongest proposed estimate is

```math
0\le \frac12-\delta(P)\le C(\log U)^{-1/7}
```

for sufficiently large $U$. The proof is analytic. The status is a proposed improvement requiring independent review. The exact checks of the width-three result do not verify this estimate.

1. The [main argument](aires-extensions.md) gives an intermediate bound with an additional factor $(\log\log U)^{2/7}$. Its first section independently extends the structural dichotomy to large $\pi$ using previously stated theorems.
2. The [refinement](multiscale.md) replaces the selection of one center by a sum over many centers with almost the same median. It removes that extra factor.
3. The [range argument](range.md) proposes $\pi\le C(1+\sigma)^6$ and would therefore allow $U=\pi$ with the same exponent. This estimate has a separate proof.
4. The [sorting consequences](large-degree.md) distinguish unconditional deductions from the published or posted results and consequences that require the new estimates.

## A ten-point counterexample to the proposed width-three bound

The [Wikipedia discussion](https://en.wikipedia.org/wiki/1/3%E2%80%932/3_conjecture#Generalizations_and_related_results) reports $14/39$ as a smallest known example. That observation motivated testing it as a lower bound. The [W10 witness in wustep/maths](https://github.com/wustep/maths/blob/main/problems/one-third-two-thirds/compute/verify_W10.py) refutes this strengthening. The following is a separate check of that example. No claim of discovery or optimality is intended.

On labels zero through nine take the transitive closure of these covering relations, with the smaller label below the larger.

~~~text
(0,2) (0,3) (1,4) (2,4) (1,5) (3,5)
(4,6) (6,7) (3,8) (6,8) (5,9) (7,9)
~~~

The three chains $(0,2,4,6,7,9)$, $(3,5)$ and $(1,8)$ cover the poset. The antichain $`\{1,2,3\}`$ proves width exactly three. Every extension appears once among the $`10!/(6!\,2!\,2!)=1260`$ order-preserving shuffles of the three chains. Filtering by the covers leaves 187 words. Here are all incomparable pairs, with the numbers of words in each orientation.

| Pair | Forward | Reverse | Pair | Forward | Reverse |
| --- | ---: | ---: | --- | ---: | ---: |
| 0, 1 | 134 | 53 | 3, 7 | 178 | 9 |
| 1, 2 | 123 | 64 | 4, 5 | 154 | 33 |
| 1, 3 | 142 | 45 | 5, 6 | 66 | 121 |
| 2, 3 | 122 | 65 | 5, 7 | 122 | 65 |
| 2, 5 | 178 | 9 | 5, 8 | 142 | 45 |
| 3, 4 | 121 | 66 | 7, 8 | 123 | 64 |
| 3, 6 | 154 | 33 | 8, 9 | 134 | 53 |

Thus the largest smaller count is $66$, and

```math
\delta(W_{10})=\frac{66}{187}=\frac6{17}<\frac{14}{39}
\quad\text{since}\quad 6\cdot39=234<238=14\cdot17.
```

The same example has a gold partition. Compare 3 with 4, then 2 with 3. The 121-word branch splits into 65 and 56, while the 66-word branch stays intact. The worst sum of remaining counts is $121+65=186\le187$. Run `python3 -I -S -B w10.py` here to reproduce [the enumeration](w10.py).

## Earlier work on width three

As of 8 December 2026, our literature search found no earlier proof covering every finite nonchain of width three. This is a search finding, with no claim of priority. A chain has only one linear extension, so the usual conjecture explicitly excludes it.

* [Linial (1984)](https://epubs.siam.org/doi/10.1137/0213049) established balance for width two. [Sah (2021), §1](https://arxiv.org/pdf/1811.01500#page=1) reviews that result and strengthens the bound away from the equality examples.
* [Fathi (version 23, 19 November 2026)](https://doi.org/10.5281/zenodo.24357683) reports ordinary balance for width three when each point has at most ten incomparable partners, and gold when there are no two disjoint three-element antichains. The preprint also introduces a two-event formulation of gold, uses common suffix probabilities after first exits, proves a uniform improvement for width three with three minima or three maxima, and restricts the first two layers of a possible counterexample. See Sections 29–31 and Corollary 31.15.
* [Malek (2 December 2026)](https://doi.org/10.5281/zenodo.24741704) gives two sufficient conditions involving branches with two arms and explicitly leaves the full width-three case unsettled.

For example, three disjoint chains of length six have width three and eighteen points. Every point has twelve incomparable partners, and there are six disjoint three-element antichains. This illustrates why neither a size bound of fourteen nor the two restrictions in Fathi's abstract cover every width-three poset. The example itself is balanced by symmetry.

## Recent primary sources and what they change

* [Gupta, July 2026, v2](https://arxiv.org/abs/2607.23926) reports an exact census at order 14, verifies gold through order 14, and finds the predicted equality structure there. That is a bound on the number of elements. The width-three draft above allows arbitrarily many elements.
* [Haqi, September 2026, v2, Theorem 4.1](https://arxiv.org/pdf/2608.12678v2) supplies the weighted ideal inequality used in the large-width proof and obtains an expected-rank gap bound $2w-1$. An expected-rank gap differs from a gap in the possible balance constants.
* [Aires, September 2026, Theorems 1–3](https://arxiv.org/abs/2609.30895) proves the large-width limit through a structural dichotomy. Together with [Aires and Kahn, Theorem 1.7](https://arxiv.org/pdf/2510.26134#page=2), it gives the same limit when the maximum number of incomparable partners grows. This stronger parameter is the input to the consecutive-comparison result.
* [Aires, Chan, Pak and Panova, October 2026, v2, Theorem 1.2](https://arxiv.org/pdf/2609.30888v2#page=2) prove a fixed positive improvement over $(5-\sqrt5)/10$ for **every** finite nonchain. The theorem does not reach $1/3$.
* [Virtanen, October 2026](https://arxiv.org/abs/2610.25227) proves the Chan–Pak rank inequality via a coupling of consecutive conditional prefix sets. Section 2 gives the factorial form of Fishburn's inequality used in the width-three argument. Our proof derives the required correlation facts directly from FKG.

The literature check distinguishes preprint claims from the particular argument reviewed in detail in the [Aires audit](aires-audit.md). It does not establish priority for the deductions or certify all of the cited preprints.
