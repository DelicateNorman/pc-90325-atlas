"""Separate audit of 554. Requires python-flint 0.9.0."""

from collections import Counter
from itertools import combinations_with_replacement, product
from math import prod
from flint import fmpz_mpoly_ctx
import check1 as main
from check1 import old, require
from auditm import facets, inner, rank
import audit

ring = fmpz_mpoly_ctx.get(("t", "x", "y", "v"))
t, x, y, v = ring.gens()


def evalp(p, w):
    return sum(c * prod(w[j] for j in m) for m, c in p.items() if c)


def axes(n):
    for i, j in combinations_with_replacement(range(n), 2):
        yield [int(k == i or k == j) for k in range(n)]


def matrix(U, rays, form, c):
    ids, B = form
    H = [U[k] for k in ids]
    require(rank(H) == 17, "rank")

    def bilinear(a, b):
        return inner(a, [inner(h, b) for h in B])

    def dual(z):
        return [inner(z, h) for h in H]

    for a, b, m in product(axes(7), axes(4), (-1, 0, 1)):
        z = dual([m] + [i * j for i in a for j in b])
        require(bilinear(z, z) == 0, "identity")
        c["interpolation"] += 1
    return list(map(dual, rays)), bilinear


def nonneg(z):
    require(all(a >= 0 for a in z.coeffs()), "polynomial")


def bounds(z, ws):
    for exp, first, u, s in ws:

        def power(a):
            return prod(j**k for j, k in zip(ring.gens(), a))

        mid = tuple(exp)
        other = [2 * h - k for h, k in zip(mid, first)]
        require(z[mid] < 0 and min(u, s) > 0 and z[mid] ** 2 <= 4 * u * s, "estimate")
        z = z - z[mid] * power(mid) - u * power(first) - s * power(other)
    nonneg(z)


def basic(P, base, tables, c):
    for j, p in enumerate(P):
        if j not in (44, 101, 102, 131, 153, 236):
            audit.square(p, dict(base).get(j, []), list(range(5)), c)
    full = fmpz_mpoly_ctx.get(("a", "b", "c", "d", "e"))
    a, b, h, d, e = full.gens()
    S = sum(full.gens())
    K = evalp(P[153], full.gens())
    G = K // S
    require(G * S == K and G.degrees()[1] == 2, "division")
    C = G.compose(a, 0 * b, h, d, e)
    A = G.compose(a, b**0, h, d, e) + G.compose(a, -(b**0), h, d, e) - 2 * C
    A = A // 2
    B = G.compose(a, b**0, h, d, e) - A - C
    require(G == A * b * b + B * b + C, "quadratic")
    nonneg(A)
    nonneg(C)
    part = full.from_dict({k: -z for k, z in B.to_dict().items() if z < 0})
    for u, w in [(a, a + e), (a + e, e)]:
        low = part - a * h * h * d * (a if u == a else e)
        for r in [low + B, 4 * A * C - low * low]:
            nonneg(r.compose(u, b, h, d, w))
    p = h * a * d - a * (h * h + h * e + e * e) - e * (h + e) * (d + e)
    require(evalp(P[44], full.gens()) == -p * S * e * (b + h) * (b + d), "ray 44")
    J = [44, 101, 102, 131, 236]
    for args, rows in zip(
        [
            (x * (t + 1), v * (x + 1), t * t * (x + 1), y * (x + 1), t * (x + 1)),
            (
                x * (1 + t) * (1 + x) * (1 + y),
                v,
                t * t * x * (1 + y),
                (x + 1) * (t + 1) ** 2 - x * t,
                t * x * (1 + y),
            ),
        ],
        tables,
    ):
        for i, w in zip(J, rows, strict=True):
            bounds(evalp(P[i], args), w)
            c["outside"] += len(w)


def boundary(P, Q, D, edges, phi, moves, c):
    V, pair = Q
    H = {
        j: evalp(P[j], phi)
        for j in set([44, 101, 102, 131, 236] + [e[1] for e in edges])
    }
    for j in (44, 101, 102, 131, 236):
        if j not in D:
            nonneg(H[j])
    E = {}
    shifts = {(i, j): (n, d) for i, j, n, d in moves}
    require(all(pair(V[i], V[k]) > 0 for i in D for k in D), "strict")
    for i, j in edges:
        n, d = shifts.get((i, j), (0, 1))
        if n:
            nonneg(H[j] * d + H[i] * n)
        L = [p * n + q * d for p, q in zip(V[i], V[j])]
        require(all(pair(L, V[k]) >= 0 for k in D), "mixed")
        E[i, j] = L
    c["edges"] += len(E)
    bad = []
    for a, b in combinations_with_replacement(E, 2):
        c["pairs"] += 1
        if pair(E[a], E[b]) < 0:
            bad.append((a, b))
    c["exceptions"] += len(bad)
    return H, bad


