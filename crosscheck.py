"""Second calculation: determinants, functional digraphs and interpolation."""

from itertools import product, combinations_with_replacement
from collections import Counter
from cases import graphs, require
from verify import inputs
from minors import derived, setup


def exposed(g, scores, stats):
    cols, _ = setup(g)
    options = []
    for r in range(6):
        rows = []
        for f in product(
            *[([v] if v == r else [b for a, b in g if a == v]) for v in range(6)]
        ):
            t = f
            for _ in range(3):
                t = tuple(t[i] for i in t)
            if set(t) == {r}:
                rows.append(tuple(int(f[g[j][0]] == g[j][1]) for j in cols))
        options.append(rows)
    V = []
    for w in scores:
        A = []
        for rows in options:
            seq = sorted((sum(x * y for x, y in zip(row, w)), row) for row in rows)
            require(len(seq) == 1 or seq[-1][0] > seq[-2][0], "tie")
            A.append(seq[-1][1])
            stats["maxima"] += 1
        V.append([u - v for a in A[1:] for u, v in zip(a, A[0])])
    return V


def evaluations(x):
    # Evaluate on (e_i+e_j,e_p+e_q), including diagonal pairs.
    for i, j in combinations_with_replacement(range(5), 2):
        a, b, c, d = [u + v for u, v in zip(x[4 * i : 4 * i + 4], x[4 * j : 4 * j + 4])]
        yield from (
            2 * a,
            a + b,
            a + c,
            a + d,
            2 * b,
            b + c,
            b + d,
            2 * c,
            c + d,
            2 * d,
        )


def audit():
    stats = Counter()
    for i, name, scores, charts, proofs in inputs():
        g = graphs()[i]
        V = exposed(g, scores, stats)
        U = [list(evaluations(v)) for v in V]
        for h, w in zip(sorted(set(derived(g, charts, stats))), proofs, strict=True):
            if len(w[0]) == 2:
                a = sum(c for _, c in w)
                require(
                    all(
                        a * x == h[0] * sum(c * V[j][k] for j, c in w)
                        for k, x in enumerate(h[1:])
                    ),
                    "matrix",
                )
                stats["entries"] += 20
            else:
                for k, x in enumerate(evaluations(h[1:])):
                    d = [x - h[0] * v[k] for v in U]
                    require(sum(c * d[j] * d[z] for j, z, c in w) == 0, "evaluation")
                    stats["polarizations"] += 1
    print("independent checks", dict(sorted(stats.items())))


if __name__ == "__main__":
    audit()
