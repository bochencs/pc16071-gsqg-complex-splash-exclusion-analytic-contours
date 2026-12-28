"""Exact checks of the SQG logarithmic residue and contact-order linear system."""
from collections import defaultdict
from fractions import Fraction
from math import comb, factorial


def multiply(left, right, degree):
    result = defaultdict(Fraction)
    for (i, j, k), a in left.items():
        for (l, m, n), b in right.items():
            if i + j + l + m <= degree and k + n <= 2 * degree:
                result[i + l, j + m, k + n] += a * b
    return {key: a for key, a in result.items() if a}


def binomial_half(p):
    return Fraction((-1)**p * comb(2 * p, p), 4**p)


def residue(graph, degree):
    # Expand Q=f(x+h)-y, then (Q-hQ')/(1+Q^2/h^2)^(1/2).
    # Monomial indices in these dictionaries are ordered x,y,h.
    q = {(0, 1, 0): -1}
    for k, value in graph.items():
        for i in range(k + 1):
            q[i, 0, k - i] = value * comb(k, i)
    numerator = {key: (1 - key[2]) * value for key, value in q.items()}
    square = multiply(q, q, degree)
    terms = defaultdict(Fraction)
    for p in range(degree + 1):
        for (i, j, k), value in numerator.items():
            if k == 2 * p:
                terms[i, j] += binomial_half(p) * value
        numerator = multiply(numerator, square, degree)
    return {key: a for key, a in terms.items() if a}


def check_coefficients(graph, degree):
    # Independently compute each homogeneous part using (16), with M_l=f^l.
    powers = [{0: 1}]
    for _ in range(degree):
        current = defaultdict(Fraction)
        for order, a in powers[-1].items():
            for k, b in graph.items():
                if order + k <= 2 * degree:
                    current[order + k] += a * b
        powers.append(current)
    expected = defaultdict(Fraction)
    for total in range(1, degree + 1):
        for k in range(total + 1):
            for l in range(total):
                if (k + l) % 2 == 0:
                    continue
                weight = Fraction(
                    (-1)**k * factorial(total + l - 1),
                    factorial(k) * factorial(l) * factorial(total - k),
                )
                expected[total - k, k] += (
                    weight * binomial_half((k + l - 1) // 2)
                    * powers[l].get(total + l - 1, 0)
                )
    # M_0=1 for a single source, yielding just -y before group balance.
    assert residue(graph, degree) == {k: v for k, v in expected.items() if v}


def check_definite(matrix):
    # Exact symmetric elimination. Positive pivots imply strict positivity.
    for i in range(len(matrix)):
        pivot = matrix[i][i]
        assert pivot > 0
        for j in range(i + 1, len(matrix)):
            factor = matrix[j][i] / pivot
            for k in range(i + 1, len(matrix)):
                matrix[j][k] -= matrix[i][k] * factor


def check_contact_system():
    # Parent with its own singleton children, an internal group without
    # singleton children, and nested groups of unequal cardinalities.
    depths = [
        (2,), (2, 4, 6), (2, 4, 8), (2, 10), (2, 10, 14), (2, 10, 16),
    ]
    sizes = (3, 5, 4, 2, 6, 7)
    contact = [
        [max(set(row).intersection(col)) for col in depths]
        for row in depths
    ]
    check_definite([[Fraction(a) for a in row] for row in contact])
    for limit in range(2, max(sizes) + 1):
        for parity, sign in [(1, 1), (0, -1)]:
            rows = [(g, j) for g, size in enumerate(sizes)
                    for j in range(1, min(size, limit)) if j % 2 == parity]
            check_definite([
                [sign * contact[g][h] * binomial_half((j + l - 2) // 2)
                 for h, l in rows] for g, j in rows
            ])
    # Highly balanced parabolic jets delay the first nonzero moment.
    for n in range(1, 16):
        strengths = [(-1)**i * comb(n, i) for i in range(n + 1)]
        for l in range(n):
            assert sum(c * (j + 1)**l for j, c in enumerate(strengths)) == 0
        moment = sum(c * (j + 1)**n for j, c in enumerate(strengths))
        assert moment == (-1)**n * factorial(n)
        assert binomial_half(n - 1) * moment != 0


if __name__ == "__main__":
    for index in range(8):
        check_coefficients({
            2: Fraction(index - 4, 5),
            3: Fraction(3 - index, 7),
            4: Fraction(index + 1, 6),
            5: Fraction(1, 13),
        }, degree=10)
    check_contact_system()
    print("8 residues through degree 10, 6 contact groups, 11 nonempty parity systems, 15 delayed moments")

