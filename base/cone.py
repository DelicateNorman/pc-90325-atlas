"""Integer-only linear algebra and finite cone checks for the residual graphs."""

from itertools import product, combinations
from math import gcd
from functools import reduce


def check(ok, msg="failed check"):
    if not ok:
        raise ValueError(msg)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def primitive(a):
    d = reduce(gcd, a, 0)
    return tuple(x // d for x in a) if d else tuple(a)


def echelon(rows):
    # Pivot received rows against each other; no rounding.
    B = {}
    for v in rows:
        for i, w in B.items():
            if v[i]:
                v = primitive([w[i] * x - v[i] * y for x, y in zip(v, w, strict=True)])
        if any(v):
            i = next(j for j, x in enumerate(v) if x)
            B[i] = v
    return B


def kernels(rows):
    B = echelon(rows)
    for i in range(len(rows[0])):
        if i in B:
            continue
        v = [0] * len(rows[0])
        v[i] = 1
        for j, w in reversed(list(B.items())):
            a = -dot(w, v)
            v = [w[j] * x for x in v]
            v[j] = a
        v = primitive(v)
        check(all(dot(v, y) == 0 for y in rows))
        yield v


def hull(A):
    columns = tuple(echelon(A))
    B = [tuple(a[j] for j in columns) for a in A]
    check(len(echelon(B)) == len(columns))
    rays = set()
    for U in combinations(B, len(columns) - 1):
        ker = list(kernels(U))
        if len(ker) != 1:
            continue
        v = ker[0]
        D = {dot(v, b) for b in B}
        if min(D) >= 0:
            rays.add(v)
        elif max(D) <= 0:
            rays.add(tuple(-x for x in v))
    N = list(kernels(A))
    check(len(N) + len(columns) == len(A[0]))
    check(len(echelon(N)) == len(N))

    def evaluate(a):
        check(all(dot(a, w) == 0 for w in N), "outside span")
        y = tuple(a[j] for j in columns)
        return tuple(dot(y, v) for v in sorted(rays))

    return len(columns), len(rays), evaluate


def exposed(rows):
    # Every score on the finite grid below corresponds to one score on edges.
    found = {}
    for score in product(range(-5, 6), repeat=len(rows[0][0])):
        f = []
        for group in rows:
            vals = [dot(r, score) for r in group]
            if vals.count(max(vals)) != 1:
                break
            f.append(group[vals.index(max(vals))])
        else:
            found.setdefault((1,) + sum(f, ()), score)
    check(found, "empty inner hull")
    return found


def pairs(D):
    """Consume positive pairs with exponent midpoint z until no negative term remains."""
    if min(D.values()) >= 0:
        return []
    z = next(k for k, v in D.items() if v < 0)
    for y, h in D.items():
        if h <= 0:
            continue
        w = tuple(2 * i - j for i, j in zip(z, y, strict=True))
        if w <= y or D.get(w, 0) <= 0:
            continue
        tmp = D.copy()
        tmp[y] -= 1
        tmp[w] -= 1
        tmp[z] += 2
        ans = pairs(tmp)
        if ans is not None:
            return [(y, z, w)] + ans
    return None
