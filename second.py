"""Audit via principal minors and evaluation on determining input sets."""

from collections import Counter
from itertools import combinations_with_replacement
from math import prod
from cases import graphs, require
from extension import records, strong_records
from minors import setup, coordinates, determinant
from crosscheck import exposed, evaluations
from trees import coefficients, data
from charts import larger


def rebuild(g, s, op, counts):
    cols, rays = setup(g)
    C, T = data(g)
    initial = coefficients(T, C, s)
    maps = (
        [initial]
        if not op
        else [larger(initial, i, j) for i, j in [op[1:3], op[1:3][::-1]]]
    )
    for (R, p), K in zip(coordinates({i: rays[i] for i in s}, op), maps, strict=True):
        D = [determinant(g, cols, R, p, r) for r in range(6)]
        require(all(d.keys() == K.keys() for d in D), "minor keys")
        for m, h in K.items():
            require(all(d[m][0] == h[0] for d in D), "minor mass")
            require(
                h[1:]
                == tuple(d[m][k] - D[0][m][k] for d in D[1:] for k in range(1, 5)),
                "partial derivative",
            )
        counts["cofactors"] += 6
        counts["terms"] += len(K)
        yield K


def products(V, K, leaf, c):
    weights, others, blocks = leaf
    h = [K[k] for k in sorted(K)]
    D = [list(evaluations(x)) for x in V]
    values = [list(evaluations(t[1:])) for t in h]
    for k in range(150):
        u = [v[k] for v in D]
        for j, w in enumerate(weights):
            if w is not None:
                f = [values[j][k] - h[j][0] * x for x in u]
                require(
                    sum(t[-1] * prod(f[q] for q in t[:-1]) for t in w) == 0,
                    "ordinary relation",
                )
        for y in (-1, 0, 1):
            r = [a[k] - z[0] * y for a, z in zip(values, h)]
            for B, table in blocks:
                for (m, n), (links, terms) in zip(
                    combinations_with_replacement(B, 2), table, strict=True
                ):
                    L = (
                        [y - v for v in u]
                        + [r[m]]
                        + ([r[n]] if n != m else [])
                        + [-r[i] for i in others]
                    )
                    rhs = 0
                    entries = terms
                    if links:
                        rhs = terms[-1][2] * (
                            4 * sum(r[a] * r[b] for a, b in links)
                            - (1 + (m != n)) * r[m] * r[n]
                        )
                        entries = terms[:-1]
                    require(
                        sum(t * L[a] * L[b] for a, b, t in entries) == rhs,
                        "polarized identity",
                    )
                    c["product tests"] += 1


def interpolate(K, s, proofs, A, c):
    def evaluate(k):
        if k not in cache:
            cache[k] = prod(point[i] for i in k)
        return cache[k]

    for word in combinations_with_replacement(s, 5):
        point = Counter(word)
        cache = {}
        z = [0] * 21
        for k, t in K.items():
            coeff = evaluate(k)
            if coeff:
                for i, x in enumerate(t):
                    z[i] += coeff * x
        for j, n, L in proofs:
            lhs = n * sum(a * b for a, b in zip(A[j], z))
            rhs = sum(
                a * evaluate(tuple(m)) * sum(w * evaluate(tuple(v)) for v, w in q) ** 2
                for a, m, q in L
            )
            require(lhs == rhs, "interpolation")
            c["squares at nodes"] += 1


def run():
    c = Counter()
    for i, name, scores, charts in records():
        g = graphs()[i]
        V = exposed(g, scores, c)
        for s, op, certs in charts:
            for K, cert in zip(rebuild(g, s, op, c), certs, strict=True):
                products(V, K, cert, c)
    for i, name, scores, A, cells in strong_records():
        g = graphs()[i]
        V = exposed(g, scores, c)
        require(
            all(f[0] + sum(a * b for a, b in zip(f[1:], v)) >= 0 for f in A for v in V),
            "orientation of normal",
        )
        for s, p in cells:
            (K,) = rebuild(g, s, [], c)
            interpolate(K, s, p, A, c)
    print("extension audit", dict(sorted(c.items())))


if __name__ == "__main__":
    run()
