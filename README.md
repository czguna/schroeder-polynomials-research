# Schröder Polynomials Research

The large Schröder numbers $S_j$ form [OEIS A006318](https://oeis.org/A006318). Let $F_n(X)=\sum_{j=0}^nS_jX^{n-j}$ and let $P(n)$ be the least prime at which $F_n$ is irreducible, with $P(n)=+\infty$ if no such prime exists. Sun's conjecture asks whether $P(n)<n(n+1)$ for every $n>2$.

**The original conjecture remains open. This repository presents partial mathematical results, proof manuscripts, computational certificates, and selected formalized lemmas.** The manuscripts are available as preprint candidates. [Downloads](https://github.com/czguna/schroeder-polynomials-research/releases/tag/v1.0.0-preprint) · [中文说明](README.zh-CN.md)

## Papers

Zenodo preserves the exact version of each preprint. [Paper 1 version DOI](https://doi.org/10.5281/zenodo.24856777) · [Paper 2 version DOI](https://doi.org/10.5281/zenodo.24856798) · [Paper 3 version DOI](https://doi.org/10.5281/zenodo.24856806)

The three manuscripts are by **Chen ZG**, an independent researcher. ChatGPT and Codex assisted the project. [Paper landing pages](https://czguna.github.io/schroeder-polynomials-research/) · [AI research disclosure](AI_DISCLOSURE.md)

The [final discoverability audit](FINAL-RELEASE-AUDIT.md) documents statement checks, archival identifiers and the status of the manuscript metadata.

Find a result by topic in the [research index](RESEARCH_INDEX.md). For exact statements and versioned proof locators use the [theorem catalogue](THEOREMS.md) and [theorem JSON](docs/theorems.json). The [agent guide](AGENTS.md) records the notation and verification boundaries. Individual [BibTeX citations](CITATIONS.bib) are available.

| Paper | Results and scope | Files |
| --- | --- | --- |
| **Superlinear Non-Splitting Ranges and Root Bounds for Schröder Polynomials over Finite Fields** / **Schröder 多项式在有限域上的超线性非分裂范围与根数界** | For $n\ge10^4$ and prime $n<p\le n^{5/4}$, $F_n\nmid X^p-X$. For $n\ge160000$ in that prime range there are at most $n-1-\lfloor\sqrt n/4\rfloor$ distinct roots. The paper also treats the stated extension conditions at $n=(p^e-1)/2$ and gives a lower bound for distinct effective nonzero roots in odd characteristic. Complete written proofs, local audit in v2. | [PDF](papers/paper1/paper1.pdf) · [TeX](papers/paper1/paper1.tex) · [Audit](papers/paper1/proof-audit.md) |
| **Ramification, Galois Groups, and Irreducible Reductions of Schröder Polynomials** / **局部分歧、伽罗瓦群与 Schröder 多项式的不可约约化** | At degree $2m$ for odd prime $m\ge5$, the group is symmetric or pairs are preserved with a nonsolvable doubly transitive pair action. Exactly one group type can obstruct every prime witness, and only for $m\equiv5,7\bmod8$. The other two residues give unbounded existence. Includes discriminant and local proofs. Complete written proofs and local audit. | [PDF](papers/paper2/paper2.pdf) · [TeX](papers/paper2/paper2.tex) · [Audit](papers/paper2/proof-audit.md) |
| **Digital Structure and Frobenius Factorization of Schröder Polynomials** / **Schröder 多项式的数位结构与 Frobenius 分解** | For almost all degrees through $X$, no $p\equiv3\bmod4$ up to $\log X/(\log\log X)^2$ gives irreducibility. At $q=p^e$ for odd $p$, there are at most $2^{d+1}$ distinct roots in $\mathbb F_{q^d}$ for $d\ge1$. Includes factor bounds and scoped orbit obstructions. Complete written proofs and local audit. | [PDF](papers/paper3/paper3.pdf) · [TeX](papers/paper3/paper3.tex) · [Audit](papers/paper3/proof-audit.md) |

The research began with parametric non-splitting and moved to differential elimination, local valuations, residue group actions, and exact Frobenius correspondence. See the [milestones](research-notes/milestones/README.md), [proof map](proofs/README.md), and [literature and originality audit](audits/originality-and-literature.md).

## Reproduce

From the extracted repository root, run **python computation/tests/verify.py** with Python 3.9 or later. For clean PDF builds install Tectonic and run the same command with **--build**. Lean is optional for the finite calculations. Follow the pinned Lean and Mathlib instructions in [REPRODUCIBILITY.md](REPRODUCIBILITY.md) for the selected formalized lemmas.

## Status and feedback

The quadratic witness bound and unbounded existence in all degrees are open. No actual instance of the obstructing group is known. Main theorem chains are not fully formalized and the manuscripts await external peer review. See [research status](RESEARCH_STATUS.md), [formalization](FORMALIZATION.md), and the [AI disclosure](AI_DISCLOSURE.md).

For citation use the exact manuscript title, candidate version date, and theorem or section. Use the individual references in [CITATIONS.bib](CITATIONS.bib) for papers and [CITATION.cff](CITATION.cff) for the repository. After publication, feedback can identify the title, section and equation, and attach a minimal calculation or counterexample when relevant.
