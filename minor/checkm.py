"""Integer verification of the separator-minor argument."""

from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import sys
import lzma
import json

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "wagner"))
import checkw as prior  # noqa: E402
from cases import require, census  # noqa: E402
from trees import data, winner, coefficients  # noqa: E402
import cone  # noqa: E402
import matrix  # noqa: E402

# x,y,u,v are 1-based coordinates after the mass at position 0.
# The signed form is sign*(x*y-u*v).
FORMS = {531: (18, 24, 20, 22, -1), 533: (22, 28, 24, 26, 1)}


def read():
    return json.loads(lzma.decompress((ROOT / "proof.json.xz").read_bytes()))


def add(*terms):
    z = Counter()
    for a, p in terms:
        for m, w in p.items():
            z[m] += a * w
    return {m: w for m, w in z.items() if w}


def mul(p, q):
    z = Counter()
    for i, a in p.items():
        for j, b in q.items():
            z[tuple(sorted(i + j))] += a * b
    return z


def negative(p):
    return {k: -x for k, x in p.items() if x < 0}


def zero_check(p, s, w, c):
    if w:
        matrix.certify(p, s, w, c)
    else:
        require(all(v >= 0 for v in p.values()), "negative coefficient")
    c["scalar"] += 1


def pairs(A, U, D):
    # An adjacent pair has no third ray vanishing on all common tights.
    masks = [sum(1 << j for j, u in enumerate(U) if not cone.dot(a, u)) for a in A]
    return [
        (i, j)
        for i in D
        for j in range(len(A))
        if j != i
        and not any(
            h not in (i, j) and m & (masks[i] & masks[j]) == (masks[i] & masks[j])
            for h, m in enumerate(masks)
        )
    ]


def form(i, A, U):
    x, y, u, v, sign = FORMS[i]

    def r(j):
        return (j - 1) // 4

    def column(j):
        return (j - 1) % 4

    require(
        r(x) == r(u)
        and r(y) == r(v)
        and column(x) == column(v)
        and column(y) == column(u)
        and sign in (1, -1),
        "minor",
    )
    rows, R = cone.rays(U)
    for f in A:
        prior.vector(f, len(U[0]))
    require(set(map(tuple, A)) == R and len(R) == len(A), "rays")
    for j in (x, y, u, v):
        e = [int(h == j) for h in range(len(U[0]))]
        require(not any(cone.reduce(e, rows)), "coordinate")
    Q = [
        [sign * (a[x] * b[y] + a[y] * b[x] - a[u] * b[v] - a[v] * b[u]) for b in A]
        for a in A
    ]
    return rows, Q


def bounds(P, Q, D, edges, s, base, shifts, c):
    n = len(P)
    require(
        D and len(set(D)) == len(D) and all(type(i) is int and 0 <= i < n for i in D),
        "active",
    )
    require(all(Q[i][h] > 0 for i in D for h in D), "strict pairs")
    require(
        [x[0] for x in base]
        == [i for i in range(n) if i not in D and min(P[i].values(), default=0) < 0],
        "base list",
    )
    for i, w in base:
        zero_check(P[i], s, w, c)
    a = dict.fromkeys(edges, 0)
    for h, j, t, w in shifts:
        require((h, j) in a and a[h, j] == 0 and type(t) is int and t > 0, "shift")
        a[h, j] = t
        zero_check(add((1, P[j]), (t, P[h])), s, w, c)
    for (i, j), t in a.items():
        require(all(Q[j][h] + t * Q[i][h] >= 0 for h in D), "mixed pair")
    return a


def goal(P, key, t, b, d, e, g, mode, rest, s):
    (i, j), (k, m) = key
    p = add((1, P[j]), (t[i, j], P[i]))
    q = add((1, P[m]), (t[k, m], P[k]))
    z = mul(p, q)
    if mode == 1:
        return add((b, z), (-g, mul(negative(P[i]), negative(P[k]))))
    if mode == 5:
        X = add((g, P[i]), (d, p))
        Y = add((g, P[k]), (e, q))
        return add((g * b, z), (-1, mul(negative(X), negative(Y))))
    require(mode == 6 and i == k, "envelope")
    (records,) = rest
    for mon, w in records:
        require(
            len(mon) == 7
            and all(type(j) is int and j in s for j in mon)
            and sorted(mon) == mon
            and type(w) is int,
            "envelope term",
        )
    X = {tuple(m): w for m, w in records}
    require(all(v >= 0 for v in add((1, X), (1, P[i])).values()), "upper bound")
    return add((b, z), (-g, mul(X, X)))


def product_tests(P, Q, edges, t, s, table, c):
    proofs = iter(table)
    for (i, j), (k, m) in combinations_with_replacement(edges, 2):
        a = t[i, j]
        f = t[k, m]
        b = Q[i][k]
        d = b * f + Q[i][m]
        e = b * a + Q[j][k]
        g = -(b * a * f + Q[i][m] * a + Q[j][k] * f + Q[j][m])
        require(b > 0 and min(d, e) >= 0, "sign")
        c["edge pairs"] += 1
        if g <= 0:
            continue
        row = next(proofs, None)
        require(row and row[:2] == [[i, j], [k, m]], "cross order")
        _, _, mode, *rest, w = row
        require(type(mode) is int and len(rest) == int(mode == 6), "mode")
        poly = goal(P, ((i, j), (k, m)), t, b, d, e, g, mode, rest, s)
        zero_check(poly, s, w, c)
        c["mode " + str(mode)] += 1
    require(next(proofs, None) is None, "extra pair")


def graph(G, scores, rec):
    i, A, D, base, shifts, table = rec
    n, g = G[i]
    C, T = data(g)
    require(n == 8 and len(C) == 5, "size")
    s = list(range(5))
    V = [winner(T, w) for w in scores]
    U = [(1,) + v for v in V]
    rows, Q = form(i, A, U)
    K = coefficients(T, C, s)
    require(all(not any(cone.reduce(x, rows)) for x in K.values()), "span")
    P = [{m: z for m, x in K.items() if (z := cone.dot(a, x))} for a in A]
    edges = pairs(A, U, D)
    c = Counter(rays=len(A), active=len(D), edges=len(edges), coefficients=len(K))
    t = bounds(P, Q, D, edges, s, base, shifts, c)
    product_tests(P, Q, edges, t, s, table, c)
    return c


def run():
    G = census()
    scores = dict(prior.check9.read()[1])
    L = read()
    require([r[0] for r in L] == list(FORMS), "IDs")
    for r in L:
        i = r[0]
        print(i, dict(sorted(graph(G, scores[i], r).items())), flush=True)
    print("remaining", sorted(set(prior.TESTS) - set(FORMS)))


if __name__ == "__main__":
    run()
