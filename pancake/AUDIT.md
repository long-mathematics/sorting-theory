# Audit and priority notes

23 December 2026. This is a self-audit with independent implementations. There has been no external review or proof-assistant verification of these new results.

## Follow-up of 25 December 2026

The [two-mode proof and audit](modes/) distinguish the capped and uncapped recurrences. Two independent enumeration orders agree on 191,257 exceptional lists through defect 11 and 226,585 at defects 12 and 13. The [reader](modes/replay.cpp) checks the shorter histories directly. Adjacent insertions require one positive seam in the remainder. Inserting the first block there leaves both new boundaries positive. Whole-list reflection and the terminal token reversal are also tested after expansion. See the [recorded output](modes/results.txt) and [reproduction commands](modes/#6-audit-and-reproduction).

## Claims and proof dependencies

1. Theorem 1 of [the note](README.md) is about the explicitly defined relaxation with free end signs, deletion at cost two and disjoint interior blocks of length at most 12. The true sorting distance only has a lower bound from this calculation. Cheap local histories need not lift. Neither a general upper bound on actual distances nor a ceiling for arbitrary potential methods follows.
2. Recounting a temporary contact at each creation handles contacts between consecutive values that are later cut. The factor two in the balance identity counts endpoints. The sign transition between neighbors is a single shared final sign, even though the neighbors own opposite physical ports.
3. The deletion proof uses both positive final boundary signs. Deletion need not preserve neighboring final signs. Taking a fresh minimum over subsequences avoids assuming this. Skipping costs two in the doubled excess because erasing a block of length $s$ saves at least $s+1$ steps.
4. The two-path estimate is a bound on a minimum. At every block the two choices permute the signs, so their mean costs add regardless of the order of blocks. For lengths 11 and 12 the ordinary mean bound is $3/2$, below $s/7$. For lengths seven through ten it is one. The explicit exceptional checks are needed to cover the two size-11 words and to prove uniqueness at size 12.
5. The triple test intersects directed edges after projection. Intersection can admit false positives. A negative result is sound since each real move has one common projected transition on the middle block or makes no change there. The price is part of the state. The overlap is counted only once in the lower bound. The stated linear gain uses disjoint triples.
6. The near-extremal actual-distance argument uses the exact lifting operation for $C$ from Shapko and a separate signed-symbol upper bound. In the lift, a flip of one oriented symbol represents reversal of the whole physical segment it denotes. An unsigned length-one flip has no effect and can be dropped.

## Computations

The complete run used eight shards. From the repository root run

~~~bash
JOBS=8 bash pancake/run.sh full | diff -u pancake/results.txt -
~~~

Use Bash with pipefail to propagate failures when piping output. The full run requires Python 3.10 or later, a C++17 compiler and about 200 MB of temporary witness files, plus working memory. The shards are deterministic and can be regenerated. Omit the argument for the quick check. No network, third-party packages or random seeds are required.

* **Coverage.** The generator iterates lexicographic permutations after fixing 1. The reader constructs only valid prefixes by recursion, rejects a last letter equal to the block size, checks expected counts and requires exact end of every file. A separate subset recurrence counts completions from last letter $i$ and unused set $S$ by summing over $j$ in $S$ with $|i-j|>1$. Its empty-set value is one exactly when $i$ differs from the block size. This gives the same counts.
* **Positive certificates.** Each block contributes two length-prefixed byte strings of cut positions, in mixed-sign order. The reader parses the streams without trusting a word identifier or a price from the generator. It executes each cut, verifies the complete unsigned goal and both signs, then subtracts twice the block size from total inserted weight. This uses no transition-price test. The full run replayed 9,807,920 histories from 198,506,424 bytes. Positive witnesses suffice for upper bounds on the minima. No claim of shortest paths for all the witnesses is needed.
* **Exceptional and negative checks.** The Python search exhausts all states through price one on the four exceptions and on $R,D,E,A,M$. It keeps the exact price, continues past goals, and compares full states. For the three required price-two diagonal witnesses it may stop on success. Shapko's independent count of 10,356 states for $C$ in the middle role agrees. The generator stores at most 13 nonzero letters, at most 14 zero runs and at most 41 symbols after doubling. Its path depth guard aborts on overflow. No depth guard limits the exhaustive Python search.
* **Independent triple check.** The Python method uses viable pair graphs and intersection on the shared block. The C++ check uses the whole triple, without pair graphs, and permits every terminal sign. It represents each cut by an ordinary boundary or by splitting one run. It stores accumulated insertion weights and subtracts current potentials to enforce the budget in the individual graphs. Each accumulated weight on an accepted block is at most twice its size plus one, so the signed bytes suffice. Its extra stutter inside a leading outside run costs zero. Forward search prunes only states with a single-block projection that cannot complete. The two methods agree on both exclusions.
* **Reproduction record.** [results.txt](results.txt) records the complete replay and the two independent history checks. The quick script was also run separately. The full components were run and their outputs assembled in the order used by the script.

## Priority check

The literature check covered arXiv, Hexagon, web-indexed articles and OpenAlex, using combinations of pancake sorting, prefix reversal diameter, guarded blocks, contact charge, block powers, convergence and 13/12. The search found the following relevant antecedents.

* [Peczarski, *Note on pancake sorting*](https://doi.org/10.1016/j.ipl.2025.106597) develops the guarded-block approach. The publisher abstract and bibliographic record were checked. This check did not include the entire paywalled article.
* [Shapko, *A 13/12 Lower Bound for Pancake Sorting*](https://hexagonmath.org/2612.01895v1), especially §§2–5 and §8.3, supplies the charge model, the local graph, the one-charge deletion argument, the block $C$, its matching sorting path, and prior use of history information and pruning by local viability. His paper identifies $D$ as a Rokicki witness. His exceptional size-30 stack is different from $D,A,E$. The latter is studied here as an interior interval with outside letters on each side. The charge result does not give a new size-30 diameter bound.
* [Qin, Sun and Wang, *A Four-Thirds Upper Bound for Pancake Sorting*](https://arxiv.org/abs/2612.29200) gives the comparison upper bound by joining two plans. Its proof is not a dependency of either theorem.
* [Amano, *An (8/5)n upper bound for pancake sorting*](https://hexagonmath.org/2612.02308v1) is an earlier upper-bound preprint. [Five stacks of 20 pancakes at distance 23](https://doi.org/10.5281/zenodo.24706620) concerns a finite problem.

The specific contributions proposed here are the exhaustive two-sign ceiling and stability estimate through size 12, and the explicit gap between pairwise terminal compatibility and common directed histories. No matching prior statement was located. That is a provisional priority assessment. The lower coefficient 13/12, its attainment on powers of $C$, and the general idea of remembering history are all prior work.
