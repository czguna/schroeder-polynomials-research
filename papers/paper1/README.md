# Schröder polynomials — preprint candidate v2

## Deliverables

- [Compiled paper](paper1.pdf) and [main LaTeX source](paper1.tex).
- This folder contains the section sources, bibliography, audit scripts, JSON certificate, and review notes. The [release reproducibility guide](../../REPRODUCIBILITY.md) covers all three papers.
- [Changelog](CHANGELOG.md), [proof audit](proof-audit.md), [literature review](literature-review.md), and [originality audit](originality-audit.md).
- [Chinese overview](中文成果说明.md) and [candidate author/disclosure note](author-and-ai.md).

## Build and verify

Run from the extracted directory. All paths are relative to the package. The final paper was built with Tectonic 0.17.0.

    tectonic paper1.tex --keep-logs

The installed TeX bundle must supply amsart, amsmath, amssymb, mathtools, geometry, hyperref, and the amsplain BibTeX style. Tectonic may fetch the bundle on its first invocation. A standard TeX Live installation can also build the sources:

    pdflatex paper1.tex
    bibtex paper1
    pdflatex paper1.tex
    pdflatex paper1.tex

The arithmetic scripts require Python 3.9 or later and use only the standard library.

    python audit.py
    python verify.py

The first command reproduces [computational-certificates.json](computational-certificates.json). The second checks the SHA-256 manifest and compares the generated certificate as parsed JSON. A rebuilt PDF may differ in timestamps, metadata, or rendering across TeX installations. Verify the distributed package before rebuilding if you want a byte-for-byte integrity check.

## What is computed

| Certificate item | Verified assertion |
| --- | --- |
| Budget samples | Signs and sums of the origin, branch, and infinity degree contributions for \(1\le s\le179\). |
| Quartics | Five exact evaluations of each degree-at-most-four identity, plus the complete positive-coefficient expansions after shifting by 10 or 20. |
| Thin-gap samples | Transfer, separation, and contact inequalities at both residual endpoints for fixed sample values of \(s,h,d\). The sample endpoint integers are not required to be prime. |
| Extension samples | Independently computed low-index Schröder numbers, digit products and tail coefficients, including the unit \((\rho/V)(0)\) and the repeated-zero implication in sampled characteristics. The script does not count extension-field roots at the theorem thresholds. |
| Sun’s boundary slice | Direct evaluations of \(F_{p-1}\) at nonzero elements in ten small prime fields and comparison with the formula derived from Sun’s theorem. |

The complete claims rely on the proofs in the paper. A finite certificate, a successful TeX build, or the earlier Lean components does not certify a full theorem.
