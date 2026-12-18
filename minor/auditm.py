"""Alternative integer checks for the cut, adjacency and product calculations."""

from collections import Counter
from itertools import combinations_with_replacement
from math import gcd
import checkm as main
from checkm import require
import common
import audit9
import auditw
import audit


def rank(rows):
    basis = {}
    for row in rows:
        z = tuple(row)
        while any(z):
            j = max(i for i, v in enumerate(z) if v)
            if j not in basis:
                basis[j] = z
                break
            h = basis[j]
            mix = [h[j] * x - z[j] * y for x, y in zip(z, h)]
            d = gcd(*mix) or 1
            z = tuple(x // d for x in mix)
    return len(basis)


def inner(x, y):
    return sum(a * b for a, b in zip(x, y, strict=True))


def facets(U, A, D, idx, c):
    slacks = [tuple(inner(f, u) for u in U) for f in A]
    expected = {auditw.normalize(h) for h in slacks}
    require(len(A) == len(expected) and expected == auditw.slack_rays(U), "directions")
    d = rank(U)
    for j in idx:
        require(
            rank(U + [[int(k == j) for k in range(len(U[0]))]]) == d, "minor coordinate"
        )
    E = []
    for i in D:
        for j in range(len(A)):
            if j == i:
                continue
            W = [u for u, x, y in zip(U, slacks[i], slacks[j]) if x == y == 0]
            if rank(W) == d - 2:
                E.append((i, j))
            c["adjacencies checked"] += 1
    require(E == main.pairs(A, U, D), "adjacencies")
    return E


# Encode each exponent as a digit; degrees never exceed 14.
def tag(m):
    return sum(16**j for j in m)


def vec(poly):
    return {tag(m): w for m, w in poly.items() if w}


def combine(*args):
    d = Counter()
    for w, p in args:
        for k, v in p.items():
            d[k] += w * v
    return {k: v for k, v in d.items() if v}


def multiply(p, q):
    r = Counter()
    for h, w in p.items():
        for j, v in q.items():
            r[h + j] += w * v
    return r


def lower(P):
    return {m: -x for m, x in P.items() if x < 0}


def test(R, w):
    if w:
        a, terms = w
        B = Counter(combine((a, R)))
        for t, p, L in terms:
            for j, (x, u) in enumerate(L):
                B[tag(p) + 2 * tag(x)] -= t * u * u
                for y, v in L[:j]:
                    B[tag(p) + tag(x) + tag(y)] -= 2 * t * u * v
        require(all(x >= 0 for x in B.values()), "squared remainder")
    else:
        require(all(x >= 0 for x in R.values()), "coefficient test")


def verify(G, S, row):
    i, A, D, W, B, R = row
    stats = Counter()
    g = G[i][1]
    U = [[1] + v for v in audit.exposed(g, S, stats)]
    x, y, u, v, sign = main.FORMS[i]
    edges = facets(U, A, D, (x, y, u, v), stats)
    s = list(range(5))
    (H,) = audit.compare(g, s, [], stats)
    P = [{m: inner(f, k) for m, k in H.items()} for f in A]
    for j, p in enumerate(P):
        if j not in D:
            audit.square(p, dict(W).get(j, []), s, stats)
    adj = {e: 0 for e in edges}
    for h, j, t, w in B:
        p = {m: P[j][m] + P[h][m] * t for m in H}
        audit.square(p, w, s, stats)
        adj[h, j] = t

    def det(a):
        return sign * (a[x] * a[y] - a[u] * a[v])

    def polar(a, b):
        return det([j + k for j, k in zip(a, b)]) - det(a) - det(b)

    M = {(h, j): [v + adj[h, j] * z for v, z in zip(A[j], A[h])] for h, j in edges}
    for i0 in D:
        require(all(polar(A[i0], A[j]) > 0 for j in D), "strict")
        require(all(polar(A[i0], b) >= 0 for b in M.values()), "mixed")
    W = {(tuple(k), tuple(t)): z for k, t, *z in R}
    P = list(map(vec, P))
    for r, s1 in combinations_with_replacement(edges, 2):
        stats["pairs"] += 1
        m = -polar(M[r], M[s1])
        if m <= 0:
            continue
        h, j = r
        other, k = s1
        b = polar(A[h], A[other])
        d = polar(A[h], M[s1])
        e = polar(M[r], A[other])
        J = combine((1, P[j]), (adj[r], P[h]))
        K = combine((1, P[k]), (adj[s1], P[other]))
        z = multiply(J, K)
        mode, *rest, w = W.pop((r, s1))
        if mode == 6:
            X = vec({tuple(k): v for k, v in rest[0]})
            require(
                h == other and min(combine((1, X), (1, P[h])).values()) >= 0, "bound"
            )
            target = combine((b, z), (-m, multiply(X, X)))
        elif mode == 5:
            L = lower(combine((m, P[h]), (d, J)))
            N = lower(combine((m, P[other]), (e, K)))
            target = combine((b * m, z), (-1, multiply(L, N)))
        else:
            require(mode == 1, "method")
            target = combine((b, z), (-m, multiply(lower(P[h]), lower(P[other]))))
        test(target, w)
        stats["products"] += 1
    require(not W, "unused")
    print(i, dict(sorted(stats.items())), flush=True)


def classification(G):
    rows, scores, rates = common.load()
    stats = Counter()
    for i in common.POSITIVE:
        audit.audit(G, rows[i], stats)
        if i == 556:
            U = [[1] + v for v in audit.exposed(G[i][1], scores[i], Counter())]
            A = rows[i][4][0]
            facets(U, A, [], [], stats)
            stats["slacks"] = len(A)
    print("positive controls", dict(sorted(stats.items())), flush=True)
    c = Counter()
    for i, q, f, gap in rates:
        g = G[i][1]
        n, t, v = audit9.all_arcs(g, scores[i])
        c.update(families=n, totals=t, unique=v)
        z = auditw.response(g, q)
        require(inner(f, z) == auditw.Fraction(*gap) < 0, "pinned response")
        W = audit.exposed(g, scores[i], Counter())
        require(all(inner(f, [1] + v) >= 0 for v in W), "separator")
    print("full counts and stationarity", dict(c))


if __name__ == "__main__":
    G = main.census()
    scores = dict(main.prior.check9.read()[1])
    for r in main.read():
        verify(G, scores[r[0]], r)
    classification(G)
