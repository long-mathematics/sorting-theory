# Reference audit for the width-three manuscript

Checked 8 December 2026. The [bibliography](main.tex) identifies the versions used. The checks below concern attribution, statements and scope. They do not independently verify other authors' proofs, establish priority or amount to a systematic literature review. For subscription articles we used public abstracts, publication records and the specific open sources identified below.

## Background and definitions

| Claim or convention | Evidence checked |
| --- | --- |
| Historical formulation of ordinary balance | The [original Russian and translated records for Kislitsyn](https://www.mathnet.ru/php/archive.phtml?jrnid=mzm&option_lang=eng&paperid=6769&wshow=paper) distinguish the two page ranges. The [Fredman issue](https://doi.org/10.1016/0304-3975(76)90078-5) dates from April 1976. [Linial](https://doi.org/10.1137/0213049) studied merging. For the attribution to all three, see [Peczarski, p. 107](https://cdm.ucalgary.ca/article/download/62349/46785/178291#page=2) and [Sah, §1](https://arxiv.org/pdf/1811.01500#page=1). |
| Width two | [Aigner's abstract](https://doi.org/10.1007/BF00333131) states both Linial's result and the exact ordinal-sum characterization for width two. [Sah's improvement](https://doi.org/10.1007/s00493-020-4091-3) applies outside that family. The journal volume is dated 2021 despite the 2020 online publication. We make no claim about who first conjectured the unrestricted equality characterization. |
| General estimates and the gap question | [Brightwell, Felsner and Trotter](https://doi.org/10.1007/BF01110378) give the bound (5 − √5)/10. [Aires, Chan, Pak and Panova, v2, Theorem 1.2](https://arxiv.org/pdf/2609.30888v2) announce a positive absolute increment. The separately conjectured gap above one third in [Peczarski's 2019 paper](https://doi.org/10.1080/10586458.2017.1368050) is described in [Gupta, v2, §1.1](https://arxiv.org/pdf/2607.23926v2#page=2). A strict inequality for each width-three order would leave the uniform-gap question open. |
| Gold partitions | [Peczarski (2006)](https://doi.org/10.1007/s11083-006-9033-1) introduces the conjecture and reports width two, semiorders and orders through eleven points. [Peczarski (2008)](https://doi.org/10.1007/s11083-008-9081-9) treats at most six incomparable partners per point. [Peczarski (2017), pp. 106–107](https://cdm.ucalgary.ca/article/download/62349/46785/178291#page=2) explicitly permits a forced answer that leaves the poset unchanged. [Gupta, v2, §1.3 and §5](https://arxiv.org/pdf/2607.23926v2#page=3) gives the sorting consequence and reports the finite census through fourteen in Theorem 5. The v2 title includes the balance and majority-cycle census. |

## Overlap with recent work

The closest source is [Kevin Fathi, version 23](https://doi.org/10.5281/zenodo.24357683), posted 19 November 2026. An earlier indexed version omits important width-three results. The section numbers below refer to the [main PDF dated 18 November](https://zenodo.org/records/24357683/files/Shared_Charges_and_Balanced_Pairs.pdf), one of three PDFs in the deposit. Its MD5 matches Zenodo's file record, `25cff0592a816eda8802fc7b0f356c21`.

| Location in Fathi | Relevant content |
| --- | --- |
| §1, equation (2) and Lemma 1.3 | The two minority events criterion, its ordering and the obstruction to a cyclic majority under failure of gold. |
| Corollary 7.38 and Theorem 25.8 | Gold if there are no two disjoint three-element antichains. Ordinary balance for width at most three under a local bound of ten incomparable partners, which includes the global bound of ten. |
| Theorem 29.1, especially (200), and Theorem 29.4 | Stopped insertion gaps, matching between two pairs of extremal points and a maximum's mean rank. The later theorem limits the majority predecessors of a minimum with no balanced partner when the incomparable neighbourhood has width at most two. |
| Lemma 30.1, Theorem 30.2, Corollary 30.5 and Theorem 30.6 | First-exit mixtures and complementary filters, the last of three minima, strict balance with three minima or maxima, and a uniform margin for the whole order in those classes. |
| §31.4, Theorem 31.7 and Corollaries 31.8 and 31.15 | A hypothetical counterexample to ordinary balance, stripped of forced first and last points, has two minima and a second layer of three in one of two configurations. These reductions precede the present search. |

[Malek, version 2](https://doi.org/10.5281/zenodo.24741704), Theorems 1 and 2, treats two sufficient conditions for branches with two arms. We checked the revised PDF dated 2 December against the Zenodo file checksum. [Eriksson, version 1](https://airr.science/papers/ARR-2026-4FQQYZNT938TNSXG/versions/v1/), Theorem 1.1, claims a bound above 0.30442 for width at most three. We cite this working paper as context only. Neither paper is needed to verify the proofs here.

## Probabilistic tools

- [Stanley, Corollary 4.2](https://math.mit.edu/~rstan/pubs/pubfiles/66.pdf#page=7) gives the volume of the order polytope as the number of linear extensions divided by the factorial of its size.
- [Fortuin, Kasteleyn and Ginibre](https://doi.org/10.1007/BF01651330) establish positive association under a lattice condition. The manuscript explains the passage from finite grids and the coordinate change for [Shepp's XYZ inequality](https://doi.org/10.1214/aop/1176993791).
- The factorial inequality for two ideals, and its dual for two filters, are stated explicitly in [Virtanen, §2](https://arxiv.org/pdf/2610.25227v1#page=4), which locates the original lemma on p. 130 of [Fishburn](https://doi.org/10.1007/BF00565648). The manuscript includes the volume argument. The citation to Fishburn concerns the lemma within the paper.

## Computational provenance

[Olson and Sagan, §6](https://users.math.msu.edu/users/bsagan/Papers/Old/otc.pdf#page=16) discuss the value 14/39 for width greater than two and searches through nine points. The ten-point example comes from [Stephen Wu's project](https://github.com/wustep/maths/blob/60edbe758b4bb48086255bce0ec3db96e50df93e/problems/one-third-two-thirds/PROBLEM.md), which credits the search to SuperGrok CLI. The [original verification program](https://github.com/wustep/maths/blob/60edbe758b4bb48086255bce0ec3db96e50df93e/problems/one-third-two-thirds/compute/verify_W10.py) specifies its predecessor masks. The manuscript uses the same order. Our [separate enumeration](../related/w10.py) checks the counts. We do not claim discovery or optimality.

The bibliography's [version 1.0.0 archive](https://github.com/long-mathematics/sorting-theory/releases/tag/width-three-v1.0.0) identifies this paper's verification materials. The [recorded output](../width-three-verified.txt) documents the expected proof checks.
