# Audit of the width-three balance and gold partition arguments

**8 December 2026.** We audited the [public snapshot 018aee7](https://github.com/long-mathematics/sorting-theory/tree/018aee7184acd686f8900c91d0f92447aadc788f/balanced-comparisons). A fresh clone matched all 57 original checksums. Both original verification commands reproduced their recorded transcripts exactly.

**Verdict.** We found no proof-breaking gap in either argument. One dormant inconsistency in the linear replay was repaired below. These are internal, AI-assisted reviews. Both the mathematical arguments and the translation from posets to certificates merit external review. No proof assistant was used.

## Width-three balance

**Claim examined.** Every finite nonchain of width at most three has a comparison whose two orientations each occur in at least one third of the linear extensions. See the [paper](../papers/width-three.pdf), [main source](../sources/width-three.tex) and [fork lemma](../sources/adaptive_lemma.tex). We reviewed the proof through Section 6. The extra arbitrary-width results in Section 7 are outside this verdict.

**Reductions.** If no comparison is balanced, the winners with probability above two thirds form a linear extension. Two successive victories force a probability above one third for the third comparison, so it too must be a victory. Deleting a unique minimum preserves the law on the remaining points. Choosing the last minimum in the resulting order makes every earlier point incomparable to it.

* **Greatest element.** The insertion count is valid because every earlier legal slot determines the original word by moving the pivot back to the end of the earlier ideal. In the two-exit argument the event of taking the newly available exit immediately after the greatest element is disjoint from the prescribed prefix that takes the other exit first. When the greatest element appears before the pivot without the whole ideal forming the initial prefix, only the other exit could have escaped before that greatest element. These are the two disjointness checks needed for the inequalities on page 2.
* **Two maxima.** The matching can use either side for a single available exit. With two exits each side has a neighbor by width, which suffices for a matching on two points. On a partially completed earlier ideal containing one maximum, the other is necessarily absent. For (7), if the proper ideal has size $m$ and contains the $k$-point principal ideal of that maximum, the mean rank is at least $(m+k)/2$. The probability that the maximum precedes the inserted pivot is at most $(m+2-k)/(2(m+1))$. This increases weakly with $m$ for $k\ge1$. Substitution of $m=h-1$ gives the claimed bound.
* **Exceptional shape.** When the earlier ideal consists of a two-point chain ending at X and an isolated Y, the three internal orders have mean trailing lengths one third and one, respectively. The proper-prefix contribution for X is at most one third of its mass. This gives $3C\le B-2z$. After an early exit on Y's side the pivot remains minimal. Its first probability is at least $z$ by moving it to the front and applying deletion monotonicity, so $M\ge zV$. The five intervals for $32z$ cover the required range since $32z\le128/27 < 5$.
* **No missing large sizes.** The root labelled 11 uses only necessary inequalities valid for all $h\ge11$. For sizes 5 through 10, taking $j=h-k$ can only weaken the bounds for the other maximum. At sizes 2 through 4 the actual sizes and special cases are enumerated. We checked that endpoint relaxation goes in the weaker direction, including the geometric sum at the closed endpoint one. Each bisection includes the midpoint on both sides. Every terminal combination has all nine coefficients strictly negative.

| Linear certificate group | Verified leaves |
| --- | ---: |
| All sizes from 11 onward | 433 |
| Sizes 5 through 10 | 4,747 |
| Sizes 2 through 4 | 1,129 |
| **Total across 54 roots** | **6,309** |

**Fork.** At the single remaining root the first two majority points are the minima. The orders beginning with those two points in opposite orders have equal mass. One additional choice after the first minimum could not account for the remaining probability, giving exactly two additional choices. In the adaptive tree, a new minimum must require the just-consumed letter and no remaining frontier letter. Filling the frontier by slots independently reproduced the child sets of all 55 expansions. In the ten greatest-element leaves the two pending incomparable points force the intervening segment to be a chain. The two later-than-predecessor witnesses give the required two legal insertion opportunities. All 354 polynomial leaves have a strictly negative coefficient on the square of the full marked-set exit variable.

**Equality addendum.** We also checked the [separate argument allowing equality](../equality/README.md). For a possible majority triangle, all three edge probabilities would be exactly two thirds and the points an antichain. An order respecting only one edge extends, contradicting the required expectation of two respected edges. In the greatest-element calculation the strict contradiction survives because the second exit has positive probability. The single-successor case now permits three equally likely beginnings. If the three-point block does not split off, both exclusive successor types must be present. Both implementations passed the resulting 14 roots, 81 polynomial leaves, 11 advances and two greatest-element cases.

### Linear replay correction

The [primary checker](../verify/check.py) permits integer zero to discard a parameter box wholly beyond the probability simplex. The original [replay](../verify/replay.py) tried to take the length of that integer. This would reject such a valid discard. **None of the 6,309 supplied leaves uses this representation.** The revised replay checks the lower endpoints explicitly. Tests accept a box strictly beyond the simplex and reject boxes touching or meeting it. Both implementations reject an all-zero multiplier vector. The checksum for the changed replay was updated. No weights changed.

## Gold partition theorem

**Claim examined.** Every finite nonchain of width at most three admits two comparisons fixed in advance such that $t_1+t_2\le t_0$ for each consistent answer sequence. See the [proof and certificates](../related/gold/README.md). [Peczarski's restatement, pp. 106–107](https://cdm.ucalgary.ca/article/download/62349/46785/178291#page=2) allows a forced comparison to leave the poset unchanged. This includes the case where the first answer completes the order.

* **Strict majority and conditional estimates.** Under failure, the probability of avoiding both minority outcomes must exceed the larger minority mass. Ask the comparison with that larger mass first to see this. The two events that avoid a fixed largest minority and one of the other two on a directed triangle are disjoint. They cannot fit into the complement of the largest minority. This proves transitivity. Conditional on a majority outcome, the remaining comparison probabilities are those of the enlarged poset. The common-pivot correlation inequality applies in that poset. When there are zero later incomparable minima the joint mass is exactly $s$, still strictly above $sK_0^2$ since $K_0<1$.
* **Delay bound.** The stopped prefix is uniform given its set. In (4), once a tested maximum is present all of the common lower set B is present. No remaining point of R can precede the last point of B. If the pivot has already occurred the tested maximum cannot have beaten it. Otherwise at most one extra predecessor remains. No point of R can be below that predecessor by transitivity. The integrated density decreases with pivot time and increases with the other times, giving the stated direction of the association inequality. The first inequality of (4) must be weak. Its subsequent strict conclusion uses (3).
* **Census limits.** For the delayed W pivot with predecessors b and a, the available points after those two are x, y and w. Therefore every later point is above b. For Z, the three choices after b, a, x, y are w, t and z. A later point before z must be one of w and t or descend from one of them, hence lies above b, a and x. These facts justify the cutoffs 9 and 11 even when B includes incomparables. For each tested word all earlier maxima must work for a single distribution of stopped prefixes. The [two census implementations](censuses.py) agreed on all five survivor sets, of sizes 4, 4, 5, 51 and 95. The second checks a separating linear inequality in place of the first implementation's segment test.
* **Waiting for a comparison.** Given the marked exit prefix, reveal the first exterior letter, then wait for the predecessors of the earlier endpoint. The later endpoint has either won already or is available while the earlier endpoint remains absent. The resulting history is a stopping prefix, so the suffix has the uniform conditional law. Taking the common intersection in (5) gives a lower bound for the next-letter probability by successive deletion. If the selected event is the first event it can contribute one missing count for that event. It also contributes a missing union count exactly when the other event was unwitnessed. When the comparisons coincide both contributions are required. Separate inequalities for the two selected events must not be added as counts of disjoint successes.
* **Strictness.** The probability per fixed ordering of leaving after the entire marked ideal is strictly positive, including termination. Thus a strictly positive linear inequality multiplied by this variable with positive weight contradicts a nonpositive coefficient sum. This is essential in 267 leaves where the diagonal alone cannot prove a contradiction. The linear inequalities used this way are strict by (1) and (3), even after replacing true masses by lower tallies.

| Gold cases | Strict product only | Strict product plus negative diagonal | Total |
| --- | ---: | ---: | ---: |
| Two longer starts | 4 | 20 | 24 |
| Two-minimum fork | 263 | 154 | 417 |
| **Total** | **267** | **174** | **441** |

All 66 expansions of the gold fork and the two groups of 12 longer starts matched an independent enumeration of frontier positions. The remaining 183 exclusions used 34 Y, 68 W and 81 Z tests. We found no unresolved branch. The two arguments share the prefix framework and the deletion inequality, so the implication from gold to ordinary balance is a consistency check with shared assumptions.

## Independent checks on actual orders

These tests use natural labels, so isomorphic copies can occur. They evaluate counting inequalities using observed event probabilities without assuming that an actual counterexample exists. They supplement the general proofs.

| Test | Scope and outcome |
| --- | --- |
| [Event counts](events.cpp) | Among 2,902,130 orders on 2 through 8 points, 704,566 had width at most three. All 9,243,733 greatest-element cases and 7,805,814 oriented matchings passed. |
| [Gold cutoff](cutoff.py) | All 731,359 eligible choices on 96,428 naturally labelled seven-point orders passed. Equality occurred 57,227 times. |
| [Waiting bound](cutoff.py) | All 3,255,110 nonzero tests on orders of sizes 3 through 6 passed, including 240,268 repeated comparisons. |
| [Coverage](coverage.py) | Every required child was present once. Both primary adaptive checkers rejected an empty proof and a missing child. The strictness count reuses the checkers' row constructors. |
| [Linear boxes](linear.py) | Both root lists and all binary splits agree. Each root has total relative leaf volume one. Negative controls passed. |

## Reproduction

From the repository root use Python 3.11 or later and a C++17 compiler with 128-bit integer support. The Python checks need only the standard library. The [new audit transcript](results.txt) records the five supplemental checks. See also the [original transcript](../verified.txt) and [additional transcript](../related/verified.txt).

~~~sh
cd balanced-comparisons
sha256sum -c SHA256SUMS
python3 -I -S -B verify_all.py
python3 -I -S -B related/verify.py
python3 -I -S -B audit/linear.py
python3 -I -S -B audit/coverage.py
python3 -I -S -B audit/censuses.py
python3 -I -S -B audit/cutoff.py
c++ -std=c++17 -O3 -Wall -Wextra audit/events.cpp -o /tmp/width-events
/tmp/width-events 8
~~~

The checks do not cover arbitrary width, establish priority or certify independent peer review. The proposed quantitative extensions of the Kahn–Saks theorem are outside this audit.
