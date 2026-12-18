"""Check exact response, chart inverses and the tie using vertex paths."""

from fractions import Fraction as F
from itertools import permutations, product
from math import prod
from check5 import read, require, chart

edges = "01 02 15 24 30 41 47 53 56 62 73 76".split()
cycles = "01530 24762 024730 156241 0241530 015624730".split()
chords = ["02", "47", "56", "76"]


def check(x, side):
    q = {
        e: sum(z for z, w in zip(x, cycles[:4] + [cycles[4 + side]]) if e in w)
        for e in edges
    }
    require(min(q.values()) > 0, "positive")
    # Direct sum of rooted trees, with full arc drive indicators.
    mass = []
    rows = []
    for r in "01234567":
        terms = []
        for p in product(
            *[[e for e in edges if e[0] == u] for u in "01234567" if u != r]
        ):
            S = {r}
            for _ in range(7):
                S.update([a for a, b in p if b in S])
            if len(S) == 8:
                terms.append((p, prod(q[e] for e in p)))
        mass.append(sum(w for p, w in terms))
        rows.append([sum(w for p, w in terms if e in p) for e in edges])
    require(len(set(mass)) == 1 and mass[0] > 0, "tree law")
    # With q itself as rates, the stationary distribution is uniform.
    # Check the derivative balance equations for every single-arc drive.
    for i in range(8):
        signed = [
            (e, q[e] * (int(a == str(i)) - int(b == str(i))))
            for e in edges
            for a, b in [e]
        ]
        require(sum(v for e, v in signed) == 0, "balance")
        for j in range(12):
            require(
                sum(
                    v * (rows[int(e[0])][j] + (e == edges[j]) * mass[0])
                    for e, v in signed
                )
                == 0,
                "derivative",
            )
    return [mass[0]] + [
        r[edges.index(e)] - rows[0][edges.index(e)] for r in rows[1:] for e in chords
    ]


def evaluate(phi, t):
    return tuple(
        sum(
            z * prod(y ** (h // (64**i) % 64) for i, y in enumerate(t))
            for h, z in p.items()
        )
        for p in phi
    )


def run():
    n = 0
    for s in range(2):
        pieces = chart(s)
        for order in permutations(range(5)):
            x = [0] * 5
            for i, k in enumerate(order):
                x[k] = (i + 3) ** 3
            if s == 0 and order == (0, 4, 2, 3, 1):
                for b in [30, 18]:
                    a, c, d, z = 2, 6, 12, 3
                    y = F(c, z) - 1
                    w = F(b, d) - 1 - y if b == 30 else y / (F(b, d) - 1) - 1
                    u = F(d, c) - 1
                    t = (a, y, u, w, 0)
                    out = evaluate(next(pieces), t)
                    require(
                        w > 0
                        and min(out) > 0
                        and all(
                            t1 * a == out[0] * t2
                            for t1, t2 in zip(out, [a, b, c, d, z])
                        ),
                        "product split",
                    )
                    check((a, b, c, d, z), s)
                    n += 1
                continue
            t = [0] * 5
            v = 0
            for k in order:
                t[k], v = x[k] - v, x[k]
            require(evaluate(next(pieces), t) == tuple(x), "gap inverse")
            check(x, s)
            n += 1
        require(next(pieces, None) is None, "cells")
    require(check((1, 2, 3, 4, 0), 0) == check((1, 2, 3, 4, 0), 1), "chart overlap")
    check((2, 24, 6, 12, 3), 0)
    Z = check((1, 512, 3, 3072, 3), 1)
    rays = read()[0]
    N, p = [sum(a * b for a, b in zip(rays[i], Z, strict=True)) for i in (168, 18)]
    require(N < 0 < p < -N, "strict signs")
    print("cell inverses", n, "flow checks", n + 4, "tie", -N, p)


if __name__ == "__main__":
    run()
