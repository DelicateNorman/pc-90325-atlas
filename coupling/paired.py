"""Exact parametric cone proof for the all-merge coupling, Python 3.10+."""

from functools import lru_cache, reduce
from itertools import product
from math import comb, gcd
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "current"))
import verify as old  # noqa: E402
from verify import require  # noqa: E402


def rows(z):
    A = set()
    for event in range(4):
        R, T, Z, H = (int(event == j) for j in range(4))
        for u, v, c, d in product((0, 1), repeat=4):
            f = c if u else d
            g = c if v else d
            if ((T or H) and not f) or (Z and g) or (R and not f and g):
                continue
            row = [R, T, Z, H, (R + T) * u, (Z + H) * u, R * v, Z * v]
            for mark, left, right in [(c, u, v), (d, 1 - u, 1 - v)]:
                row.extend(
                    [
                        (R + T) * mark,
                        (T + Z + H) * mark,
                        (1 - mark) * (1 - left),
                        R * mark * (1 - right),
                    ]
                )
            cap = [((1 + z) * T - H) * w for w in (1 - c, 1 - d, c + d - 1)]
            for low in range(1 + Z):
                A.add(tuple(row + [low, low * u, low * v] + cap))
    A.update(tuple(-int(j == i) for j in range(22)) for i in range(19, 22))
    return sorted(A)


def trim(x):
    while x and x[-1] == 0:
        x.pop()
    return tuple(x)


@lru_cache(None)
def add(a, b):
    if not a:
        return b
    if not b:
        return a
    c = list(a) + [0] * max(0, len(b) - len(a))
    for j, x in enumerate(b):
        c[j] += x
    return trim(c)


@lru_cache(None)
def mul(a, b):
    if not a or not b:
        return ()
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return tuple(c)


@lru_cache(None)
def divide(a, b):
    if not a:
        return ()
    if b == (1,):
        return a
    r = list(a)
    q = [0] * (len(a) - len(b) + 1)
    for j in reversed(range(len(q))):
        q[j] = r[j + len(b) - 1] // b[-1]
        for i, v in enumerate(b):
            r[i + j] -= q[j] * v
    require(not any(r), "division")
    return tuple(q)


