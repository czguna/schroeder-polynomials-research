# Open problems

These questions concern OEIS A006318. See [notation](AGENTS.md#notation) and the [theorem catalogue](THEOREMS.md) for proved results.

| ID | Question | Specific missing step and current boundary | 中文 |
| --- | --- | --- | --- |
| OP-01 | Is $P(n)<n(n+1)$ for every $n>2$? | A direct construction needs a full Frobenius orbit with a prime below the quadratic cutoff. A counting approach needs a positive **uniform** lower bound for witness primes in that range. Fixed-degree Chebotarev and finite witness lists give different statements. | 原始二次上界 |
| OP-02 | Does every $F_n$, $n>2$, have an irreducible reduction at some prime? | For an irreducible separable polynomial over $\mathbb Q$, this is equivalent to a full cycle in its global group. [P2-T02](THEOREMS.md#p2-t02) gives one twice-prime family and an exact remaining obstruction for twice-prime degrees. A global argument for all degrees remains missing. | 所有次数的无上界见证 |
| OP-03 | Does the parity subgroup in [P2-T02](THEOREMS.md#p2-t02) occur for an actual $F_{2m}$, $m$ prime? | Only $m\equiv5,7\bmod8$ remain possible. One would need an identified actual Galois group, or a new restriction ruling out the even flip kernel in these residues. There is no verified occurrence. | 候选群的实际出现 |
| OP-04 | Can one close the prime-degree complete non-splitting reduction? | [P1-T01](THEOREMS.md#p1-t01) covers the stated superlinear range. The remaining task is to exclude $F_n\mid X^p-X$ at every still-uncovered pair of primes $n>3$ and $n<p<n(n+1)$. | 完全非分裂归约的剩余素数区间 |
| OP-05 | Can one uniformly produce a prime for the prime-degree Frobenius-existence reduction? | For prime $n>3$ seek an odd prime $p<n(n+1)$ with $F_n\mid X^{p^n}-X$. That divisibility forces squarefreeness and restricts factor degrees to $1,n$. An irreducible witness in the same range additionally needs non-splitting at the very same prime. | 独立的 Frobenius 存在性条件 |
| OP-06 | Can a nonlinear Frobenius construction give a full orbit for an explicitly infinite family? | At degree $q=p^e$, [P3-S02](THEOREMS.md#p3-s02) identifies all roots and [P3-T02](THEOREMS.md#p3-t02) bounds short orbit contributions. What is missing is one projected point of exact degree $q$, or a proof that the projected distinct roots form one orbit. Any proposed witness family also needs an infinitude and prime-size proof. | 非线性全周期构造 |
| OP-07 | Can one improve the continuous non-splitting exponent beyond $5/4$ by this approach? | [P1-T05](THEOREMS.md#p1-t05) uses a quartic degree budget and careful gap control. An alternative state construction or new cancellation would have to improve the order of the budget while preserving the gap argument. | 改进连续非分裂指数 |

The [main problem](https://lefttosolve.com/p/oeis-a006318), [non-splitting step](https://lefttosolve.com/p/oeis-a006318.R1.H1.R1.H2) and [Frobenius-existence step](https://lefttosolve.com/p/oeis-a006318.R1.H1.R1.H1) have separate statements. A formal submission would need to prove the exact applicable target.
