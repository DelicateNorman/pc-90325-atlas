"""Proof by enumeration of trees and integer polynomial identities."""

from collections import Counter
from functools import reduce
from itertools import combinations, product
from pathlib import Path
import lzma
import json

ROOT = Path(__file__).resolve().parent
EDGES = "03 04 31 32 41 42 15 16 25 26 50 60".split()
ZERO = (0,) * 6


def require(ok, why):
    if not ok:
        raise ValueError(why)


def tree(t, r):
    successor = {EDGES[i][0]: EDGES[i][1] for i in t}
    if len(successor) != 6 or r in successor:
        return False
    for u in successor:
        for _ in range(6):
            if u == r:
                break
            u = successor[u]
        if u != r:
            return False
    return True


def families(scores, trees):
    result = []
    for row in scores:
        require(len(row) == 12 and all(type(x) is int for x in row), "scores")
        winners = []
        for group in trees:
            vals = [sum(row[i] for i in t) for t in group]
            require(vals.count(max(vals)) == 1, "maximum")
            winners.append(group[vals.index(max(vals))])
        result.append(winners)
    return result


def add(*args):
    out = Counter()
    for p in args:
        out.update(p)
    return out


def mul(p, q):
    out = Counter()
    for m, x in p.items():
        for n, y in q.items():
            out[tuple(i + j for i, j in zip(m, n))] += x * y
    return out


def times(*p):
    return reduce(mul, p)


def inputs(i, j):
    one = {ZERO: 1}
    x, y, z, u, v, w = [{tuple(int(t == k) for t in range(6)): 1} for k in range(6)]
    h = add(x, y)
    dp, dr = (add(u, v), u) if i else (u, add(u, v))
    dq, ds = (add(z, w), z) if j else (z, add(z, w))
    p, q, r, s = (add(one, k) for k in (dp, dq, dr, ds))
    d = add(times(x, dq, p), times(y, dp, q))
    e = add(times(x, ds, r), times(y, dr, s))
    rates = [
        times(x, dq, p),
        times(y, dp, q),
        add(x, mul(h, dp)),
        y,
        x,
        add(y, mul(h, dq)),
        mul(ds, add(x, mul(h, dr))),
        mul(y, dr),
        mul(x, ds),
        mul(dr, add(y, mul(h, ds))),
        one,
        one,
    ]
    return rates, times(p, q, r, s, h, h, d, e)


def chart(R, D, F, trees, c):
    weights = [Counter() for _ in F]
    mass = Counter()
    for m, d, L in R:
        m = tuple(m)
        require(
            len(m) == 6
            and all(type(x) is int and x >= 0 for x in m)
            and m in D
            and m not in mass,
            "term",
        )
        require(type(d) is int and d >= 1 and 2520 % d == 0, "scale")
        for j, a in L:
            require(
                type(j) is int and 0 <= j < len(F) and type(a) is int and a > 0,
                "weight",
            )
            weights[j][m] += a * (2520 // d)
            mass[m] += a * (2520 // d)
        c["summands"] += len(L)
        c["terms"] += 1
    require(mass == mul(D, {ZERO: 2520}), "mass")
    return mass, weights


def verify(scores, charts):
    trees = [[t for t in combinations(range(12), 6) if tree(t, r)] for r in "0123456"]
    F = families(scores, trees)
    c = Counter(scores=len(F))
    for (i, j), R in zip(product(range(2), repeat=2), charts, strict=True):
        rates, D = inputs(i, j)
        mass, weights = chart(R, D, F, trees, c)
        for root, G in enumerate(trees):
            W = [times(*(rates[e] for e in t)) for t in G]
            Z = add(*W)
            for e in range(12):
                lhs = add(*(v for t, v in zip(G, W) if e in t))
                rhs = add(*(w for f, w in zip(F, weights) if e in f[root]))
                require(mul(lhs, mass) == mul(rhs, Z), "marginal")
                c["checks"] += 1
        print(i, j, len(R), sum(len(t[2]) for t in R), flush=True)
    print("trees", list(map(len, trees)), dict(sorted(c.items())))


def read():
    return json.loads(lzma.decompress((ROOT / "aligned.json.xz").read_bytes()))


if __name__ == "__main__":
    verify(*read())
