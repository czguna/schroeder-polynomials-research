# Theorem catalogue · 定理总表

Manuscript release **v1.0.0-preprint** (2026-12-04). [LaTeX catalogue](THEOREMS.tex) · [Machine-readable index](theorems.json) · [Notation](https://github.com/czguna/schroeder-polynomials-research/blob/main/AGENTS.md#notation) · [BibTeX](citations.bib)

The **T** entries are the main numbered theorems. The **S** entries are selected supporting results. All entries have written proofs and local proof audits. An entry does not establish independent mathematical verification or general acceptance. See [FORMALIZATION.md](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/FORMALIZATION.md) for the Lean components and [REPRODUCIBILITY.md](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/REPRODUCIBILITY.md) for finite calculations. The manuscripts await external peer review. The [quadratic witness conjecture](https://github.com/czguna/schroeder-polynomials-research/blob/main/OPEN_PROBLEMS.md) remains open.

Write $F_n(X)=\sum_{j=0}^n S_jX^{n-j}$ with $S_0=1$, and $r_q(F_n)=\deg\gcd(F_n,X^q-X)$ over $\mathbb{F}_p$ for $q=p^e$. Write $G_n$ for the splitting-field group over $\mathbb Q$ and $P(n)$ for the least prime with irreducible reduction, or $+\infty$ if none exists.

## Main results at a glance

- [P1-T01](#p1-t01) — Continuous superlinear non-splitting
- [P1-T02](#p1-t02) — Square-root deficit for linear factors
- [P1-T03](#p1-t03) — Half-diagonal extension-field root bound
- [P1-T04](#p1-t04) — Distinct nonzero roots of multiplicity prime to p
- [P1-T05](#p1-t05) — Parameterized bound for the number of prime-field roots
- [P2-T01](#p2-t01) — Symmetric group or a unique system of root pairs
- [P2-T02](#p2-t02) — Exact obstruction to irreducible reductions in twice-prime degree
- [P2-T03](#p2-t03) — Even-degree discriminants and absence of real roots
- [P3-T01](#p3-t01) — Digital support and the growing prime window
- [P3-T02](#p3-t02) — Diagonal bounds for extension roots and irreducible factors

## Superlinear Non-Splitting Ranges and Root Bounds for Schröder Polynomials over Finite Fields

[PDF](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper1/paper1.pdf) · [Zenodo version DOI 10.5281/zenodo.24856777](https://doi.org/10.5281/zenodo.24856777)

### P1-T01

**Continuous superlinear non-splitting** · 连续超线性非分裂

**Provenance.** Theorem 1.1 · Revision 2, preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper1/paper1-introduction.tex#L13)

Here complete splitting means $\deg\gcd(F_n,X^p-X)=n$, equivalently $F_n\mid X^p-X$ over $\mathbb{F}_p$.

For every integer $n\ge10000$ and prime $n<p\le n^{5/4}$,
the polynomial $F_n$ does not split completely over $\mathbb{F}_p$.
For every fixed $0<c<2^{1/4}$, the same conclusion holds for
all primes $n<p\le c n^{5/4}$ once $n$ is sufficiently large.

**Proof.** §5, Proof of Theorem 1.1 · [paper1-uniform.tex, line 172](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper1/paper1-uniform.tex#L172)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper1/proof-audit.md)

**Selected dependencies.** [P1-T05](#p1-t05).

### P1-T02

**Square-root deficit for linear factors** · 一次根的平方根级缺额

**Provenance.** Theorem 1.2 · Revision 2, preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper1/paper1-introduction.tex#L20)

For $n\ge160000$ and prime $n<p\le n^{5/4}$,
$$
r_p(F_n)\le n-1-\lfloor\sqrt n/4\rfloor.
$$
More generally, fix $c>0$ and $\eta\ge0$ with
$c^4/2+\eta c^2<1$. For all sufficiently large $n$ and all primes
$n<p\le c n^{5/4}$, the bound is $n-1-\lfloor\eta\sqrt n\rfloor$.

**Proof.** §6 · [paper1-uniform.tex, line 192](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper1/paper1-uniform.tex#L192)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper1/proof-audit.md)

**Selected dependencies.** [P1-T05](#p1-t05).

### P1-T03

**Half-diagonal extension-field root bound** · 半对角线扩域根数界

**Provenance.** Theorem 1.3 · Revision 2, preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper1/paper1-introduction.tex#L30)

Let $e\ge2$, $q=p^e$, and $n=(q-1)/2$. If $p$ is a prime
with $p\ge433$ and $p\equiv1\bmod4$, then
$$
r_q(F_n)\le n-1-\left\lfloor\frac{n-27}{7}\right\rfloor.
$$
If $p\ge7$ is prime and $p\equiv3\bmod4$, then
$X^{(p-1)/2}\mid F_n$ over $\mathbb{F}_p$.

**Proof.** §7 · [paper1-extensions.tex, line 3](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper1/paper1-extensions.tex#L3)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper1/proof-audit.md)

### P1-T04

**Distinct nonzero roots of multiplicity prime to p** · 重数与特征互素的不同非零根

**Provenance.** Theorem 1.4 · Revision 2, preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper1/paper1-introduction.tex#L40)

For every $n\ge2$ in odd characteristic $p$, at least
$\lfloor n/2\rfloor$ distinct nonzero roots of $F_n$ in
$\overline{\mathbb{F}}_p$ have multiplicities not divisible by $p$.

**Proof.** §3 · [paper1-roots.tex, line 6](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper1/paper1-roots.tex#L6)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper1/proof-audit.md)

### P1-T05

**Parameterized bound for the number of prime-field roots** · 参数化一次根数界

**Provenance.** Theorem 5.2 · Revision 2, preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper1/paper1-uniform.tex#L63)

For integer $s\ge1$, set $N_s=s(s+1)$, $C_s=s(s+1)(3s^2+s+11)/6$, and $B_s(h)=C_s+(N_s+1)h$. The gcd is over $\mathbb{F}_p$.

Let $h\ge0$, $K\ge3$, and $n>B_K(h)+100K+200$ be integers.
Set $U_s(h)=(s+1)n+s-B_s(h)-1$. For every prime $n<p\le U_K(h)$,
$$
\deg\gcd(F_n,X^p-X)\le n-h-1 .
$$

**Proof.** §5.3 · [paper1-uniform.tex, line 71](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper1/paper1-uniform.tex#L71)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper1/proof-audit.md)

## Ramification, Galois Groups, and Irreducible Reductions of Schröder Polynomials

[PDF](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2.pdf) · [Zenodo version DOI 10.5281/zenodo.24856798](https://doi.org/10.5281/zenodo.24856798)

### P2-T01

**Symmetric group or a unique system of root pairs** · 全对称群或唯一根配对

**Provenance.** Theorem 1.1 · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-introduction.tex#L16)

For every odd prime $m\ge5$, either $G_{2m}=S_{2m}$ or $G_{2m}$
preserves a unique system of pairs. In the second case the induced
group on the pairs is nonsolvable and doubly transitive.

**Proof.** §6 · [paper2-groups.tex, line 115](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-groups.tex#L115)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/proof-audit.md)

**Selected dependencies.** [P2-S02](#p2-s02), [P2-S03](#p2-s03), [P2-S04](#p2-s04).

### P2-T02

**Exact obstruction to irreducible reductions in twice-prime degree** · 二倍素数次数的无见证充要条件

**Provenance.** Theorem 1.2 · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-introduction.tex#L22)

Let $m\ge5$ be an odd prime. Then $P(2m)=+\infty$ if and only if, in
suitable pair coordinates, the actual permutation group $G_{2m}$ is
$$
 \bigl\{(v,h)\in\mathbb{F}_2^m\rtimes S_m:
           (-1)^{\sum_i v_i}=\operatorname{sgn}(h)\bigr\}.
$$
This group can occur only for $m\equiv5,7\pmod8$. For
$m\equiv1,3\pmod8$, infinitely many primes give irreducible
reduction of $F_{2m}$.

**Proof.** §7 · [paper2-groups.tex, line 168](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-groups.tex#L168) · [paper2-groups.tex, line 253](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-groups.tex#L253)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/proof-audit.md)

Existence has no upper bound on the witness prime. The manuscript does not show that the obstructing group occurs.

**Selected dependencies.** [P2-T01](#p2-t01), [P2-T03](#p2-t03), [P2-S03](#p2-s03).

### P2-T03

**Even-degree discriminants and absence of real roots** · 偶数次数判别式及无实根

**Provenance.** Theorem 1.3 · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-introduction.tex#L38)

For even $n\ge4$, $v_2(\operatorname{Disc} F_n)=n$ and
$$
 2^{-n}\operatorname{Disc} F_n\equiv (-1)^{n/2}(n+1)\pmod8 .
$$
The polynomial $F_n$ has no real roots. If its discriminant is a
rational square, then $8\mid n$.

**Proof.** §3 · [paper2-discriminant.tex, line 2](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-discriminant.tex#L2)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/proof-audit.md)

The manuscript gives its own proof of the mod-eight formula, also recorded in public Left to Solve notes. This attribution does not imply independent peer review.

### P2-S01

**Eisenstein irreducibility** · Eisenstein 不可约性

**Provenance.** §2 · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-introduction.tex#L47)

For every $j\ge1$, $S_j\equiv2\pmod4$. For every $n\ge1$, $F_n$ is $2$-Eisenstein, irreducible and separable over $\mathbb{Q}$. Its root field at $2$ is totally ramified of degree $n$; every root has valuation $1/n$ for $v_2(2)=1$.

**Proof.** §2 · [paper2-introduction.tex, line 47](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-introduction.tex#L47)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/proof-audit.md)

Catalogue wording paraphrases the unnumbered paragraph in Paper 2, Section 2. Irreducibility over the rationals is the stated Eisenstein consequence.

### P2-S02

**Root distances at 2** · 2 处根簇与根差

**Provenance.** Lemma 4.1 · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-local.tex#L8)

Let $n=rm$, where $r=2^a\ge2$, $m$ is odd, and $s=m(r-1)>1$.
At $2$ the roots fall into $m$ clusters of $r$ roots. With
$v_2(2)=1$, the difference of roots in different clusters has
valuation $1/n$, and that of distinct roots in one cluster has
valuation $1/s$.

**Proof.** §4 · [paper2-local.tex, line 8](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-local.tex#L8)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/proof-audit.md)

**Selected dependencies.** [P2-S01](#p2-s01).

### P2-S03

**Wild inertia and Frobenius on the local root pairs** · 局部根对上的野惯性与 Frobenius

**Provenance.** Proposition 4.2 · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-local.tex#L38)

Let $n=2m$ with $m>1$ odd, $f=\operatorname{ord}_m(2)$,
and $M$ the splitting field over $\mathbb{Q}_2$.
The wild inertia group is the additive group of $\mathbb{F}_{2^f}$.
On the pair labelled by $\lambda\in\mu_m(\mathbb{F}_{2^f})$ its flip
character is $u\mapsto\operatorname{Tr}_{\mathbb{F}_{2^f}/\mathbb{F}_2}(u\lambda^{-1})$.
The tame inertia quotient has order $m$. In exponent coordinates on
the labels, a generator acts by translation by $1$, and an arithmetic
Frobenius lift acts by $x\mapsto2x+b$ for some $b$.

**Proof.** §4 · [paper2-local.tex, line 38](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-local.tex#L38)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/proof-audit.md)

**Selected dependencies.** [P2-S02](#p2-s02).

### P2-S04

**Exclusion of all transitive affine pair groups** · 排除所有传递仿射根对群

**Provenance.** Proposition 5.3 · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-groups.tex#L71)

The pairs are a $G_{2m}$-invariant partition of the roots of $F_{2m}$, and the group in the statement is the induced action on those pairs.

For any odd prime $m$, the group on pairs, if present, is not
a subgroup of $\operatorname{AGL}_1(\mathbb{F}_m)$.

**Proof.** §5 · [paper2-groups.tex, line 71](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-groups.tex#L71)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/proof-audit.md)

**Selected dependencies.** [P1-T04](#p1-t04), [P2-S03](#p2-s03), [P2-S05](#p2-s05), [P2-S06](#p2-s06).

### P2-S05

**Single simple residue root rules out a pairing** · 唯一简单余根排除根配对

**Provenance.** Lemma 5.1 · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-groups.tex#L3)

If a monic separable polynomial over $\mathbb{Z}$ has a reduction with
exactly one root in $\mathbb{F}_p$, and that root is simple, its Galois
group cannot preserve pairs.

**Proof.** §5 · [paper2-groups.tex, line 3](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-groups.tex#L3)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/proof-audit.md)

### P2-S06

**Three nonzero residue roots of small multiplicity** · 至少三个低重数的不同非零余根

**Provenance.** Lemma 5.2 · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-groups.tex#L19)

For $m\ge7$ prime and each odd prime $p$, the reduction of
$F_{2m}$ has at least three distinct nonzero roots of
multiplicity at most two over $\overline{\mathbb{F}}_p$.

**Proof.** §5 · [paper2-groups.tex, line 19](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/paper2-groups.tex#L19)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper2/proof-audit.md)

**Selected dependencies.** [P1-T04](#p1-t04).

## Digital Structure and Frobenius Factorization of Schröder Polynomials

[PDF](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3.pdf) · [Zenodo version DOI 10.5281/zenodo.24856806](https://doi.org/10.5281/zenodo.24856806)

### P3-T01

**Digital support and the growing prime window** · 数位支集界与增长素数窗口

**Provenance.** Theorem 1.1 · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-digits.tex#L12)

For an odd prime $p$, let $b_p$ count the nonzero coefficients of
$E_p(t)=(1-6t+t^2)^{(p-1)/2}$ over $\mathbb{F}_p$. Then
$$
 \#\{0\le n\le X:S_n\not\equiv0\bmod p\}
   =O_p(X^{\log_p b_p}).
$$
Fix $p\equiv3\bmod4$. The number of degrees $2<n\le X$ with
irreducible reduction at $p$ is $O_p(X^{\log_p(p-1)})$.
For all but $O(X/(\log\log X)^2)$ degrees $2<n\le X$,
no prime in the following range gives irreducible reduction:
$$
 p\equiv3\pmod4,\qquad p\le\log X/(\log\log X)^2.
$$

**Proof.** §4 · [paper3-digits.tex, line 102](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-digits.tex#L102)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/proof-audit.md)

**Selected dependencies.** [P3-S01](#p3-s01).

### P3-T02

**Diagonal bounds for extension roots and irreducible factors** · 对角线扩域根数及不可约因子数界

**Provenance.** Theorem 1.2 · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-digits.tex#L28)

Let $p$ be an odd prime, $e,d\ge1$ integers, and $q=p^e$.
Then over $\mathbb{F}_p$,
$$
 \deg\gcd(F_q,X^{q^d}-X)\le 2^{d+1}.
$$
For every integer $L\ge1$ the total degree of the distinct
irreducible factors over $\mathbb{F}_p$ of degree at most $L$ is
at most $2^{L+2}-4$.
The number $M_q$ of distinct irreducible factors over $\mathbb{F}_p$
satisfies $M_q\le (1+o(1))q/\log_2 q$ uniformly as $q\to\infty$.

**Proof.** §§6–7 · [paper3-correspondence.tex, line 101](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-correspondence.tex#L101) · [paper3-correspondence.tex, line 118](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-correspondence.tex#L118)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/proof-audit.md)

**Selected dependencies.** [P3-S02](#p3-s02), [P3-S03](#p3-s03).

### P3-S01

**Middle digit and quadratic character sum** · 中位系数与二次特征和

**Provenance.** Proposition 3.1 · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-digits.tex#L79)

For the odd prime $p$, $E_p(t)=(1-6t+t^2)^{(p-1)/2}\in\mathbb{F}_p[t]$.

For $a=(p-1)/2$, the coefficient $[t^a]E_p$ is zero for
$p\equiv3\bmod4$. For $p\equiv1\bmod4$ it equals
$\binom{a}{a/2}(-16)^{a/2}\bmod p$, and is nonzero.

**Proof.** §3 · [paper3-digits.tex, line 79](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-digits.tex#L79)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/proof-audit.md)

### P3-S02

**Exact diagonal identity and Frobenius correspondence** · 对角线截断恒等式与全根对应

**Provenance.** §5, equations (1)–(2) · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-correspondence.tex#L1)

Let $q=p^e$ with $p$ odd prime and integer $e\ge1$. Put $D(X)=X^2-6X+1$. Over $\mathbb{F}_p$,
$$
2F_q(X)=(X-1)X^q-D(X)^{(q+1)/2}-3X+9.
$$
For $v\in\overline{\mathbb{F}}_p^{\times}$, put $x=3+v+2/v$ and $R(v,w)=2v^2+(v+2)w^2+3vw+2v$. Then $F_q(x)=R(v,v^q)/(v\,v^q)$. Every $x\in\overline{\mathbb{F}}_p$ has preimages $\{v,2/v\}$ under this projection, a singleton exactly when $v^2=2$.

**Proof.** §5 · [paper3-correspondence.tex, line 1](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-correspondence.tex#L1)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/proof-audit.md)

Catalogue wording restates equations (1)-(2) and the accompanying projection fibers. It divides equation (2) by two in odd characteristic.

### P3-S03

**Zero-dimensional ordinary and twisted chains** · 普通与扭转闭链均为零维

**Provenance.** Lemma 6.1 · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-correspondence.tex#L49)

Over $\overline{\mathbb F}_p$ for odd prime $p$, use the bidegree-$(2,2)$ homogenization of $R$ from P3-S02. For integer $d\ge1$, the scheme is in $(\mathbb P^1)^d$ on coordinates $v_0,\ldots,v_{d-1}$. Impose $R(v_i,v_{i+1})=0$ for $0\le i<d$, with $v_d=v_0$ (ordinary) or $v_d=2/v_0$ (twisted, using the projective involution).

Both chain schemes are zero-dimensional, and each has at most
$2^{d+1}$ geometric points.

**Proof.** §6 · [paper3-correspondence.tex, line 49](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-correspondence.tex#L49)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/proof-audit.md)

**Selected dependencies.** [P3-S02](#p3-s02).

### P3-S04

**Branch-locus obstruction to a self-map of the normalization** · 正规化曲线的分歧轨迹障碍

**Provenance.** Proposition 8.1 · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-obstructions.tex#L3)

$R$ denotes the bidegree-$(2,2)$ correspondence from P3-S02. The two maps project to its $v$- and $w$-coordinates.

The two projections $\pi_v,\pi_w$ from the smooth projective
normalization of $R=0$ have different branch loci in every
odd characteristic. There is no nonconstant self-map $A$
of this normalization with $\pi_w=\pi_v\circ A$.

**Proof.** §8 · [paper3-obstructions.tex, line 3](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-obstructions.tex#L3)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/proof-audit.md)

**Selected dependencies.** [P3-S02](#p3-s02).

### P3-S05

**Degree bound for fractional-linear Frobenius orbits** · 分式线性 Frobenius 轨道的次数界

**Provenance.** Proposition 8.2 · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-obstructions.tex#L31)

Here $p$ is prime, $s,e\ge1$ are integers and $a$ is a point of $\mathbb P^1(\overline{\mathbb F}_p)$.

For a fixed $k=\mathbb{F}_{p^s}$, suppose $a^{p^e}=A(a)$ on
$\mathbb P^1$, with $A\in\operatorname{PGL}_2(k)$.
If a $k$-rational function $\pi$ takes a finite value at
$a$, then $[\mathbb{F}_p(\pi(a)):\mathbb{F}_p]\le es|\operatorname{PGL}_2(k)|$.

**Proof.** §8 · [paper3-obstructions.tex, line 31](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-obstructions.tex#L31)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/proof-audit.md)

### P3-S06

**Persistence of an irreducible seed factor** · 不可约种子因子沿指数进程保留

**Provenance.** Proposition 8.3 · First preprint candidate · v1.0.0-preprint. [Statement source](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-obstructions.tex#L47)

Here $p$ is an odd prime and $e_0,e\ge1$ are integer exponents.

Fix an odd $p$, a positive integer $k$, and an integer $j$.
Let $q_0=p^{e_0}>|j|+2$. If an irreducible polynomial $g$
of degree $d$ over $\mathbb{F}_p$ divides $F_{kq_0+j}$, then it
divides $F_{kp^e+j}$ for $e\equiv e_0\bmod 2d$ with
$p^e>|j|+2$. Thus increasing the degree along this progression
retains a true factor once $kp^e+j>d$.

**Proof.** §8 · [paper3-obstructions.tex, line 47](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/paper3-obstructions.tex#L47)

**Audit.** Written proof in the identified preprint, with local audit. Independent mathematical validation is not established here. Full formalization and external peer review are pending. [Paper audit](https://github.com/czguna/schroeder-polynomials-research/blob/v1.0.0-preprint/papers/paper3/proof-audit.md)
