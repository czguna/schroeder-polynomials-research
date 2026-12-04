"""Reproduce the finite checks for papers 2 and 3 with Python 3.9+."""
import argparse
import json
from math import comb, factorial
from pathlib import Path

CERT = Path(__file__).resolve().parents[1] / "certificates" / "papers23.json"


def schroeder(n):
    values = [1]
    for j in range(1, n + 1):
        values.append(values[-1] + sum(values[i] * values[j - 1 - i] for i in range(j)))
    return values


def binomial_schroeder(n):
    return sum(comb(n + k, 2 * k) * (comb(2 * k, k) // (k + 1))
               for k in range(n + 1))


def product(f, g, p):
    result = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            result[i + j] += a * b
    return [a % p for a in result]


def remainder(f, g, p):
    f = [a % p for a in f]
    inverse = pow(g[-1], -1, p)
    while f and f[-1] == 0:
        f.pop()
    while len(f) >= len(g):
        scale = f[-1] * inverse
        offset = len(f) - len(g)
        for i, b in enumerate(g):
            f[offset + i] = (f[offset + i] - scale * b) % p
        while f and f[-1] == 0:
            f.pop()
    return f


def power(f, e, p, modulus=None):
    result = [1]
    while e:
        if e & 1:
            result = product(result, f, p)
            if modulus:
                result = remainder(result, modulus, p)
        e //= 2
        if e:
            f = product(f, f, p)
            if modulus:
                f = remainder(f, modulus, p)
    return result


def gcd_degree(f, g, p):
    while g:
        f, g = g, remainder(f, g, p)
    return len(f) - 1


def evaluate(coefficients, x, p):
    value = 0
    for a in coefficients:
        value = (value * x + a) % p
    return value


def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1


def determinant(matrix):
    """Fraction-free Bareiss determinant with row pivoting."""
    size = len(matrix)
    previous = sign = 1
    for k in range(size - 1):
        pivot_row = next((i for i in range(k, size) if matrix[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            matrix[k], matrix[pivot_row] = matrix[pivot_row], matrix[k]
            sign = -sign
        pivot = matrix[k][k]
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                value, residual = divmod(pivot * matrix[i][j] - matrix[i][k] * matrix[k][j],
                                         previous)
                assert residual == 0
                matrix[i][j] = value
            matrix[i][k] = 0
        previous = pivot
    return sign * matrix[-1][-1]


def discriminant(desc):
    n = len(desc) - 1
    derivative = [(n - i) * a for i, a in enumerate(desc[:-1])]
    size = 2 * n - 1
    matrix = [[0] * i + desc + [0] * (size - i - len(desc)) for i in range(n - 1)]
    matrix += [[0] * i + derivative + [0] * (size - i - len(derivative)) for i in range(n)]
    return (-1) ** (n * (n - 1) // 2) * determinant(matrix)


def order_of_two(m):
    current = 2 % m
    order = 1
    while current != 1:
        current = 2 * current % m
        order += 1
    return order


def paper2(values):
    simple_roots = []
    for n, p, root, slope in [(6, 7, 0, 2), (10, 5, 3, 3), (82, 11, 6, 9),
                              (86, 5, 1, 2), (446, 5, 1, 2)]:
        desc = values[:n + 1]
        by_sum = [binomial_schroeder(i) % p for i in range(n + 1)]
        assert [a % p for a in desc] == by_sum
        evaluations = [evaluate(desc, x, p) for x in range(p)]
        assert evaluations == [sum(a * pow(x, n - i, p) for i, a in enumerate(by_sum)) % p
                               for x in range(p)]
        assert [x for x in range(p) if evaluations[x] == 0] == [root]
        derivative = [(n - i) * a for i, a in enumerate(desc[:-1])]
        assert evaluate(derivative, root, p) == slope
        simple_roots.append(dict(n=n, p=p, root=root, derivative=slope, values=evaluations))
    assert values[14] % 3 == binomial_schroeder(14) % 3 == 0
    disc_rows = []
    for n in range(4, 23, 2):
        disc = discriminant(values[:n + 1])
        assert v2(disc) == n and disc // (2 ** n) % 8 == ((-1) ** (n // 2) * (n + 1)) % 8
        disc_rows.append(dict(n=n, discriminant=str(disc), unit_mod_8=(disc // 2 ** n) % 8))
    exceptions = [(5, factorial(5)), (11, 2 * 443520)]
    assert all(order_of_two(m) > v2(order) for m, order in exceptions)
    assert order_of_two(7) == 3
    for m, b in ((17, 4), (257, 8), (65537, 16)):
        assert order_of_two(m) == 2 * b
    return dict(simple_roots=simple_roots, S14_mod_3=0, discriminants=disc_rows,
                exceptional_orders=[dict(m=m, wild_rank=order_of_two(m), order_cap=order)
                                    for m, order in exceptions])


def paper3(values):
    digit_rows = []
    for p in (3, 5, 7, 11, 17, 41, 101):
        a = (p - 1) // 2
        digits = power([1, -6, 1], a, p)
        middle = 0 if a % 2 else comb(a, a // 2) * pow(-16, a // 2, p) % p
        assert digits[a] == middle
        h = product(digits, [1, -6, 1], p)

        def digit_product(i):
            value = 1
            while i:
                i, low = divmod(i, p)
                value = value * digits[low] % p
            return value

        for n in range(1, 161):
            u, low = divmod(n + 1, p)
            coefficient = h[low] * digit_product(u)
            if low <= 1 and u:
                coefficient += h[p + low] * digit_product(u - 1)
            assert (coefficient + 2 * values[n]) % p == 0
        digit_rows.append(dict(p=p, nonzero_digits=sum(a != 0 for a in digits), middle=middle))

    field_rows = []
    for p, e in [(3, 1), (3, 2), (3, 3), (5, 1), (5, 2), (7, 1),
                 (7, 2), (11, 1), (13, 1), (41, 1)]:
        q = p ** e
        f = [a % p for a in reversed(values[:q + 1])]
        h = power([1, -6, 1], (q + 1) // 2, p)
        expected = [-a for a in h]
        expected[0] += 9
        expected[1] -= 3
        expected[q] -= 1
        expected[q + 1] += 1
        assert [a % p for a in expected] == [2 * a % p for a in f] + [0]
        for v in range(1, p):
            w = pow(v, q, p)
            x = (3 + v + 2 * pow(v, -1, p)) % p
            curve = 2 * v * v + (v + 2) * w * w + 3 * v * w + 2 * v
            assert (v * w * evaluate(reversed(f), x, p) - curve) % p == 0
        z = [0, 1]
        degrees = []
        for d in range(1, 5):
            z = power(z, q, p, modulus=f)
            diff = (z + [0] * max(0, 2 - len(z))).copy()
            diff[1] -= 1
            degree = gcd_degree(f, remainder(diff, f, p), p)
            assert degree <= min(q, 2 ** (d + 1))
            if e == d == 1:
                assert degree == sum(evaluate(reversed(f), x, p) == 0 for x in range(p))
            degrees.append(degree)
        field_rows.append(dict(p=p, e=e, q=q, gcd_degrees_d1_to_4=degrees))
    return dict(digit_counts=digit_rows, coefficient_check_n_max=160, diagonal_samples=field_rows)


def certificate():
    values = schroeder(446)
    assert all(a == binomial_schroeder(n) for n, a in enumerate(values))
    assert all(a % 4 == 2 for a in values[1:])
    return dict(coefficient_check_n_max=446, paper2=paper2(values), paper3=paper3(values))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument("--check", action="store_true")
    actions.add_argument("--write", action="store_true")
    args = parser.parse_args()
    output = certificate()
    encoded = json.dumps(output, indent=2, sort_keys=True) + "\n"
    if args.write:
        CERT.write_text(encoded, encoding="utf-8")
    elif args.check:
        if json.loads(CERT.read_text(encoding="utf-8")) != output:
            raise SystemExit("Papers 2–3 certificate mismatch.")
        print("Papers 2–3 arithmetic certificate reproduced.")
    else:
        print(encoded, end="")


if __name__ == "__main__":
    main()
