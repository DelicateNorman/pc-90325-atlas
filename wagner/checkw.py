"""Check the reduction to six orientations of the Wagner graph."""

from collections import Counter
from fractions import Fraction
from math import prod
from pathlib import Path
import json
import lzma
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "nine"))
import check9  # noqa: E402
from cases import census, enc, require  # noqa: E402
from charts import block  # noqa: E402
from trees import coefficients, covers, data, winner  # noqa: E402
import cone  # noqa: E402
import identity  # noqa: E402
import matrix  # noqa: E402

DIRECT = (286, 488, 534)
TESTS = (531, 533, 535, 548, 554, 557)
OLD = (317, 321, 323, 331)
RIM = (0, 2, 6, 5, 1, 4, 7, 3)


def read():
    return json.loads(lzma.decompress((ROOT / "lifts.json.xz").read_bytes()))


def vector(x, d):
    require(
        type(x) is list and len(x) == d and all(type(t) is int for t in x),
        "integer vector",
    )


def structure(G):
    require(sorted(TESTS + DIRECT) == sorted(check9.TESTS), "partition")
    rim = {frozenset((x, RIM[(k + 1) % 8])) for k, x in enumerate(RIM)}
    W = rim | {frozenset((x, RIM[k + 4])) for k, x in enumerate(RIM[:4])}
    require(len(W) == 12 and sorted(RIM) == list(range(8)), "Wagner graph")
    for i in TESTS:
        n, g = G[i]
        require(n == 8 and set(map(frozenset, g)) == W, "underlying graph")
    require(sorted(check9.SPLIT) == sorted(OLD + (349,)), "old cores")
    for i, row in check9.SPLIT.items():
        check9.split(G, i, row)
        j, a, p = row
        if i == 349:
            require(j == 488, "resolved implication")
        else:
            require(j in TESTS and frozenset((a, int(p[0]))) in rim, "rim contraction")


def separate(g, T, V, q, f, reported):
    vector(q, len(g))
    require(min(q) > 0, "positive rates")
    vector(f, len(V[0]) + 1)
    vector(reported, 2)
    require(reported[1] > 0, "denominator")
    require(all(cone.dot(f, (1,) + v) >= 0 for v in V), "exposure inequality")
    rows = []
    for group in T:
        weights = [prod(q[j] for j in w) for w, r in group]
        rows.append(
            [
                Fraction(
                    sum(h * r[c] for h, (w, r) in zip(weights, group)), sum(weights)
                )
                for c in range(4)
            ]
        )
    gap = cone.dot(f, [1] + [v - u for r in rows[1:] for u, v in zip(rows[0], r)])
    require(gap == Fraction(*reported) < 0, "common-law gap")
    return gap


def lift(u, w, V):
    vector(u, len(V[0]) + 1)
    require(u[0] > 0, "mass")
    require(identity.verify(u, V, w) == "quadratic", "lift certificate")


def scalar(K, A, table, s, c):
    j = 0
    for k, f in enumerate(A):
        p = {m: cone.dot(f, t) for m, t in K.items()}
        if min(p.values()) >= 0:
            c["direct"] += 1
            continue
        require(
            j < len(table) and type(table[j][0]) is int and table[j][0] == k,
            "missing square",
        )
        _, proof = table[j]
        j += 1
        require(len(proof) == 2, "square form")
        matrix.squares(p, s, *proof)
        c["squares"] += 1
    require(j == len(table), "extra square")


def cell(K, V, helpers, A, table, s, c):
    U = [(1,) + v for v in V]
    for u, w in helpers:
        lift(u, w, V)
        c["helpers"] += 1
        U.append(tuple(u))
    rows, rays = cone.rays(U)
    for f in A:
        vector(f, len(U[0]))
    require(set(map(tuple, A)) == rays and len(rays) == len(A), "dual list")
    require(all(not any(cone.reduce(z, rows)) for z in K.values()), "span")
    c["rays"] += len(rays)
    c["coefficients"] += len(K)
    scalar(K, A, table, s, c)


def graph(g, scores, record, c):
    i, q, f, reported, cells = record
    C, T = data(g)
    V = [winner(T, w) for w in scores]
    require(len(V) == len(set(V)) == check9.counts(T)[2], "family equality")
    gap = separate(g, T, V, q, f, reported)
    for s, helpers, A, table in cells:
        block(s, range(len(C)))
        K = coefficients(T, C, s)
        cell(K, V, helpers, A, table, s, c)
    require(covers(C, [x[0] for x in cells]), "coverage")
    print(i, "cells", len(cells), "common-law gap", gap, flush=True)


def run():
    G = census()
    structure(G)
    scores = dict(check9.read()[1])
    records = read()
    require([x[0] for x in records] == list(DIRECT), "graph list")
    c = Counter()
    for r in records:
        graph(G[r[0]][1], scores[r[0]], r, c)
    print("methods", dict(sorted(c.items())))
    for i in TESTS:
        print(i, enc(G[i][1]))
    print("PASS: three direct results, 349 by splitting, six Wagner tests")


if __name__ == "__main__":
    run()
