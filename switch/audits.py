"""Alternative reconstruction; optional python-flint 0.9.0."""

from collections import Counter
from itertools import combinations_with_replacement
from math import prod
from flint import fmpz_mpoly_ctx
import checks
from checks import require, old
from auditm import inner, rank, facets, vec, combine, multiply, lower, test
import audit


def samples(n):
    for i, j in combinations_with_replacement(range(n), 2):
        yield [int(k == i or k == j) for k in range(n)]


def representations(U, A, cell, c):
    ids, B = cell[:2]
    base = [U[j] for j in ids]
    require(rank(base) == rank(U) == 16, "basis")

    def dual(z):
        return [inner(z, r) for r in base]

    def map_b(v):
        return [inner(b, v) for b in B]

    for a in samples(7):
        for x in samples(4):
            for m in (-1, 0, 1):
                f = dual([m] + [u * v for u in a for v in x])
                require(inner(f, map_b(f)) == 0, "rank-one interpolation")
                c["rank-one tests"] += 1
    return [dual(z) for z in A], map_b


def polys(g, s, U, A, D, cell, c):
    (H,) = audit.compare(g, s, [], c)
    require(rank(U + list(H.values())) == 16, "span")
    p = [{m: inner(v, f) for m, v in H.items()} for f in A]
    W, L = cell[2:4]
    for j, z in enumerate(p):
        if j not in D:
            audit.square(z, dict(W).get(j, []), s, c)
    for i, j, a, w in L:
        audit.square({m: p[j][m] + a * p[i][m] for m in H}, w, s, c)
    return p


def pairs(E, D, rep, P, cell, omitted, c, low=False):
    V, transform = rep

    def lifted(key, t):
        i, j = key
        return [y + t * x for x, y in zip(V[i], V[j])]

    def polar(x, y):
        return inner(transform(x), y)

    adj = {(i, j): a for i, j, a, _ in cell[3]}
    if low:
        adj[30, 6] = 1
    W = {e: lifted(e, adj.get(e, 0)) for e in E}
    H = {e: transform(v) for e, v in W.items()}
    for i in D:
        require(all(polar(V[i], V[k]) > 0 for k in D), "strict")
        require(all(inner(V[i], w) >= 0 for w in H.values()), "mixed")
    todo = {} if low else {(tuple(a), tuple(b)): R for a, b, *R in cell[-1]}
    exp = set()
    P = list(map(vec, P))
    for a, b in combinations_with_replacement(E, 2):
        c["pairs"] += 1
        if inner(H[a], W[b]) >= 0:
            continue
        i, j = a
        k, m = b
        if (j, m) in omitted:
            require(i == k == 30, "special")
            exp.add((j, m))
            continue
        tag, u, v, proof = todo.pop((a, b))
        require(0 <= u <= adj.get(a, 0) and 0 <= v <= adj.get(b, 0), "shifts")
        r, s = lifted(a, u), lifted(b, v)
        B = polar(V[i], V[k])
        d, e = polar(V[i], s), polar(r, V[k])
        h = -polar(r, s)
        require(h > 0 and min(d, e) >= 0, "pair signs")
        J = combine((1, P[j]), (u, P[i]))
        M = combine((1, P[m]), (v, P[k]))
        z = multiply(J, M)
        if tag == 1:
            target = combine((B, z), (-h, multiply(lower(P[i]), lower(P[k]))))
        else:
            require(tag == 5, "tag")
            x = lower(combine((h, P[i]), (d, J)))
            y = lower(combine((h, P[k]), (e, M)))
            target = combine((B * h, z), (-1, multiply(x, y)))
        test(target, proof)
        c["products"] += 1
    require(not todo and exp == omitted, "coverage")


