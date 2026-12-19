"""Exact polynomial checks for the unrestricted all-merge law."""

from collections import Counter
from functools import lru_cache
from math import isqrt
from regions import reductions, require

# One byte per exponent, most significant variable first: t,z,U,V,W.
E = [1 << (8 * i) for i in reversed(range(5))]


def exponent(m, e):
    return m // e % 256


def clean(d):
    return P({m: c for m, c in d.items() if c})


class P(dict):
    def __init__(self, a):
        super().__init__({0: a} if type(a) is int else a)

    def __add__(self, b):
        d = P(self)
        for m, c in P(b).items():
            d[m] = d.get(m, 0) + c
        return d

    __radd__ = __add__

    def __mul__(self, b):
        if type(b) is int:
            return P({m: c * b for m, c in self.items()})
        d = P({})
        for m, c in self.items():
            for n, v in b.items():
                d[m + n] = d.get(m + n, 0) + c * v
        return d

    __rmul__ = __mul__

    def __sub__(self, b):
        return self + (-1) * b

    def __rsub__(self, b):
        return b + (-1) * self

    def __pow__(self, l0):
        p = P(1)
        for _ in range(l0):
            p = p * self
        return p


t, z, U, V, W = [P({e: 1}) for e in E]


def target(sign, large):
    # Share numerators r,s with denominator J; w denotes twice the local width.
    r = U + V
    J = 1 + r
    a = t * (1 + z)
    p = a * r + z * U
    q = a + z * (1 + V)
    G = J * p * q
    M = (1 + t) * (1 + z)
    w = 1 + 2 * V if large else 2
    n = w + 2 * t
    L = n * (n + 1)
    A = [
        G,
        t * G,
        z * G,
        t * z * G,
        (1 + t) * r * p * q,
        z * (1 + t) * r * p * q,
        U * p * q,
        z * U * p * q,
        (1 + t) * a * r * J * q,
        (a + z) * a * r * J * q,
        M * z * U * q,
        a * r * (1 + V) * q,
        (1 + t) * a * J * p,
        (a + z) * a * J * p,
        M * z * (1 + V) * r * p,
        a * U * p,
    ]
    side = 1 if sign == 1 else r
    return (
        [y * L for y in A]
        + [y * z * w * (n + 1) * p * q for y in (J, r, U)]
        + [z * p * q * (sign * r * L - t * w * n * side)]
    )


def polynomials(keys, large, case):
    C = 2 + W
    if case == "order":
        num = z
        den = P(1)
    elif case == "upper":
        den = 2 * C + 2 * z + 1
        num = C * (C + 2 * z) - den
    else:
        require(case == "lower", "case")
        den = C * (C + 2 * z)
        num = 2 * C + 2 * z + 1 - den
    vectors = {s: target(s, large) for s in (-1, 0, 1)}
    last = P(0) if case == "order" else (-1) * z * t * (2 * z + 1) * vectors[1][0]

    def extra(i):
        return int(i == 20 and case != "order")

    @lru_cache(None)
    def product(sign, i, j, h):
        a = last if i == 20 else vectors[sign][i]
        return (a * num**j * den**h).items()

    for sign, row in keys:
        n = max(len(p) - 1 + extra(i) for i, p in enumerate(row) if p)
        require(n <= 3 and len(row) == 21 and (sign or not row[19]), "ray")
        d = {}
        for i, p in enumerate(row):
            for j, b in enumerate(p):
                if b:
                    for m, c in product(sign, i, j, n - j - extra(i)):
                        d[m] = d.get(m, 0) + b * c
        yield clean(d)


def cell(p, j, A, B, above):
    # x_j=(A+x_j)/B or A*x_j/[B*(1+x_j)].
    e = E[j]
    x = P({e: 1})
    a = A + x if above else A * x
    b = P(B) if above else B * (1 + x)
    n = max(exponent(m, e) for m in p)
    parts = [P({}) for _ in range(n + 1)]
    for m, c in p.items():
        i = exponent(m, e)
        parts[i][m - i * e] = c
    return clean(sum(parts[i] * a**i * b ** (n - i) for i in range(n + 1)))


def positive(p):
    return all(v >= 0 for v in p.values())


