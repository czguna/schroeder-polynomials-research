# Changelog

## Revision 2 — December 4, 2026

The 13 entries in the v1 checksum manifest were verified before revision. The v1 package and other frozen material remain intact.

| Area | Change |
| --- | --- |
| Title and abstract | Adopted *Superlinear Non-Splitting Ranges and Root Bounds for Schröder Polynomials over Finite Fields*. The abstract now states the explicit and asymptotic ranges, the linear-root deficit, the precise extension-field hypotheses and bound, the effective nonzero-root count, and the methods and scope. |
| Paper structure | Rebuilt the text as nine sections. Main results are collected in §1. The short norm argument moved ahead of the differential proof. The continuous and linear-deficit applications have separate sections. Reproducibility precedes the conclusions. |
| Rank proof | Split the old elimination lemma into separate statements for the state matrix, rank, local degree estimates, the quartic budget, and Laurent solutions. Specified the coefficient at the original order after differentiation, the \(j<p\) binomial scalings, the disjointness condition, and the constants \(\mathbb F_p((t^p))\). |
| Local valuations and gaps | Named the two points over zero and the two poles of \(t\). Numbered the disjointness, transfer, absolute/relative precision and characteristic inequalities. Expanded the branch-point ceiling and the per-point infinity estimates. The proof of the gap conclusion uses individual pole orders throughout. |
| Explicit and extension ranges | Replaced decimal comparisons at the thresholds by quartic differences in \(x-10\) and \(x-20\). Made explicit the low-index recurrence for the two tail coefficients, the nonzero denominator, the distinction between \(p\) and \(q\), and the treatment of low characteristic. The theorem ranges did not change. |
| Citations | Added Sun 2011, Deutsch–Sagan, Bostan–Christol–Dumas and Bostan–Dumas as manuscript sources. Credited the consequence for \(n=p-1\) explicitly. The full text of Eu–Liu–Yeh could not be accessed. That entry and the related-method readings Firicel and Stepanov are retained for the review, not used as unverified premises. Removed v1 bibliography entries for the companion group-theory directions from this standalone paper. |
| Author and disclosure | Added placeholders for author, affiliation or independent-research designation, and email. Added a candidate AI-assisted research disclosure and approval note. No personal or institutional details were assumed. |
| Reproducibility | Added a path-independent arithmetic script, fixed JSON output, verifier, dependency notes, and local source package. An unrelated group-theory check from the phase-12 audit is outside this package. |

### Theorem and lemma crosswalk

| v1 | v2 |
| --- | --- |
| Lemma 3.1, combined elimination | Lemmas 4.1–4.3, Corollary 4.4, and Lemma 4.5 |
| Lemma 3.2, recovery | Lemma 5.1 |
| Theorem 4.1, parameterized estimate | Theorem 5.2 |
| Corollary 4.2, continuous range | Theorem 1.1, proved in §5 |
| Corollary 5.1, linear-root deficit | Theorem 1.2, proved in §6 |
| Theorem 6.1, extension-field roots | Theorem 1.3, proved in §7 |
| Theorem 7.1, effective nonzero roots | Theorem 1.4, proved in §3 |

Equations were renumbered by their new sections. The v2 proof links use labels, including the five gap-bound inequalities and the absolute/relative recovery precision inequalities. [Proof audit](proof-audit.md) · [Literature review](literature-review.md) · [Originality audit](originality-audit.md)