def check_charts(P, forms, table, quotient, squares, c):
    ctx = fmpz_mpoly_ctx.get(("t", "x", "y", "v"))
    t, x, y, v = ctx.gens()
    a, b, c0, f = x * (1 + t) * (1 + x), t**2 * x, (1 + t) ** 2 * (1 + x), t * x
    w = t**2 * (1 + t)

    def reconstruct(poly, i):
        return sum(z * prod(poly[j] for j in m) for m, z in P[i].items() if z)

    def pairing(part, poly, j, m):
        U, F = forms[part]

        def crossing(h):
            p, q = reconstruct(poly, h), reconstruct(poly, 30)
            return [p * r - q * s for r, s in zip(U[30], U[h])]

        return sum(x * y for x, y in zip(F(crossing(j)), crossing(m)))

    def positive(poly):
        require(all(z >= 0 for z in poly.coeffs()), "negative coefficient")

    # Factorization of the sole potential negative in I.
    ring = fmpz_mpoly_ctx.get(("a", "b", "c", "d", "f"))
    a1, b1, c1, d1, f1 = ring.gens()
    h = b1 + f1
    ref = (
        f1
        * (h + d1)
        * (c1 + d1 + f1)
        * sum(ring.gens())
        * ((a1 * h + c1 * f1) * h - a1 * b1 * c1)
    )
    require(reconstruct([a1, b1, c1, d1, 0, f1], 30) == ref, "factorization")
    low = [z * (1 + v) for z in (a, b, c0 * (1 + y), 0, 0, f)]
    low[3] = w
    mid = [a, b, c0 * (1 + v + y), w * (1 + v), 0, f]
    high = [a, b, c0 * (1 + y), w * (1 + y) + v, 0, f]
    for j, m, W in table:
        positive(pairing(0, mid, j, m))
        z = pairing(0, high, j, m)
        R = Counter(z.to_dict())
        for k, p, u, s in W:
            r = tuple(2 * h - b for h, b in zip(k, p))
            require(
                min(r) >= 0 and 4 * u * s >= R[tuple(k)] ** 2 and min(u, s) > 0,
                "two-term estimate",
            )
            R[tuple(p)] -= u
            R[r] -= s
            R[tuple(k)] = 0
        require(min(R.values()) >= 0, "high residual")
        c["two-term estimates"] += len(W)
    positive(reconstruct(low, 6) + reconstruct(low, 30))
    positive(pairing(1, low, 5, 9))
    factor = (
        t**4
        * x**7
        * (1 + t) ** 5
        * (1 + x) ** 2
        * (sum(low) - low[0] - low[2])
        * sum(low)
        * (low[2] + low[3] + low[5]) ** 2
    )
    q = sum(
        h * t**i * x**j * y**k * w**p * (v + 1) ** (2 - p)
        for (i, j, k, p), h in quotient
    )
    require(pairing(1, low, 4, 47) == factor * q * (1 + v) ** 8, "low product")
    scale, terms = squares
    q *= scale

    def mon(seq):
        return prod(ctx.gens()[i] for i in seq)

    for a0, m, L in terms:
        q -= a0 * mon(m) * sum(h * mon(p) for p, h in L) ** 2
    positive(q)
    c["low squares"] += len(terms)


def run():
    count = Counter()
    g = old.census()[548][1]
    C, _ = old.data(g)
    require(Counter(C[2] + C[5]) == Counter(C[3] + C[4]), "cycle relation")
    scores = dict(old.prior.check9.read()[1])[548]
    U = [[1] + v for v in audit.exposed(g, scores, count)]
    A, first, second, table, q, sq = checks.read()
    Ds = [[30], [30, 58, 130]]
    E = facets(U, A, Ds[1], [], count)
    J = [e for e in E if e[0] == 30]
    forms = [representations(U, A, cell, count) for cell in (first, second)]
    exceptions = {(6, 48), (10, 25), (25, 68), (25, 114), (25, 162)}
    P = polys(g, [0, 1, 2, 3, 5], U, A, Ds[0], first, count)
    pairs(J, Ds[0], forms[0], P, first, exceptions, count)
    pairs(J, Ds[0], forms[1], P, first, {(4, 47), (5, 9)}, count, True)
    require({tuple(t[:2]) for t in table} == exceptions, "high table")
    check_charts(P, forms, table, q, sq, count)
    P = polys(g, [0, 1, 2, 4, 5], U, A, Ds[1], second, count)
    pairs(E, Ds[1], forms[1], P, second, set(), count)
    print(dict(sorted(count.items())))


if __name__ == "__main__":
    run()
