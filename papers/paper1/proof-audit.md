# Proof audit

Local recheck for revision 2, December 4, 2026. Each mathematical finding below has a proof location and a stated effect. The review did not identify a gap that changes the stated theorem ranges. It is not an external referee report.

## Scope and proof map

| Claim | Proof path in v2 | Check |
| --- | --- | --- |
| Theorems 1.1–1.2 | §§2, 4–6, with the parameterized estimate in §5 | Checked the exact reciprocal degrees, elimination, interval and gap coverage, recovery, and the integer thresholds. |
| Theorem 1.3 | §§2, 4–5, 7 | Checked which coefficients are obtained by digit extraction, nonvanishing of at least one tail coefficient, the denominator-clearing degree, the constant-field step, and all four pole cases. |
| Theorem 1.4 | §3 | Checked the coefficient contact at degree \(n\), radical denominator based only on nonzero multiplicities in \(\mathbb F_p\), and norm degree bound. |

## Differential elimination and the quartic budget

- **System and solution field.** The entries of the fundamental matrix differentiate using \((a-i)\binom ai=a\binom{a-1}i\), including the zero term when \(a=i\). Its diagonal is nonzero. For \(Dt\,d/dt\) on \(\mathbb F_p((t))\), coefficients in exponents not divisible by \(p\) must vanish in a constant. The constant field is exactly \(\mathbb F_p((t^p))\), also in the case \(q=p^e\) and \(p<n\).
- **Leading coefficient in the rank proof.** A derivative can kill an initial coefficient. The precise assertion is that the coefficient *at* \(t^w\) after \(\Delta^i\) equals \(a_w w^i\), including when it is zero. The determinant uses these coefficients after removing the initial powers and does not assume each derivative preserves its leading coefficient. Within each block the orders are \(-j\) and \(1,\ldots,s-b\), and across blocks the assumed disjointness of the translated bands forces them to be distinct modulo \(p\). These operations give a nonzero Vandermonde rather than an assumption of rank.
- **Origin.** With \(k_b=s-b\), the determinant valuation surplus in block \(b\) is at least \(\sum_{j=b}^{s-1}j+k_b(k_b+1)/2+2k_b b(d-1)\), hence at least \(sk_b\). Summing gives \(sN/2\). The orders used here are at \(O\), the \(u=1\) point.
- **Branch points.** The output germs remain independent over \(\overline{k}\) by their nonzero derivative determinant. Finite-dimensional echelon elimination makes their orders nonnegative and distinct. With \(z=Z\) and \(t-\alpha\) of \(z\)-order two, the order surplus \(M_s=N(N-1)/2-T_s\) at each of the two simple roots forces \(D^{\lceil M_s/2\rceil}\) in \(k[t]\). The common factor is independent of which row was deleted. It is coprime to the power of \(t\). The case \(s=1\) has \(M_s=0\) and budget \(5\).
- **Infinity and combination.** The point is \(u=-1\), not both points at infinity simultaneously. The \(J\) group has signed pole orders \(bd_P-r\) and the conjugate group has \(bd_P+j+1\). Subtracting the fundamental-matrix orders yields at most \(-bk_b\). The derivative rows increase the bound by at most \(N(N+1)-2i\) in the coordinate \(1/t\). Removing the two finite factors gives \(C_s=s(s+1)(3s^2+s+11)/6\). No degree bound on one branch is inferred from a valuation at the other branch.
- **Laurent classification and height.** The scalar dimension bound follows by division by a nonzero solution, descent in derivative order, and the one-dimensional constant kernel. The invertible derivative matrix supplies the matching independent basis. The norm of \(A_0+B_0Z\) has degree at most \(4s-2\), with a regular conjugate at \(O\). In the rational coordinate \(u\), numerator degree at most \(4s-2\) over denominator \((1+u)^{2s-1}\) gives the pre-division height bound. Dividing by \(t^{s-1}\) gives the asserted \(6s\) bound. The norm order estimate in \(t\) and the height estimate in \(u\) are separate arguments.

## Thin gaps and explicit thresholds

The numbered inequalities in §5 distinguish the arithmetic gap endpoints, transfer of the differential equation, and approximation orders at \(O\). After transfer, all terms below \(\min(p-1,sd_0)\) vanish by the uniqueness of the lowest occupied band. The term in the \(b=0,\ell=1\) band is the only possible one below \(p+n+2-s\) among those remaining. The two errors from \(1/P\) to \(J\) have orders \(d_0-1\) and \(d_0+\lambda\). Using \(\lambda\ge-3s-9\) gives absolute order \(n-3s-9\). Knowing \(\operatorname{ord}_O M=\lambda\) and \(\lvert\lambda\rvert\le6s+3\) yields relative order at least \(n-9s-12\). The recovery lemma uses this latter bound.

For the rational function \((V-V_*)/H_0\), the two estimates are *per point*: \(n+1+\operatorname{ht}V_*\) at each of \(I_-,I_\infty\), and \(\operatorname{ht}V_*+1\) as an upper bound at any point over finite \(t\). Neither is used as a bound for the sum of the pole orders. The characteristic exceeds all the individual bounds, and each pole of a rational \(p\)-th power has order divisible by \(p\). Therefore the function is constant. The zero at \(O\) contradicts the pole at \(O'\) after substituting \(V=V_*\).

For \(x=\lfloor n^{1/4}\rfloor\), the polynomial differences after substituting \(z=x-10\) or \(z=x-20\) have strictly positive constant terms and nonnegative integer coefficients. This proves the two comparisons for all \(x\) above the thresholds, without relying on decimal ratios. The finite gap and budget samples independently check the expressions appearing in the proof, but the stated inequalities for general parameters use the symbolic bounds in the text.

## Extension-field proof

The recurrence is applied to the *low* indices \(m+1,m+2\), with \(m=(p-1)/2\). Their simultaneous vanishing propagates backward using only divisors \(1,\ldots,m\). For the upper-bound case their contributions through the quadratic Frobenius identity are exact, because the relevant low digits of the \(Z\)-coefficients are \(m+2,m+3<p\), and are at least 2. The two possible nonzero values of \((\rho/V)(0)\) are \(m+2\) and \(m+3\) in \(\mathbb F_p\); neither vanishes. For the repeated-zero result the different low interval is \(2,\ldots,m+1\). At \(p=3\) the interval alone certifies only \(X\mid F_n\), and no claim for characteristic two follows from this argument.

When \(n=(q-1)/2\), the two band centers modulo \(p\) are \(0\) and \(m+d+1\), and their cyclic spacings are at least \((p-5)/2\). With \(h=\lfloor(n-27)/7\rfloor\), denominator clearing gives degree at most \(q-n+25+7h\le q-2\), against order \(q-1\). The approximation after rescaling is at least \((p-9)/2\); relative order at least \((p-15)/2\) is strictly greater than \(208\) even at \(p=433\). This yields a rational solution of height at most 66. The four possible locations of a pole are checked separately, using pole-order increase at regular non-branch points and congruences at \(O,O'\), the branch points, and the points at infinity. In particular, \(n+1\equiv(p+1)/2\bmod p\) does not vanish, so a constant solution forces \(\rho=0\), contrary to the unit condition.

## Status

The new draft makes the potentially misleading leading-coefficient wording, point names and hypotheses explicit. None of these edits changes the mathematical claims. The overlap with Sun’s boundary result is an attribution correction, not a proof repair. The source package contains exact arithmetic checks and finite samples; neither they, checksums, LaTeX compilation, nor earlier project Lean components verify any complete main theorem. The unavailable Eu–Liu–Yeh full text is a literature issue, not an input to the proofs.