def squares(p):
    if positive(p):
        return True
    a = p.copy()
    pos = sorted(m for m, c in p.items() if c > 0)
    for m in sorted(m for m, c in p.items() if c < 0):
        pairs = []
        for i in pos:
            if i >= m:
                break
            j = m + m - i
            if a[i] and a.get(j, 0) > 0:
                pairs.append((a[i] * a[j], i, j))
        for _, i, j in sorted(pairs, reverse=True):
            v = min(-a[m], isqrt(4 * a[i] * a[j]))
            if not v:
                break
            u = (v * v + 4 * a[j] - 1) // (4 * a[j])
            w = (v * v + 4 * u - 1) // (4 * u)
            require(
                all(exponent(i, e) + exponent(j, e) == 2 * exponent(m, e) for e in E),
                "midpoint",
            )
            require(0 < u <= a[i] and 0 < w <= a[j] and 4 * u * w >= v * v, "square")
            a[m] += v
            a[i] -= u
            a[j] -= w
            if a[m] == 0:
                break
        if a[m] < 0:
            return False
    return positive(a)


def shift(p):
    return cell(p, 1, t, 1, True)


def remove(p, H, lower):
    # H has zero constant and positive coefficients. Subtract positive
    # multiples of H-1 (upper) or 1-H (lower), by increasing degree.
    require(0 not in H and min(H.values()) > 0, "domain")
    a = p.copy()

    def deg(m):
        return sum(exponent(m, e) for e in (E[0], E[1], E[4]))

    n = max(map(deg, p))
    for k in range(n):
        todo = [
            (m, c) for m, c in a.items() if (c > 0 if lower else c < 0) and deg(m) == k
        ]
        for m, c in todo:
            for i, b in H.items():
                a[i + m] = a.get(i + m, 0) + b * c
            a[m] = 0
    return positive(a)


G = clean(W * W + 2 * W + 2 * (t + z) * (1 + W))


def boundary(q, lower):
    return remove(shift(q), G, lower)


def last(p):
    # Separate U^0,U^1,U^2. Split V at 6/z in the first coefficient,
    # and z at 2 in the second.
    if max(exponent(m, E[2]) for m in p) > 2:
        return False
    a, b, c = [
        P({m: v for m, v in p.items() if exponent(m, E[2]) == i}) for i in range(3)
    ]
    if not all((a, b, c)):
        return False
    H = clean(W * W + 2 * W + z * (3 + 4 * W + W * W))
    return (
        all(boundary(cell(a, 3, 6, z, j), False) for j in [0, 1])
        and squares(cell(b, 1, 2, 1, True))
        and remove(cell(b, 1, 2, 1, False), H, False)
        and boundary(c, False)
    )


def certify(p, large, case):
    if positive(p):
        return "direct"
    low = case == "lower"
    if not low and squares(p):
        return "square"
    p = cell(p, 3, 1, 2, large)
    if positive(p):
        return "shares"
    if not low and squares(p):
        return "shares2"
    if case == "order":
        require(squares(cell(p, 1, t, 1, False)), "ordered")
        return "ordered"
    if not low and squares(shift(p)):
        return "shift"
    if boundary(p, low):
        return "domain"
    if low and (squares(p) or squares(shift(p))):
        return "other squares"
    for name, j, A, B in [
        ("z vs V", 1, V + 1, 1),
        ("zV", 3, 2 * W + 5, z),
        ("scaled z", 1, (V + 1) * (W + 4), 4),
    ]:
        if all(squares(cell(p, j, A, B, q)) for q in [1, 0]):
            return name
    for name, a in [("variable", 2 * W + 5), ("six", 6), ("seven", 7)]:
        if all(boundary(cell(p, 3, a, z, q), low) for q in [1, 0]):
            return name
    require(not low and last(p), "unresolved")
    return "separate U"


def block(keys, large, case):
    counts = Counter()
    for i, p in enumerate(polynomials(keys, large, case)):
        try:
            counts[certify(p, large, case)] += 1
        except ValueError as e:
            raise ValueError((case, large, i, list(keys)[i])) from e
    require(sum(counts.values()) == len(keys), "count")
    print(
        case, int(large), sum(counts.values()), dict(sorted(counts.items())), flush=True
    )


def run():
    for lower in (False, True):
        keys = reductions(lower)
        for case in ["lower"] if lower else ["order", "upper"]:
            for large in (False, True):
                block(keys, large, case)


if __name__ == "__main__":
    run()
