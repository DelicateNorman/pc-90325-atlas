"""Finite parts of the three-hub theorem. Standard library only."""

from collections import Counter
from itertools import permutations, product
from math import prod, comb
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "rank5"))
import cone  # noqa: E402
from cases import require  # noqa: E402


def rows():
    # (mass, defaults, selections at j and k, flips up, flips down, F,G,P)
    for a, b in product((0, 1), repeat=2):
        default = (a, b)
        for slot in range(2):
            yield (
                1,
                a,
                b,
                1 - slot,
                1 - slot,
                0,
                0,
                0,
                0,
                default[slot],
                1 - default[slot],
                0,
            )
            for m, P in product(range(2), repeat=2):
                if (P and not default[slot]) or (not P and default[m]):
                    continue
                up = [0, 0]
                down = [0, 0]
                up[slot] = 1 - default[slot]
                down[m] = default[m]
                yield (1, a, b, 1 - slot, 1 - m, *up, *down, 0, 0, P)


# Integer polynomials in t,p,q. Bernstein test on the unit cube.
class Poly(dict):
    def __add__(self, other):
        out = Poly(self)
        for m, w in poly(other).items():
            out[m] = out.get(m, 0) + w
            if not out[m]:
                del out[m]
        return out

    __radd__ = __add__

    def __mul__(self, other):
        out = Counter()
        for (a, b, c), u in self.items():
            for (d, e, f), v in poly(other).items():
                out[a + d, b + e, c + f] += u * v
        return Poly({m: w for m, w in out.items() if w})

    __rmul__ = __mul__

    def __sub__(self, other):
        return self + (-1) * other

    def __rsub__(self, other):
        return other + (-1) * self

    def test(self):
        D = [max(m[i] for m in self) for i in range(3)] if self else [0] * 3
        for u in product(*(range(k + 1) for k in D)):
            yield sum(
                w * prod(comb(d - i, j - i) for i, j, d in zip(m, u, D))
                for m, w in self.items()
                if all(i <= j for i, j in zip(m, u))
            )


def poly(v):
    if isinstance(v, Poly):
        return v
    require(type(v) is int, "input")
    return Poly({(0, 0, 0): v} if v else {})


def dot(v, w):
    return sum(x * y for x, y in zip(v, w, strict=True))


def unit(*pairs):
    return tuple(sum(w for j, w in pairs if i == j) for i in range(12))


CUTS = [
    unit((0, 1), (3, s), (4, -s), (u, -1), (v, -1), (9, -1), (10, -1))
    for s, u, v in [(1, 5, 8), (-1, 6, 7)]
]
REPEATS = [
    unit((0, 1), (5, -1), (6, -1), (9, -1), (10, -1), (11, -1)),
    unit((7, -1), (8, -1), (11, 1)),
]


def local():
    R = sorted(set(rows()))
    basis, H = cone.rays(R)
    require(len(R) == 24 and len(basis) == 12 and len(H) == 44, "local hull")
    require(all(f in H for f in CUTS + REPEATS), "special faces")
    t, p, q = [Poly({m: 1}) for m in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]]
    a = t * p + (1 - t) * q
    b = 1 - a
    ab = a * b
    d = t * (p - a)
    h = t * p * (1 - p)
    g = (1 - t) * q * (1 - q)
    checks = Counter()
    for J, K in [(poly(0), poly(0)), (poly(0), b), (a, b)]:
        z = [
            ab,
            p * ab,
            q * ab,
            t * ab + K * d,
            t * ab - J * d,
            K * h,
            K * g,
            J * h,
            J * g,
            (a - J) * ab,
            (b - K) * ab,
            J * ab,
        ]
        for f in sorted(H):
            if f in CUTS:
                continue
            val = dot(f, z)
            if f in REPEATS:
                c = K if f == REPEATS[0] else J
                require(val == c * t * (1 - t) * (p - q) * (p - q), "variance")
                checks["variance"] += 1
                continue
            for lift in [poly(0)] + ([dot(r, z) for r in CUTS] if f[9] > 0 else []):
                terms = list((val + f[9] * lift).test())
                require(min(terms) >= 0, "cube")
                checks["inequalities"] += 1
                checks["coefficients"] += len(terms)
    print("local", len(R), len(basis), len(H), dict(sorted(checks.items())))
    return H