def primitive(x):
    d = gcd(*x)
    return tuple(i // d for i in x) if d else ()


@lru_cache(None)
def common(a, b):
    d = gcd(*a, *b)
    while b:
        while a and len(a) >= len(b):
            c = [0] * (len(a) - len(b)) + list(b)
            a = primitive(trim([b[-1] * x - a[-1] * y for x, y in zip(a, c)]))
        a, b = b, a
    return tuple(v * (d if a[-1] > 0 else -d) for v in primitive(a))


def pair(v, row):
    return reduce(add, (mul(v[i], a) for i, a in row), ())


def init():
    A = rows(0)
    B = rows(1)
    require(len(A) == len(B) == 41, "atoms")

    def line(r, s):
        return tuple(trim([i, j - i]) for i, j in zip(r, s, strict=True))

    W = [[(i, a) for i, a in enumerate(line(x, y)) if a] for x, y in zip(A, B)]
    u, P = old.start(A)
    v, Q = old.start(B)
    require(u == v, "basis")
    rays = [line(x, y) for x, y in zip(P, Q)]
    for i, w in enumerate(rays):
        require(
            all(pair(w, W[k]) == ((1,) if i == j else ()) for j, k in enumerate(u)),
            "inverse",
        )
    return W, u, rays


def cross(x, y, a, b):
    v = tuple(add(mul(b, i), mul(neg(a), j)) for i, j in zip(x, y))
    g = reduce(common, v)
    require(g and min(g) >= 0, "normalization")
    return tuple(divide(p, g) for p in v)


def neg(a):
    return tuple(-x for x in a)


ORDER = (14, 19, 20, 9, 28, 30, 36, 10, 17, 18, 40, 33, 37, 34, 39, 38, 21, 35, 22)


def facets():
    A, used, P = init()
    require(sorted(used + list(ORDER)) == list(range(41)), "coverage")
    # Integer masks recording incidences with rows already inserted.
    zeros = [sum(1 << k for k in used if k != j) for j in used]
    sizes = []
    for k in ORDER:
        vals = [pair(x, A[k]) for x in P]
        require(all(not v or min(v) >= 0 or max(v) <= 0 for v in vals), "uniform signs")
        nxt = [x for x, v in zip(P, vals) if sum(v) >= 0]
        masks = [s | ((not v) << k) for s, v in zip(zeros, vals) if sum(v) >= 0]
        negative = [(i, v) for i, v in enumerate(vals) if sum(v) < 0]
        positive = [(i, v) for i, v in enumerate(vals) if sum(v) > 0]
        flags = {
            h: sum(1 << j for j, s in enumerate(zeros) if s >> h & 1) for h in used
        }
        for i, a in negative:
            for j, b in positive:
                u = zeros[i] & zeros[j]
                if u.bit_count() < 20:
                    continue
                hit = -1
                while u:
                    e = u & -u
                    hit &= flags[e.bit_length() - 1]
                    u -= e
                if hit.bit_count() == 2:
                    nxt.append(cross(P[i], P[j], a, b))
                    masks.append((zeros[i] & zeros[j]) | (1 << k))
        used.append(k)
        P, zeros = nxt, masks
        sizes.append(len(P))
    require(len(P) == len(set(P)) == 2583, "ray count")
    for ray, m in zip(P, zeros):
        for i, row in enumerate(A):
            p = pair(ray, row)
            require((not p) == bool(m >> i & 1) and (not p or min(p) >= 0), "incidence")
    print("ray counts", *sizes, flush=True)
    return P


def target():
    t, z, U, V = old.X, old.Y, old.U, old.V
    r = U + V
    J = 1 + r
    A = t * (1 + z)
    P = A * r + z * U
    Q = A + z * (1 + V)
    G = J * P * Q
    M = (1 + t) * (1 + z)
    a = [
        G,
        t * G,
        z * G,
        t * z * G,
        (1 + t) * r * P * Q,
        z * (1 + t) * r * P * Q,
        U * P * Q,
        z * U * P * Q,
        (1 + t) * A * r * J * Q,
        (A + z) * A * r * J * Q,
        M * z * U * Q,
        A * r * (1 + V) * Q,
        (1 + t) * A * J * P,
        (A + z) * A * J * P,
        M * z * (1 + V) * r * P,
        A * U * P,
    ]
    return (
        [(1 + t) * p for p in a]
        + [z * G, z * r * P * Q, z * U * P * Q]
        + [old.Poly(0)] * 3
    )


def apply(ray, vector):
    out = Counter()
    for v, h in zip(ray, vector, strict=True):
        for l0, x in enumerate(v):
            if x:
                for (i, j, k, m), y in h.items():
                    out[i, j + l0, k, m] += x * y
    return {k: x for k, x in out.items() if x}


def substitute(p, order):
    # z=t*y/(1+y) or V=t*(1+t)*y/(1+y).
    res = Counter()
    n = max(m[1 if order else 3] for m in p)
    for (i, j, k, h), v in p.items():
        l0 = j if order else h
        for b in range(n - l0 + 1):
            for a in range(1 if order else h + 1):
                row = (i + j, j + b, k, h) if order else (i + h + a, j, k, h + b)
                res[row] += v * comb(n - l0, b) * comb(h, a)
    return {m: x for m, x in res.items() if x}


def run():
    V = target()
    counts = Counter()
    limits = 0
    special = []
    short = []
    extra = 0
    for i, ray in enumerate(facets()):
        p = apply(ray, V)
        # The two functionals used for sharpness, in coordinate order.
        if ray == tuple(
            trim(v)
            for v in [
                [],
                [-1],
                [],
                [-1],
                [],
                [-1],
                [],
                [],
                [1, 1],
                [],
                [],
                [-1, -1],
                [],
                [1],
                [1],
                [],
                [],
                [],
                [],
                [],
                [-1],
                [-1],
            ]
        ):
            t, z, U, V0 = old.X, old.Y, old.U, old.V
            high = {(a, 0, c, d): x for (a, b, c, d), x in p.items() if b == 3}
            expected = t * (1 + t) * (t * (1 + t) * (U + V0) - U * V0)
            require(
                max(m[1] for m in p) == 3
                and high == {m: y for m, y in expected.items() if y},
                "share limit",
            )
            limits += 1
        if ray == tuple(
            trim(v)
            for v in [
                [2, 1],
                [-1, -1],
                [2, 1],
                [2, 1],
                [-2, -1],
                [-2, -1],
                [],
                [],
                [3, 2],
                [-2, -1],
                [-2, -1],
                [-5, -3],
                [2, 1],
                [1, 1],
                [2, 1],
                [-2, -1],
                [],
                [],
                [],
                [],
                [],
                [-1],
            ]
        ):
            t, z, U, V0 = old.X, old.Y, old.U, old.V
            top = {
                (a, b, 0, d): x for (a, b, c, d), x in p.items() if c == 0 and d >= 2
            }
            expected = t * t * (1 + t) * (1 + z) * (1 + z) * (t - z) * V0 * V0
            require(top == {m: y for m, y in expected.items() if y}, "order limit")
            limits += 1
        if not any(ray[19:]):
            short.append(p)
        try:
            counts[old.cover(p.copy())] += 1
        except ValueError:
            a, b = (old.cover(substitute(p, order)) for order in (True, False))
            special.append((i, a, b))
    for p in short:
        try:
            old.cover(p.copy())
        except ValueError:
            old.cover(old.Poly(p) * (1 + old.X))
            extra += 1
    require(
        sum(counts.values()) == 2545 and len(special) == 38 and len(short) == 347,
        "tally",
    )
    require(limits == 2, "limits")
    print("local sharpness", limits)
    print("no following variation", len(short), extra)
    print("global", sum(counts.values()), sorted(counts.items()))
    print(
        "two conditions",
        len(special),
        sum(a for i, a, b in special),
        sum(b for i, a, b in special),
    )


if __name__ == "__main__":
    run()
