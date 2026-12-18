"""Second 557 calculation using exact matrices and multivariate polynomials."""

from collections import Counter
from functools import lru_cache
from itertools import product, permutations, combinations_with_replacement
from math import prod
from flint import fmpz_mat, fmpz_mpoly_ctx
import check5
from check5 import old, require
import audit
import audit9
from auditm import facets, rank, inner

ring = fmpz_mpoly_ctx.get(tuple("abcde"))
var = ring.gens()


def axes(n):
    for a, b in combinations_with_replacement(range(n), 2):
        yield [int(t == a or t == b) for t in range(n)]


def matrices(U, A, ids, B, c):
    V = [U[i] for i in ids]
    require(rank(V) == 17, "basis")
    val = fmpz_mat(A) * fmpz_mat(V).transpose()
    # Interpolate the rank-one restriction of each form.
    samples = [
        [m] + [u * v for u in a for v in b]
        for a, b, m in product(axes(7), axes(4), (-1, 0, 1))
    ]
    L = fmpz_mat(samples) * fmpz_mat(V).transpose()
    Q = []
    for row in B:
        M = fmpz_mat(row)
        require(M == M.transpose(), "symmetry")
        R = L * M
        require(
            all(not inner(x, y) for x, y in zip(R.tolist(), L.tolist())), "quadratic"
        )
        c["interpolations"] += len(samples)
        Q.append(val * M * val.transpose())
    return Q


def chart(key, side):
    if side is not None:
        x, y, u, w, _ = var
        a = x
        z = 1 + x
        c = z * (y + 1)
        d = c * (u + 1)
        if side == 0:
            return a, d * (c // z + w), c, d, z
        return a * (1 + w), d * (1 + w + y), c * (1 + w), d * (1 + w), z * (1 + w)
    return [sum(var[t] for t in key[: key.index(j) + 1]) for j in range(5)]


def nonneg(p):
    return all(h >= 0 for h in p.coeffs())


def cell(P, phi, active, edges, rec, Q, c):
    D, forms, shifts = rec
    polys = {}
    mon = {m: prod(phi[i] for i in m) for m in P[0]}

    def target(i):
        if i not in polys:
            polys[i] = sum(v * mon[m] for m, v in P[i].items() if v)
        return polys[i]

    require(D == [j for j in active if not nonneg(target(j))], "directions")
    if not D:
        return
    e = [(i, j) for i, j in edges if i in D]
    c["edges"] += len(e)
    T = [Q[h] for h in forms]
    for i, j in product(D, repeat=2):
        require(all(B[i, j] >= 0 for B in T) and sum(B[i, j] for B in T) > 0, "strict")

    def form(i, j):
        if len(T) == 1:
            return ring.constant(T[0][i, j])
        return sum(B[i, j] * t for t, B in zip(var, T, strict=True))

    U = {
        i: ring.from_dict({m: -z for m, z in target(i).to_dict().items() if z < 0})
        for i in D
    }
    direct = {}
    for h, (i, j) in enumerate(e):
        u, v = shifts[h]
        if u:
            require(nonneg(v * target(j) + u * target(i)), "shift")
        for k in D:
            direct[h, k] = all(B[i, k] * u + B[j, k] * v >= 0 for B in T)

    @lru_cache(None)
    def coeff(h):
        i, j = e[h]
        u, v = shifts[h]
        L = v * target(j) + u * (target(i) + U[i])
        if not nonneg(L):
            require(u == 0, "omission")
            L = ring.constant(0)
        return L, v * U[i]

    @lru_cache(None)
    def mixed(h, k):
        i, j = e[h]
        s, t = coeff(h)
        return s * form(i, k) + t * form(j, k)

    for h, k in direct:
        if not direct[h, k]:
            require(nonneg(mixed(h, k)), "mixed")
            c["mixed"] += 1
    for h, l0 in combinations_with_replacement(range(len(e)), 2):
        i, j = e[h]
        k, m = e[l0]
        a, b = shifts[h]
        u, v = shifts[l0]
        c["pairs"] += 1
        if (direct[h, k] or direct[l0, i]) and all(
            u * (a * B[i, k] + b * B[j, k]) + v * (a * B[i, m] + b * B[j, m]) >= 0
            for B in T
        ):
            continue
        # Reverse the order of contraction.
        p, q = coeff(h)
        require(nonneg(p * mixed(l0, i) + q * mixed(l0, j)), "cross")
        c["cross"] += 1
    coeff.cache_clear()
    mixed.cache_clear()
    c["active cells"] += 1


def run():
    c = Counter()
    g = old.census()[557][1]
    a, s, b, tables = check5.read()
    C, _ = old.data(g)
    require(Counter(C[0] + C[2] + C[3]) == Counter(C[4] + C[5]), "cycle equality")
    scores = dict(old.prior.check9.read()[1])[557]
    U = [[1] + v for v in audit.exposed(g, scores, c)]
    print("families", audit9.all_arcs(g, scores), flush=True)
    adj = facets(U, a, [49, 168, 221, 232, 233], [], c)
    Q = matrices(U, a, s, b, c)
    for k, (W, L) in enumerate(tables):
        active = [[168, 232, 233], [49, 168, 221, 232]][k]
        s = [0, 1, 2, 3, k + 4]
        (K,) = audit.compare(g, s, [], c)
        require(rank(U + list(K.values())) == 17, "span")
        P = [{m: inner(f, v) for m, v in K.items()} for f in a]
        for i, p in enumerate(P):
            if i not in active:
                audit.square(p, dict(W).get(i, []), s, c)
        P = [{tuple(s.index(h) for h in m): z for m, z in p.items()} for p in P]
        cells = iter(L)
        for key in permutations(range(5)):
            for side in [0, 1] if k == 0 and key == (0, 4, 2, 3, 1) else [None]:
                cell(P, chart(key, side), active, adj, next(cells), Q, c)
                c["total cells"] += 1
        require(next(cells, None) is None, "extra")
        print(k, dict(sorted(c.items())), flush=True)


if __name__ == "__main__":
    run()
