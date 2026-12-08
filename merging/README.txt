Knuth's merging conjecture
Research draft, 8 December 2026

Read merging.pdf first. The full conjecture remains unresolved here.

The proof on pages 1 to 5 is analytic. It bounds the increase in the
optimal comparison count when one item is added to a list. It uses
neither the finite tables nor a structural conjecture.

Page 6 summarizes a computer-assisted proof for every 1 <= m <= 18
and n >= m. The detailed proof is in proof.txt. The left inequality
alone follows for m = 19 as well. The two base upper bounds can be
obtained from the published source in proof.txt or from the independent
seed check. The finite table and the argument removing all longer
lengths are both necessary.

Page 7 considers inserting one A into an arbitrary partially merged
state, with no specified insertion rank. This gives a different
sufficient condition from the earlier proposal about appending a key
to the end of one of the lists. The finite result and the open step
are explained in insertion/argument.txt.

Reproduction on a 64-bit Linux system
-------------------------------------
Use GCC with C++17 support, the Boost multiprecision headers and Bash.
Run from this directory. No network access or external data files
are needed. The script builds in a temporary directory, compares the
new output with the saved output, and stops on errors. Allow several
minutes and at least 5 GiB of free memory for the complete sequence.

  bash verify.sh

The four checks may also be run separately.

  bash verify.sh rectangles
      Verifies the full two-list calculation. See check.txt.
  bash verify.sh seeds
      Derives the two starting upper bounds from tape merge alone
      using a 6 by 10 window. See seeds.txt.
  bash verify.sh audit
      Compares lower bounds to a direct minimax calculation on
      small instances with public and hidden conditions. See audit.txt.
  bash verify.sh pivots
      Verifies the sufficient condition on connected partial states
      through total length 16. See insertion/check.txt.

The source of the paper is merging.tex. Build with pdfLaTeX twice.
No priority claim is intended. The finite calculations are reproducible
research code and have not been formally verified.
