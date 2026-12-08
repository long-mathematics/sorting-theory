Sorting 23 elements / restricted lower bounds
==============================================

No claim is made about the unrestricted optimum. Read the accompanying
research note for hypotheses and proofs.

Quick audit
  python3 code/check.py

The audit recomputes distributions and all inequalities, using the supplied
outcomes of the exact searches. It checks the assignment of residual
problems to groups of pending elements. The audit alone does not rerun
the C++ searches or the SAT solvers.

Full reproduction
  bash reproduce.sh

Run from a machine with a recent g++ on Linux (C++20 and __uint128_t),
Python 3.10+, cadical, kissat, and drat-trim on PATH. Leave C++ and Python
assertions enabled. Allow several GB of disk and RAM. The largest two
runs took minutes each on this workstation. The script writes a new
directory under the system temporary directory and prints its path.
The original evidence stays intact. No network, Python packages or solver
licenses are needed. State counts may change with compiler and cache size.

Files
  code/check.py          Deadline distributions and Kraft inequalities.
  code/primary.cpp        Initial search for the two largest residuals.
                          Use only the supplied inputs (64-bit inner counts).
  code/verify.cpp         Unweighted adversary, including the two largest
                          residual cases and the six/nine-pair openings.
  code/residual.cpp       Same adversary for a stream of deadline vectors.
  code/weight.cpp         Weighted 22-element searches for leaving b4 or b5.
  code/height.cpp         Builds the necessary Boolean conditions under
                          a six-element limit outside a longest chain.
  code/satcheck.sh        Runs CaDiCaL, Kissat and DRAT-trim.
  code/depth.py           Longest path length in the emitted proof graph.
  code/alt.cpp            Second search for the chain restriction, using a
                          different ideal traversal and height calculation.
  evidence/               Order counts, witnesses, logs and solver summaries.
                          The large CNF and DRAT files are regenerated.

Conventions
  The verify command uses zero-based indices. In 'pairs k t', winners are
  0..k-1, corresponding losers k..2k-1. The first t pairs are fully ordered
  in alternating order. Subsequent integer pairs are extra strict relations.
  '41 pairs 10 1 12 10' places b3 before b1. '39 pairs 10 3' specifies
  b1<a1<b2<a2<b3<a3. Other realizations yielding the same remaining
  deadlines are isomorphic. The filenames under evidence follow these
  arguments. The logs ins12 and r10 3 39 come from primary.cpp. NO denotes a refuted sorting strategy.

  The keys in witnesses.json are initial gap counts, so 3 denotes b2,
  4 denotes b3, through 11 for b10. A 12 denotes one free element.
  Values are distinct residual deadline vectors credited once per
  occurrence in the distribution. A zero state count in small.out means
  that the root was already proved by an earlier query in the same run.

Scope of certification
  The SAT proof checks inconsistency of the generated necessary conditions.
  It does not check the C++ translation or the mathematical reductions.
  The second search bypasses this translation. Counts use complete order
  keys on cache hits, never an unchecked hash. Source code is included
  for audit. These are computational arguments, not formalized proofs.

The PDF is included for context. Its optional generator code/note.py uses
ReportLab and DejaVu fonts. To rebuild the document, create output/pdf/
under the working directory first. This is separate from reproduction
of the mathematical checks.
