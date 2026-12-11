# Balanced comparisons

[Consolidated paper on gold partitions, balance and equality](manuscript/) · [PDF](manuscript/gold-width-three.pdf) · [Verification release](https://github.com/long-mathematics/sorting-theory/releases/tag/width-three-v1.0.0)

**Hexagon published version 1 on 8 December 2026.** [Public record and paper](https://hexagonmath.org/2612.00793v1)

The [11 December insertion-cut note](insertion-cuts/) gives a sufficient condition for gold at any width using the possible ranks of points incomparable with a pivot. It includes two rigid examples beyond the chain test and two smaller orders showing the limit of the new criterion.

The 9 December follow-up gives a [uniform positive gap above one third at width three](december-pass/balance/) and a [sharp two-comparison bound of six sevenths at large incomparability degree](december-pass/gold/).

[Earlier direct proof](papers/width-three.pdf) · [LaTeX source](sources/width-three.tex) · [Verification guide](READ-ME.txt) · [Expected output](verified.txt)

The 1/3–2/3 conjecture asks for a comparison whose two outcomes each have probability at least one third in a uniformly random linear extension of a finite nonchain. The earlier draft proposes a computer-assisted proof when the width, meaning the largest number of pairwise incomparable elements, is at most three.

[Research addenda](related/README.md) include the [equality classification through width three](equality/README.md), [gold partition draft](related/gold/README.md), [Aires proof audit](related/aires-audit.md), [proposed logarithmic rate](related/aires-extensions.md) and [near-half splits over several rounds](related/large-degree.md).

The [proof audit](audit/README.md) reviews both width-three arguments, distinguishes the steps needing strict inequalities and includes independent checks on small orders.

## Why this matters for sorting

Suppose the current partial order has $e$ linear extensions. If a balanced pair exists, even the less informative answer leaves at most $2e/3$ possible orders. Adding relations cannot increase width. Thus, if the proposed width-three result holds, we can keep choosing balanced pairs until only one order remains, using at most $`\lceil\log_{3/2} e\rceil`$ comparisons. This counts comparisons only. Finding a suitable pair may itself require substantial computation.

For example, with three keys and just $`a<b`$ known, the possible orders are $abc$, $acb$ and $cab$. Comparing $a$ with $c$ gives a two-to-one split. This shows why a universal lower bound on the smaller side cannot exceed one third.

The [gold partition argument](manuscript/main.tex) improves this to $\lfloor\log_\varphi e(P)\rfloor$ comparisons, with $\varphi=(1+\sqrt{5})/2$. Whenever the first answer leaves more than a fraction $1/\varphi$ of the possibilities, ask the second question. The two answers together then leave less than a fraction $1/\varphi^2$.

## Reviewing the direct argument

The [earlier draft](papers/width-three.pdf) is self-contained. Sections 1–4 constrain the beginning of the majority order. Section 5 rules out the surviving configuration. Section 6 explains the computation. Section 7 gives extra restrictions in arbitrary width.

| Computation | Certificate | Checker | Separate replay |
| --- | --- | --- | --- |
| 54 cases, 6,309 linear combinations | [Weights](verify/weights.json) | [Linear check](verify/check.py) | [Column reconstruction](verify/replay.py) |
| 354 quadratic combinations, 55 expansions, 10 greatest-element cases | [Weights](verify/adaptive_weights.json) | [Adaptive check](verify/adaptive_check.py) | [Basis evaluation](verify/adaptive_replay.py) |

Run the following from this directory using Python 3.11 or later.

```bash
python3 -I -S -B verify_all.py
```

The replays share the certificate data. In reviewing the reduction from posets, pay particular attention to equations (2)–(7), the possible ways to advance the list $C$, and the support conditions on $E_I$. The [verification guide](READ-ME.txt) explains how the checks fit together. The [checksums](SHA256SUMS) cover the original research package, excluding this repository reading guide.

## Companion papers

These papers develop the arbitrary-width investigation. None is required for the main width-three proof.

| Question | Reading order |
| --- | --- |
| Which minimum is likely to appear first? | [First probabilities](papers/first-rates.pdf) · [Harmonic numbers](papers/harmonic-ranks.pdf) · [The first minimum](papers/winner.pdf) |
| How early must another minimum appear? | [The second minimum](papers/second-minimum.pdf) · [How late can it appear?](papers/coupons.pdf) · [Exactly three minima](papers/three-minima.pdf) |
| What if only a subset of minima is marked? | [First arrivals](papers/odds.pdf) · [Joint comparisons](papers/hitting.pdf) · [The first marked minimum](papers/marked.pdf) |
| Which local conditions force balance? | [Balanced pairs at a minimal element](papers/boundary.pdf) · [Bounding the number of earlier points](papers/cutoff.pdf) |
| What else follows from harmonic ranks? | [Consecutive comparisons and flow](papers/flow.pdf) · [Harmonic gaps](papers/one-sided.pdf) |
