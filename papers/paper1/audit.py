"""Exact arithmetic for this source package. No workspace or network dependency."""

from fractions import Fraction
from math import comb, isqrt
import json


def budget(s):
    c = Fraction(s * (s + 1) * (3*s*s + s + 11), 6)
    assert c.denominator == 1
    return int(c)


def loss(s, h):
    return budget(s) + (s*(s+1)+1)*h


def shift(coefficients, a):
    return [sum(c * comb(i, j) * a**(i-j)
                for i, c in enumerate(coefficients) if i >= j)
            for j in range(len(coefficients))]


def budget_and_thresholds():
    for s in range(1, 180):
        n = s*(s+1)
        origin = sum(s*(s-b) for b in range(s))
        branch = n*(n-1)//2 - sum(j*j for j in range(1,s+1))
        infinity = sum(b*(s-b) for b in range(s))
        assert origin == s*n//2
        assert infinity == n*(s-1)//6 and branch >= 0
        assert n*(n+1)-infinity-origin-branch == budget(s)
    # A degree <=4 polynomial identity is certified by five exact values.
    for x in range(5):
        k = x+1
        assert 6*(budget(k)+100*k+200) == 3*x**4+16*x**3+42*x**2+659*x+1830
        weighted = budget(k) + (k*(k+1)+1)*Fraction(k*k,4) + 100*k+200
        assert 12*weighted == 9*x**4+47*x**3+114*x**2+1345*x+3669
    shifted = [shift([-1830,-659,-42,-16,3],10),
               shift([-3669,-1345,-114,-47,3],20)]
    assert shifted == [[1380,5701,1278,104,3],[27831,33695,4266,193,3]]
    assert all(c > 0 for row in shifted for c in row)
    return {"budget_samples": 179, "quartic_identity_points": list(range(5)),
            "threshold_difference_coefficients": shifted}


def gap_samples():
    count = 0
    for s in range(2,80):
        for h in (0,1,8,77):
            n = loss(s,h)+100*s+201
            for d in (1,2):
                d0 = n+d
                for r in (s-1-loss(s-1,h),4*s+9):
                    p = s*n+r  # endpoint surrogate, not assumed prime
                    assert p > n+3 and p-(s-1)*(d0+1) > 4*s+1
                    assert p-n+loss(s,h) < min(p-1,s*d0)
                    assert (s-1)*(d0+1)+3*s < min(p-1,s*d0)
                    assert -3*s-9 <= s*d-r <= loss(s-1,h)+s+1 < n-3*s-9
                    assert n-9*s-12 > 54*s+100 and 2*n-5*s-3 > n+18*s+31
                    count += 1
    return count


def delannoy(j):
    return sum(comb(j,i)*comb(j+i,i) for i in range(j+1))


def schroeder(j):
    return sum(comb(j+i,2*i)*(comb(2*i,i)//(i+1)) for i in range(j+1))


def reduced_square_root(p):
    """Coefficients of E=D^((p-1)/2) by the derivative equation."""
    m = (p-1)//2
    coeffs = [1]
    for j in range(1,p):
        prev = coeffs[j-2] if j >= 2 else 0
        value = -6*(m-j+1)*coeffs[-1] + (2*m-j+2)*prev
        coeffs.append(value*pow(j,-1,p) % p)
    return coeffs


def digit_product(j, p, coefficients):
    result = 1
    while j:
        j,i = divmod(j,p)
        result = result*coefficients[i] % p
    return result


def extension_samples():
    results = []
    for p in (3,7,11,13,17,433,457,1931):
        assert all(p%d for d in range(2,isqrt(p)+1))
        m = (p-1)//2
        E = reduced_square_root(p)
        assert all(delannoy(i)%p == E[i] for i in {0,1,m,p-1})
        H = [sum(E[j-i]*a for i,a in enumerate((1,-6,1))
                 if 0 <= j-i < p)%p for j in range(p+2)]
        assert (E[m] == 0) == (p%4 == 3)
        for e in (2,3):
            q = p**e
            n,v = (q-1)//2,(p**(e-1)-1)//2
            wv = digit_product(v,p,E)
            assert wv == pow(delannoy(m),e-1,p)

            def from_truncation(j):
                index = j+1
                z = sum(H[i]*digit_product((index-i)//p,p,E)
                        for i in range(index%p,min(index,p+1)+1,p))
                return -pow(2,-1,p)*z % p

            if p%4 == 1:
                low = [schroeder(m+1)%p, schroeder(m+2)%p]
                tail = [from_truncation(n+1),from_truncation(n+2)]
                assert tail == [wv*a%p for a in low] and any(tail)
                d = 1 if tail[0] else 2
                rho = (n+d+1)%p
                assert rho == (m+d+1)%p != 0
                if p >= 433:
                    assert (p-15)//2 > 208
                result = {"tail_coefficients_mod_p": tail, "rho_over_V_at_origin": rho}
            else:
                assert all(from_truncation(n-j) == 0 for j in range(m))
                result = {"zero_root_multiplicity_lower_bound": m}
            if n <= 150:
                for j in range(1,n+3):
                    assert from_truncation(j) == schroeder(j)%p
            results.append({"p":p,"e":e,"n":n,**result})
    return results


def sun_boundary_samples():
    cases = 0
    for p in (3,5,7,11,13,17,19,23,29,31):
        for x in range(1,p):
            D = (x*x-6*x+1)%p
            legendre = 0 if D == 0 else (1 if pow(D,(p-1)//2,p) == 1 else -1)
            actual = sum(schroeder(j)*pow(x,p-1-j,p) for j in range(p))%p
            assert actual == (1+D*pow(2*x,-1,p)*(1-legendre))%p
            if actual == 0:
                assert (x*x-5*x+1)%p == 0
            cases += 1
    return cases


if __name__ == "__main__":
    print(json.dumps({"budget_and_thresholds":budget_and_thresholds(),
                      "thin_gap_endpoint_samples":gap_samples(),
                      "extension_identity_samples":extension_samples(),
                      "sun_boundary_evaluations":sun_boundary_samples()},
                     indent=2,sort_keys=True))
