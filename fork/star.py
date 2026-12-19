"""Exact common-law criterion for the six-state graph, Python 3.10+."""

from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "current"))
from verify import cover, dot, facets, require, start  # noqa: E402

ARCS = [(0, 1), (0, 2), (1, 3), (2, 3), (1, 4), (1, 5), (2, 5), (3, 4), (4, 0), (5, 0)]
KEEP = (0, 3, 4, 5, 31, 33, 34, 35, 41, 43, 44, 45, 51, 53, 54, 55)


def criterion(rates):
    """In ARCS order, return Phi. Nonnegative iff one law exists."""
    rates = list(map(Q, rates))
    r, s, a, b, c, d, e, _, _, _ = rates
    require(min(rates) > 0, "positive rates")
    x, y = r / (a + c + d), s / (b + e)
    a, b, c, d, e = a * x, b * y, c * x, d * x, e * y
    return b * b / (s * (a + b + c)) + a / r * (e / (d + e) - b / (a + b))


def trees(root):
    choices = [
        [j for j, (u, _) in enumerate(ARCS) if u == v] for v in range(6) if v != root
    ]
    for pick in product(*choices):
        seen = {root}
        for _ in range(5):
            seen |= {ARCS[k][0] for k in pick if ARCS[k][1] in seen}
        if len(seen) == 6:
            yield tuple(int(k in pick) for k in range(10))


def unique(T):
    seen = {}
    for family in product(*T):
        key = tuple(map(sum, zip(*family)))
        seen[key] = (1,) + sum(family, ()) if key not in seen else None
    require(len(seen) == 319, "sums")
    return sorted(x for x in seen.values() if x)


def exposed(T):
    winners = set()
    for rank in permutations(range(1, 6)):
        score = (
            (max(rank[0], rank[2], rank[3]), max(rank[1], rank[4])) + rank + (0, 0, 0)
        )
        family = []
        for row in T:
            val = [dot(t, score) for t in row]
            require(val.count(max(val)) == 1, "tie")
            family.extend(row[val.index(max(val))])
        winners.add((1, *family))
    return sorted(winners)


class Poly(dict):
    def __init__(self, v):
        super().__init__({(0,) * 5: v} if isinstance(v, (int, Q)) else v)

    def __add__(self, v):
        r = Poly(self)
        for k, y in Poly(v).items():
            r[k] = r.get(k, 0) + y
        return r

    __radd__ = __add__

    def __sub__(self, v):
        return self + (-1) * v

    def __mul__(self, v):
        r = Poly({})
        for m, x in self.items():
            for n, y in Poly(v).items():
                k = tuple(i + j for i, j in zip(m, n, strict=True))
                r[k] = r.get(k, 0) + x * y
        return r

    __rmul__ = __mul__


def same(x, y):
    return not any((x - y).values())


def matrix(T):
    a, b, c, d, e = [Poly({tuple(int(i == j) for i in range(5)): 1}) for j in range(5)]
    A, B = a + c + d, b + e
    q = [A, B, a, b, c, d, e, a + b, a + b + c, d + e]
    D = A * B * (a + b) * (a + b + c) * (d + e)
    M = [D]
    for row in T:
        w = [prod(y for bit, y in zip(t, q) if bit) for t in row]
        require(same(D, sum(w)), "tree sum")
        M.extend(dot(col, w) for col in zip(*row))
    special = b * b * A * (a + b) * (d + e) + a * B * (a + b + c) * (
        e * (a + b) - b * (d + e)
    )
    h = (a + c) * e - b * d
    return M, special, (a + b) * h * h


def restrict(row):
    return tuple(row[j] for j in KEEP)


def check_span(V, M):
    U = [restrict(v) for v in V]
    indices, dual = start(U)

    def lift(row):
        weights = [
            Q(1, dot(w, U[i])) * dot(w, restrict(row)) for w, i in zip(dual, indices)
        ]
        return [dot(weights, col) for col in zip(*(V[i] for i in indices))]

    require(all(tuple(lift(v)) == v for v in V), "family span")
    require(all(same(x, y) for x, y in zip(lift(M), M)), "target span")
    return U


def run():
    T = [list(trees(r)) for r in range(6)]
    V = unique(T)
    require(len(V) == 31 and V == exposed(T), "families")
    print(
        "trees, products, totals, unique:",
        list(map(len, T)),
        prod(map(len, T)),
        319,
        len(V),
    )
    M, special, square = matrix(T)
    U = check_span(V, M)
    F = facets(U)
    require(len(F) == 62, "dual count")
    terms = Counter()
    key = {0: 1, 4: 1, 31: 1, 33: -1, 41: -1, 44: -1, 53: 1}
    require(tuple(key.get(k, 0) for k in KEEP) in F, "missing inequality")
    for f in F:
        val = dot(f, restrict(M))
        if same(val, special):
            terms["Phi"] += 1
        elif same(val, square):
            terms["explicit square"] += 1
        else:
            count = cover(dict(2 * val))
            terms["paired" if count else "direct"] += 1
    require(terms["Phi"] == terms["explicit square"] == 1, "special cases")
    print("rank and facets:", len(KEEP), len(F), dict(terms))
    y = criterion([40, 7, 1, 1, 22, 17, 6, 1, 1, 1])
    require(y == Q(-1, 38640), "rate test")
    print("negative example:", y)


if __name__ == "__main__":
    run()
