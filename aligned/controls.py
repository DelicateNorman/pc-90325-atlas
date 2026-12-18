"""Inversion of the four charts, differentiated balance and certificate damage."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import prod
from random import Random
import verify as v


def at(p, values):
    return sum(
        c * prod(x**i for x, i in zip(values, m, strict=True)) for m, c in p.items()
    )


def invert(X):
    t, p, q, r, s = X
    a = t * p + (1 - t) * q
    w = a * r + (1 - a) * s
    b = a * r / w
    c = a * (1 - r) / (1 - w)
    m = (1 - a) / (1 - p)
    n = a / q
    l0 = (1 - a) / (1 - b)
    l1 = a / c
    return (
        int(m > l0),
        int(n > l1),
        (a, 1 - a, min(n, l1) - 1, min(m, l0) - 1, abs(m - l0), abs(n - l1)),
    )


def networks(scores, tables):
    G = [[t for t in combinations(range(12), 6) if v.tree(t, r)] for r in "0123456"]
    families = v.families(scores, G)
    rand = Random(91827)
    examples = []
    for t0 in (F(1, 2), F(2, 3)):
        for p0 in (F(4, 5), F(99, 100)):
            examples.append(
                [
                    t0,
                    p0,
                    F(1, 5),
                    t0 * p0 / (t0 * p0 + (1 - t0) / 5),
                    t0 * (1 - p0) / (1 - (t0 * p0 + (1 - t0) / 5)),
                ]
            )
    while len(examples) < 44:
        t, p, q, r, s = [F(rand.randrange(1, 101), 101) for _ in range(5)]
        if p > q and r > s:
            examples.append([t, p, q, r, s])
    counts = Counter()
    base = [int(e[0]) for e in v.EDGES]
    for ex in examples:
        i, j, values = invert(ex)
        counts[i, j] += 1
        require = v.require
        require(min(values) >= 0 and min(values[:4]) > 0, "signs")
        R, D = v.inputs(i, j)
        y = [at(p, values) for p in R]
        t, p, q, r, s = ex
        rates = [t, 1 - t, p, 1 - p, q, 1 - q, r, 1 - r, s, 1 - s, F(1), F(1)]
        for idx, c in enumerate(rates):
            require(
                c
                == y[idx] / sum(y[pos] for pos, b in enumerate(base) if b == base[idx]),
                "inverse",
            )
        den = at(D, values)
        weights = Counter()
        for m, d, L in tables[2 * i + j]:
            mon = prod(x**k for x, k in zip(values, m, strict=True)) / (d * den)
            for h, amount in L:
                weights[h] += amount * mon
        require(min(weights.values()) >= 0 and sum(weights.values()) == 1, "law")
        a = t * p + (1 - t) * q
        w = a * r + (1 - a) * s
        pi = [1, a, 1 - a, t, 1 - t, w, 1 - w]
        for e in range(12):
            x = [
                sum(v0 for h, v0 in weights.items() if e in families[h][k])
                for k in range(7)
            ]
            # Pinned only modulo constants. pi is unnormalized.
            div = [0] * 7
            for pos, g in enumerate(v.EDGES):
                u, b = map(int, g)
                z = pi[u] * rates[pos] * (x[u] + int(pos == e))
                div[u] += z
                div[b] -= z
            require(not any(div), "differentiated balance")
    require(len(counts) == 4, "coverage")
    print(
        "inverse tests", dict(sorted(counts.items())), "drive tests", 12 * len(examples)
    )


def damage(scores, tables):
    count = Counter()

    def reject(reason, s, t):
        try:
            v.verify(s, t)
        except ValueError as ex:
            v.require(str(ex) == reason, "rejection reason")
            count[reason] += 1
            return
        raise RuntimeError("accepted altered witness")

    reject("maximum", [[0] * 12] + scores[1:], tables)
    reject("scores", [scores[0][:-1]] + scores[1:], tables)
    reject("mass", scores, [tables[0][1:]])
    reject("term", scores, [tables[0] + tables[0][:1]])
    m, d, L = tables[0][0]

    def altered(r, y):
        return [[[m, r, y], *tables[0][1:]]]

    reject("scale", scores, altered(0, L))
    reject("weight", scores, altered(d, [[-1, 1]]))
    reject("weight", scores, altered(d, [[0, -1]]))
    # Move one summand to a score choosing differently at root 0.
    trees = [[t for t in combinations(range(12), 6) if v.tree(t, "0")]]
    win = v.families(scores, trees)
    h, w = L[0]
    z = next(i for i, a in enumerate(win) if a != win[h])
    reject("marginal", scores, altered(d, [[z, w], *L[1:]]))
    print("primary rejections", count.total(), dict(sorted(count.items())))


if __name__ == "__main__":
    scores, tables = v.read()
    networks(scores, tables)
    damage(scores, tables)
