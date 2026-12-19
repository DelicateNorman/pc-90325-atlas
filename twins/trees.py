"""Direct tree products, independent flow formulas and polarization."""

from itertools import combinations
from math import prod
from flint import fmpz_mat, fmpz_mpoly_ctx
from response import read, cv, require
from audit import polar


def routing(name, R):
    u, v, b, a, c = R.gens()
    X = (1 + u + v) * (1 + a)
    if name == "1126":
        X *= 1 + c
    if name == "1366":
        X = (1 + u + v) * (1 + a + c)
        Y = b * X
        h = Y // (1 + a + c) * a
        leg = Y // (1 + a + c) * c
        j = (u + v) * (1 + a + c)
        k = u * b * (1 + a + c)
        return [
            j,
            X - j,
            h,
            k,
            Y - k,
            leg,
            X + Y - leg,
            j + k,
            X + Y - j - k,
            h + leg,
            X + h,
            Y - h - leg,
        ]
    Y = X * b
    j = (X // (1 + u + v)) * (u + v)
    k = (Y // (1 + u + v)) * u
    h = (X // (1 + a)) * a
    if name == "1136":
        z = c * X
        return [
            z,
            j + k,
            X + Y - j - k,
            h,
            X - h,
            z + Y + h,
            z + h,
            j,
            k,
            X - j,
            Y - k,
            X + Y + z,
        ]
    ell = (h // (1 + c)) * c
    return [
        X - h,
        h,
        Y + ell,
        j + k,
        X + Y - j - k,
        X - h + Y + ell,
        ell,
        h - ell,
        j,
        k,
        X - j,
        Y - k,
    ]


def trees(q, g, scores):
    keep = [i for i, (x, y) in enumerate(g) if y > min(t for s, t in g if x == s)]
    rows = [[] for _ in range(7)]
    for t in combinations(range(12), 6):
        succ = {g[e][0]: g[e][1] for e in t}
        if len(succ) != 6:
            continue
        (root,) = set(range(7)) - set(succ)
        succ[root] = root
        for _ in range(3):
            succ = {a: succ[b] for a, b in succ.items()}
        if all(y == root for y in succ.values()):
            rows[root].append((prod(q[e] for e in t), tuple(int(e in t) for e in keep)))
    V = []
    for score in scores:
        wins = []
        for row in rows:
            Z = sorted((sum(s * x for s, x in zip(score, v)), v) for w, v in row)
            require(len(Z) == 1 or Z[-1][0] > Z[-2][0], "tie")
            wins.append(Z[-1][1])
        V.append([j - i for row in wins[1:] for i, j in zip(wins[0], row)])
    masses = [sum(w for w, v in row) for row in rows]
    require(all(t == masses[0] for t in masses), "mass")
    chord = [[sum(w for w, v in row if v[e]) for e in range(5)] for row in rows]
    return V, [masses[0]] + [y - x for row in chord[1:] for x, y in zip(chord[0], row)]


def run(name, record, graph):
    ring = fmpz_mpoly_ctx.get(tuple("uvbac"))
    tag, _, scores, *_ = graph
    g = cv.arcs(tag)
    V, H = trees(routing(name, ring), g, scores)
    pairs, L, steps, recs = record
    T = [ring.from_dict({tuple(m): h[j] for m, h in pairs if h[j]}) for j in range(31)]
    require(all(x * H[0] == y * T[0] for x, y in zip(T, H)), "response")
    u, v, b, a, c = ring.gens()

    def d(x):
        if name == "1126":
            return x.derivative(0)
        if name == "1366":
            return (v + u * b) * (
                (4 + 3 * v) * x
                - b * x.derivative(2)
                - v * (1 + v) * x.derivative(1)
                - v * u * x.derivative(0)
            )
        return v * (x.derivative(0) - x.derivative(1)) + b * x.derivative(2)

    Y = [d(x).to_dict() for x in T]
    G = fmpz_mat([[1, *row] for row in V] + [x for x, _ in L])
    keys = set().union(*Y)
    W = []
    expected = []
    for m, n, p in recs:
        k = tuple(m)
        keys.remove(k)
        row = [0] * G.nrows()
        for i, w in p:
            row[i] += w
        W.append(row)
        expected.append([n * h.get(k, 0) for h in Y])
    require(not keys and fmpz_mat(W) * G == fmpz_mat(expected), "products")
    count = sum(polar(V, (x[0], x[1:]), w) for x, w in L)
    print(name, len(H[0].to_dict()), len(recs), count, flush=True)


if __name__ == "__main__":
    for name, rec in read().items():
        run(name, rec, cv.read()[name])
