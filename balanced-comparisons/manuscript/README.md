# Gold partitions and balanced comparisons in partially ordered sets of width three

Christopher D. Long · 8 December 2026 · [Paper](gold-width-three.pdf) · [Self-contained pdfLaTeX source](main.tex) · [Reference audit](reference-audit.md) · [Verification release](https://github.com/long-mathematics/sorting-theory/releases/tag/width-three-v1.0.0)

**Hexagon published version 1 on 8 December 2026.** [Public record and paper](https://hexagonmath.org/2612.00793v1)

## Results and scope

For each finite nonchain of width at most three the paper gives a computer-assisted proof that two comparisons can be fixed before either answer is known. On every possible path, the numbers of linear extensions remaining after the first and second answers sum to at most the initial number. This gives ordinary 1/3–2/3 balance and Peczarski’s sorting bound of at most $\lfloor\log_\varphi e(P)\rfloor$ comparisons, where $\varphi$ is the golden ratio.

A separate proof of ordinary balance treats the weak threshold. Within this width range, equality occurs precisely for ordinal sums of singletons and three-point orders with one relation, including at least one three-point summand. Every poset of width exactly three therefore has balance strictly above one third. The proof gives no uniform positive gap and leaves the arbitrary-width conjectures open.

| Paper | Method | Files |
| --- | --- | --- |
| Section 2 | Delay bound, five censuses, 441 polynomial certificates, 183 census exclusions | [Gold](../related/gold/) |
| Section 3 | Insertion and first-exit counts, 6,309 linear and 354 quadratic certificates | [Direct proof](../verify/) |
| Section 4 | Equality classification with 81 further quadratic certificates, ten-point example | [Equality](../equality/) · [Example](../related/w10.py) |
| Section 5 | Scope and reproduction of the computations | [Driver](../reproduce-width-three.sh) · [Expected output](../width-three-verified.txt) · [Additional audit](../audit/) |

The contributor directed the research and reports no human verification and understanding of the mathematical contribution at submission. OpenAI Codex generated the proofs, code and most of the text and performed internal AI reviews. External mathematical review is welcome. No formal proof assistant was used.

## Reproduction

Download the verification ZIP from the release. In the extracted folder run the following commands. The same commands work from the repository’s balanced-comparisons directory.

~~~sh
sh reproduce-width-three.sh
sh reproduce-width-three.sh --audit
~~~

The first command needs Python 3.11 or later with the standard library and standard Unix command-line tools. The second adds a C++17 compiler with 128-bit integer support. [Detailed instructions](verification.txt) cover the individual Python checks. The release contains SHA-256 digests of the payloads, and the verification archive includes its own file manifest.

To build the paper and regenerate the two source archives, run the following commands from this directory at the release tag. The paper contains its bibliography. The Hexagon ZIP contains only the TeX source. The verification ZIP contains the programs, the five certificate files, instructions, checksums and expected transcripts.

~~~sh
latexmk -norc -pdf -no-shell-escape -halt-on-error main.tex
python3 -B package.py dist
~~~

## Submission record

Hexagon received version 1 at 09:32:36 UTC on 8 December 2026 and published it at 10:30:33 UTC that day. The identifier is `hexagon:2612.00793v1`. [Christopher D. Long](https://orcid.org/0009-0002-7614-381X) is the sole contributor. The subject is math.CO and the manuscript license is CC BY 4.0. The text declaration is primarily AI-generated, with OpenAI Codex listed as the tool. The human-understanding declaration is none.

The [source commit](https://github.com/long-mathematics/sorting-theory/commit/509e6809ea881ef43af6197f2fa8efb3b3c75f27) is the target of the release tag. The uploaded ZIP and its single TeX file matched the local hashes. Hexagon’s static source check returned no warnings. The private pdfLaTeX preview matched the released PDF in extracted text and rendered pixels on all 22 pages at 104 dpi. Moderation is separate from peer review.

| Item | SHA-256 |
| --- | --- |
| Submitted source ZIP | `7a02bd2d1fa648b97fdafe0318078d7f6236647b6b7ba53150903fe7f4a84d7c` |
| Main TeX file | `c9f89da2aad3a76c0250e346d1b486c7f5244c161af5217985b7c137077aa6c1` |
| Hexagon source tree on receipt | `4d95d8c706a9fda8fbd2ae750b088b57f4767e5664cd26de92f8c0009cdeceea` |
| Verification ZIP | `d1a02909d8f73fdbf1850bf4a8e64381e038102ee17918441766e2c3b58703cd` |
