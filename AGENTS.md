# Guide for mathematical research agents

**Start with [RESEARCH_INDEX.md](RESEARCH_INDEX.md) and [THEOREMS.md](THEOREMS.md).** The theorem catalogue records each claim's assumptions, version, proof and audit. Cite the stable catalogue ID together with the original paper's theorem number. Example: P1-T01 = Paper 1, Theorem 1.1, release v1.0.0-preprint.

## Reading order and dependencies

1. Read [Paper 1, preliminaries](papers/paper1/paper1-prelim.tex) for the generating function and notation. Read [the effective-root argument](papers/paper1/paper1-roots.tex) for the shortest proof of the shared root lower bound [P1-T04](THEOREMS.md#p1-t04).
2. For complete splitting, read [Paper 1, differential elimination](papers/paper1/paper1-elimination.tex) before [the parameter theorem and gap argument](papers/paper1/paper1-uniform.tex). For extension roots at degree $(q-1)/2$, read [Paper 1, extensions](papers/paper1/paper1-extensions.tex).
3. For irreducible reductions without a bound on the witness, read [Paper 2, discriminants](papers/paper2/paper2-discriminant.tex) and [local inertia](papers/paper2/paper2-local.tex) before [global groups](papers/paper2/paper2-groups.tex). Paper 2 repeats the proof of P1-T04 where needed for the affine exclusion. The group classification and Chebotarev are cited external inputs.
4. For finite-field factorization at degree $q=p^e$, read [Paper 3, digits](papers/paper3/paper3-digits.tex), [closed Frobenius chains](papers/paper3/paper3-correspondence.tex) and [orbit obstructions](papers/paper3/paper3-obstructions.tex). The digit law for central Delannoy numbers is shared with Paper 1. Paper 3's closed-chain proof does not require Paper 1's differential elimination.

## Notation

| Symbol | Meaning |
| --- | --- |
| $S_j$ | The $j$-th large Schröder number, with $S_0=1$, OEIS A006318. The same glyph $S_m$ in group-theoretic contexts denotes the symmetric group. |
| $F_n(X)$ | $\sum_{j=0}^n S_j X^{n-j}$; monic of degree $n$. State the base field when passing to a reduction. |
| $p,q,e,d$ | Rational prime $p$, prime power $q=p^e$, integers $e,d\ge1$. In Paper 3 the root count is over $\mathbb F_{q^d}$, while factors are counted over $\mathbb F_p$. |
| $r_q(F_n)$ | $\deg\gcd(F_n,X^q-X)$ over $\mathbb F_p$, the number of **distinct** roots in $\mathbb F_q$. |
| $P(n)$ | The smallest prime with irreducible reduction, or $+\infty$ when none exists. |
| $G_n$ | Galois group of the splitting field of $F_n$ over $\mathbb Q$, acting on the roots. |
| $D(t),Z(t),W(t)$ | $D(t)=1-6t+t^2$, $Z=\sqrt D$ with constant term 1, and $W=Z^{-1}$. The central Delannoy numbers are the coefficients of $W$. |
| $R(v,w),\iota$ | Paper 3 correspondence $R=2v^2+(v+2)w^2+3vw+2v$ and fiber involution $\iota(v)=2/v$. |
| $v_2$ | The normalized 2-adic valuation, $v_2(2)=1$, unless the proof explicitly rescales it. |

## Verification and attribution

Treat the catalogue as an index of preprint claims with written arguments. A local audit, a matching catalogue, or an AI summary does not establish independent mathematical verification. Do not present a claim whose proof you have not independently checked as a generally accepted theorem. When relying on one, cite it as a result stated and argued in the identified preprint, and report any unresolved proof or attribution issues.

- **Written proof.** Start at the cited TeX location and read its full hypotheses. Use the [unified proof audit](audits/proof-audit.md) and the per-paper audits. The manuscripts have local mathematical audits and await external peer review.
- **Formal proof.** [FORMALIZATION.md](FORMALIZATION.md) and the [kernel transcript](lean/kernel-check.txt) identify selected components in Lean and Mathlib 4.19.0. The complete central theorem chains remain paper proofs.
- **Finite computation.** Run **python computation/tests/verify.py** from the repository root to check hashes and reproduce the recorded certificates. Add **--build** for isolated paper builds. See [REPRODUCIBILITY.md](REPRODUCIBILITY.md) for dependencies. Arithmetic examples certify the listed cases.
- **Open or conditional.** See [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md) and [FAILED_APPROACHES.md](FAILED_APPROACHES.md). Complete non-splitting, unbounded witness existence, and the original quadratic bound have different quantifiers.
- **Citation.** Use [CITATIONS.bib](CITATIONS.bib) and the [tagged release](https://github.com/czguna/schroeder-polynomials-research/releases/tag/v1.0.0-preprint). The [machine-readable theorem index](docs/theorems.json) retains exact LaTeX statements and proof locators. Confirm author and DOI metadata before adding it to a bibliographic record.

### 中文导读

先按主题查看研究索引，再用定理稳定编号定位精确假设和完整证明。引用时同时注明论文原编号和发布版本。论文一的半对角线 $n=(q-1)/2$、论文三的对角线 $n=q$ 适用范围不同。Lean 日志仅覆盖所列组件，原猜想仍开放。

尚未独立核查的证明应明确归于相应预印本，不得当作公认定理引用。索引一致、哈希匹配和人工或工具本地审计均不等于外部同行评审。