def first(H, Q, bad, W, phi):
    V, f = Q
    n = -H[44]
    nonneg(n + H[236])
    s = t * t * x + y
    z = (2 + v) * s - t * x * x
    nonneg(H[21] - n - t**5 * x**3 * (1 + t) * (2 + v) ** 4 * sum(phi) * s * z**2)
    k = (1 + t) * (1 + x) * (1 + x + t)
    require(
        k == x * (1 + t) * (1 + x) + t * x + x * (1 + t + t * t) + (1 + t) ** 2,
        "threshold",
    )
    require(H[45] * y == n * k, "split")
    seen = set()
    for (i, j), (p, q) in bad:
        if q == 21 or (j in (45, 46) and q not in (45, 46)):
            i, j, p, q = p, q, i, j
        a = f(V[i], V[p])
        b = f(V[i], V[q])
        d = f(V[j], V[p])
        r = f(V[j], V[q])
        if j == 21:
            require(
                min(a, b, d) >= 0 and (a + b + d + r >= 0 if q == 21 else b + r >= 0),
                "21",
            )
            continue
        require((a, b, d, r) == (4, 2, 1, -1), "ordinary")
        if (j, q) in seen:
            continue
        seen.add((j, q))
        h = H[q] + 2 * H[j] - n
        if (j, q) == (11, 45):
            nonneg((4 * H[11] * H[45] + h * n).compose(t, x, k + y, v))
        elif (j, q) == (11, 46):
            bounds(h, W)
        else:
            nonneg(h)
    require(len(seen) == 6, "small pairs")


def third(H, Q, bad, ratio):
    V, f = Q
    n = -H[44]
    nonneg(n + H[102])
    r, s = (ring.from_dict({tuple(m): a for m, a in p}) for p in ratio)
    require(H[4] * s == n * r, "ratio identity")
    nonneg(r)
    nonneg(s)
    require(s.compose(t, x, y, 0 * v) != 0, "denominator")
    for (i, j), (k, m) in bad:
        a, b, d, g = [f(V[u], V[w]) for u, w in ((i, k), (i, m), (j, k), (j, m))]
        require(i == 44 and j == 4 and a > 0 and d == 0 and g < 0, "inner signs")
        nonneg(r * (a * H[m] + b * n) + g * s * n)


def run():
    A, W, tables, forms, moves, small, ratio = main.read()
    g = old.census()[554][1]
    scores = dict(old.prior.check9.read()[1])[554]
    c = Counter()
    U = [[1] + row for row in audit.exposed(g, scores, c)]
    E = facets(U, A, [44, 101, 102, 131, 236], [], c)
    (K,) = audit.compare(g, list(range(5)), [], c)
    require(rank(U + list(K.values())) == 17, "span")
    P = [{m: inner(z, h) for m, h in K.items()} for z in A]
    basic(P, W, tables, c)
    shapes = [matrix(U, A, F, c) for F in forms]
    a = x * (1 + t) * (1 + x)
    d = (1 + t) ** 2 * (1 + x) - t * x + y
    z = (1 + t) * (1 + x) + t

    def scaled(r, b):
        return [a * r, b, t**2 * x * r, d * r, t * x * r]

    cases = [
        ([44, 236], scaled(v + 2, t**2 * x)),
        ([44], [2 * x, (1 + v) * t, 2 * t, y + (1 + v) * (1 + x), 2 + 0 * t]),
        ([44, 102], scaled(z * (1 + v), t * t * d + v * z * t * d)),
        ([44, 101, 131], scaled(t**0, t * d + v)),
    ]
    for i, (active, phi) in enumerate(cases):
        F = shapes[min(i, 2)]
        H, bad = boundary(
            P, F, active, [e for e in E if e[0] in active], phi, moves[i], c
        )
        if i == 0:
            first(H, F, bad, small, phi)
        elif i == 2:
            third(H, F, bad, ratio)
        else:
            require(not bad, "uncovered")
    print(dict(sorted(c.items())))


if __name__ == "__main__":
    run()
