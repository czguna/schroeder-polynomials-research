# Reproducibility

Run the following from the extracted repository, with Python 3.9 or later. The standard-library arithmetic checks need no network, no original workspace, and no specialist Python packages.

    python computation/tests/verify.py
    python computation/scripts/audit_papers23.py --check

The first command also checks SHA-256 and reproduces Paper 1's JSON from its local audit script. The Papers 2–3 certificate independently compares the Schröder coefficient recurrence against the binomial Catalan formula through degree 446. It computes 10 exact Sylvester discriminants, five complete prime-field simple-root evaluations with derivative checks, exceptional permutation-group degree arithmetic, seven digital samples, and 40 diagonal gcd degrees with additional direct evaluations. See the [certificate](computation/certificates/papers23.json). These are finite checks as labeled in the manuscripts.

## Clean PDF build

Install Tectonic 0.17.0 or compatible and allow it to initialize its TeX bundle locally. The tested version is 0.17.0. Then run

    python computation/tests/verify.py --build

The command copies the LaTeX and bibliography to temporary directories, independently builds each manuscript, and checks the final TeX logs. The alternative is to run a standard TeX Live build in each paper directory with LaTeX, BibTeX, and two more LaTeX passes. The package requires amsart, geometry, mathtools, amssymb, hyperref and the amsplain style. The distributed PDFs were checked visually. Builds on different operating systems may produce different PDF bytes.

## Lean components

In a new directory with Git and Elan installed, obtain Mathlib at the named tag and use its pinned Lean toolchain.

    git clone --branch v4.19.0 --depth 1 https://github.com/leanprover-community/mathlib4.git
    cd mathlib4
    lake exe cache get
    lake env lean /path/to/repository/lean/BandArithmetic.lean

Repeat the last command for the source files named in [FORMALIZATION.md](FORMALIZATION.md). Replace the example path with the location of the local release or pass a relative path. The publication candidate includes no third-party environment, cache or executable.