def triangle():
    # indices are cyclic in 0,1,2
    a = [Poly({m: 1}) for m in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]]
    b = [1 - x for x in a]
    L = [1 - a[i] * b[(i + 1) % 3] for i in range(3)]
    delta = prod(a) - prod(b)
    num = prod(L)
    for i in range(3):
        j = (i + 1) % 3
        k = i - 1
        A = a[i] * b[i]
        J = A * b[j]
        K = A * a[k]
        require(J * L[k] + K * L[i] == A * L[j], "D")
        require(a[i] * K * L[i] - b[i] * J * L[k] == A * delta, "bias")
        require(a[i] * L[i] - J - a[j] * b[j] * a[i] == a[i] * a[j] * a[j], "forward")
        require(b[i] * L[k] - K - a[k] * b[k] * b[i] == b[i] * b[k] * b[k], "backward")
        num = num - A * L[j] * L[j]
    require(num == delta * delta, "reserve")
    print("triangle identities", 13)


def tag(g):
    return tuple(
        sorted(sum(1 << x for x in range(3) if (x, y) in g) for y in range(3, 7))
    )


def permuted(t):
    return min(
        tuple(sorted(sum(1 << p[i] for i in range(3) if m >> i & 1) for m in t))
        for p in permutations(range(3))
    )


def patterns():
    out = Counter()
    for t in product(range(1, 7), repeat=4):
        if (t[0] & t[1] & t[2] & t[3]) or (t[0] | t[1] | t[2] | t[3]) != 7:
            continue
        if any(a in t and (7 - b) in t for a in (1, 2, 4) for b in (1, 2, 4) if a != b):
            out[permuted(t)] += 1
    return out


def trees(g, r):
    for t in product(
        *[[i for i, (a, b) in enumerate(g) if a == v] for v in range(7) if v != r]
    ):
        to = {g[i][0]: g[i][1] for i in t}
        to[r] = r
        for _ in range(3):
            to = {a: to[b] for a, b in to.items()}
        if set(to.values()) == {r}:
            yield t


def check_record(row):
    i, s, q, f, neg, mass, count = row
    g = [tuple(map(int, e)) for e in s.split()]
    require(
        len(g) == 12
        and {tuple(sorted(e)) for e in g} == set(product(range(3), range(3, 7))),
        "graph",
    )
    require(len(q) == 12 and all(type(x) is int and x > 0 for x in q), "rates")
    require(len(f) == 31 and all(type(x) is int for x in f), "normal")
    cols = [j for j, (a, b) in enumerate(g) if any(u == a for u, v in g[:j])]
    require(len(cols) == 5, "columns")
    # Aggregate chord counts determine the reference arc counts at each tail.
    U = {(0,) * 5: ()}
    numer = []
    for r in range(7):
        A = {}
        for t in trees(g, r):
            u = tuple(int(j in t) for j in cols)
            require(u not in A, "tree code")
            A[u] = prod(q[e] for e in t)
        require(sum(A.values()) == mass > 0, "tree mass")
        numer.append(tuple(sum(w * v[slot] for v, w in A.items()) for slot in range(5)))
        nxt = {}
        for k, old in U.items():
            for v in A:
                m = tuple(x + y for x, y in zip(k, v))
                nxt[m] = None if old is None or m in nxt else old + (v,)
        U = nxt

    def apply(h, R):
        return dot(f, (h,) + tuple(y - x for v in R[1:] for x, y in zip(R[0], v)))

    Y = [apply(1, R) for R in U.values() if R is not None]
    require(len(Y) == count and min(Y) >= 0, "separation")
    require(apply(mass, numer) == neg < 0, "evaluation")
    return permuted(tag(g)), (i, len(Y), len(U), neg, mass)


def read():
    return json.loads((ROOT / "examples.json").read_text())


def obstruction():
    expected = patterns()
    total = 0
    for row in read():
        t, r = check_record(row)
        require(t in expected, "duplicate or wrong type")
        total += expected.pop(t)
        print(t, *r)
    require(not expected, "missing type")
    print("labelled obstructions", total)


if __name__ == "__main__":
    local()
    triangle()
    obstruction()
