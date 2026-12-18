"""Exact verification on Wagner orientation 557. Standard library only."""

from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, permutations
from pathlib import Path
import json
import lzma
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "switch"))
from checks import old, cone, require, add, plus, mul, ONE  # noqa: E402
from trees import covers  # noqa: E402

CELLS = ([0, 1, 2, 3, 4], [0, 1, 2, 3, 5])
POSSIBLE = ([168, 232, 233], [49, 168, 221, 232])
X, Y, U, W, V = [{64**i: 1} for i in range(5)]
VARS = [X, Y, U, W, V]
SPECIAL = (0, 4, 2, 3, 1)


def read():
    return json.loads(lzma.decompress((ROOT / "557.json.xz").read_bytes()))


def coeff(H, B):
    require(len(B) == 17, "size")
    for b in B:
        old.prior.vector(b, 17)
    require(B == list(map(list, zip(*B))), "symmetry")
    cols = list(zip(*H))
    tags = [(0,)] + [(1 + j // 4, 8 + j % 4) for j in range(28)]
    sums = Counter()
    for i, h in enumerate(cols):
        a = [cone.dot(b, h) for b in B]
        for j, g in enumerate(cols):
            sums[tuple(sorted(tags[i] + tags[j]))] += cone.dot(a, g)
    require(not any(sums.values()), "identity")


def forms(U, A, ids, matrices):
    require(
        len(ids) == 17 and all(type(j) is int and 0 <= j < len(U) for j in ids),
        "indices",
    )
    H = [U[j] for j in ids]
    require(len(cone.basis(H)[1]) == 17, "basis")
    D = [[cone.dot(v, a) for v in H] for a in A]
    for B in matrices:
        coeff(H, B)

    @lru_cache(None)
    def vec(k, i):
        return [cone.dot(v, D[i]) for v in matrices[k]]

    def select(F):
        require(
            len(F) in (1, 5)
            and all(type(i) is int and 0 <= i < len(matrices) for i in F),
            "form list",
        )

        @lru_cache(None)
        def q(i, j):
            return tuple(cone.dot(vec(k, i), D[j]) for k in F)

        return q

    return select


def ordered(key):
    p = [None] * 5
    for j, i in enumerate(key):
        p[i] = plus(*(VARS[h] for h in key[: j + 1]))
    return p


def special():
    z = plus(ONE, X)
    c = mul(z, plus(ONE, Y))
    d = mul(c, plus(ONE, U))
    h = plus(ONE, W)
    return [
        [X, mul(d, plus(h, Y)), c, d, z],
        [mul(X, h), mul(d, plus(h, Y)), mul(c, h), mul(d, h), mul(z, h)],
    ]


def chart(case):
    for key in permutations(range(5)):
        if case == 0 and key == SPECIAL:
            yield from special()
        else:
            yield ordered(key)


def on_cell(P, p):
    @lru_cache(None)
    def mon(m):
        return mul(mon(m[:-1]), p[m[-1]]) if m else ONE

    @lru_cache(None)
    def value(j):
        return add(*((w, mon(m)) for m, w in P[j].items()))

    return value


def pos(p):
    return all(z >= 0 for z in p.values())


def shifted(pair, r, value):
    i, j = pair
    n, d = r
    require(type(n) is type(d) is int and n >= 0 and d > 0, "shift")
    if n:
        require(pos(add((n, value(i)), (d, value(j)))), "shift inequality")


def lower(pair, r, value):
    i, j = pair
    n, d = r
    z = old.negative(value(i))
    residual = add((d, value(j)), (n, value(i)))
    if not pos(residual):
        require(n == 0, "residual")
        residual = {}
    return add((1, residual), (n, z)), add((d, z))


def crossing(value, D, E, q, R, c):
    require(len(R) == len(E), "edge count")
    for i in D:
        for j in D:
            v = q(i, j)
            require(min(v) >= 0 and max(v) > 0, "strict")

    def linear(i, j):
        v = q(i, j)
        if len(v) == 1:
            return {0: v[0]} if v[0] else {}
        return {64**k: z for k, z in enumerate(v) if z}

    @lru_cache(None)
    def lift(a):
        return lower(E[a], R[a], value)

    @lru_cache(None)
    def par(a, k):
        i, j = E[a]
        s, t = lift(a)
        return plus(mul(linear(i, k), s), mul(linear(j, k), t))

    refine = set()
    for a, (i, j) in enumerate(E):
        shifted(E[a], R[a], value)
        n, d = R[a]
        for k in D:
            if any(n * x + d * y < 0 for x, y in zip(q(i, k), q(j, k))):
                require(pos(par(a, k)), "mixed polynomial")
                refine.add((a, k))
    c["mixed polynomials"] += len(refine)
    c["edges"] += len(E)

    for a, b in combinations_with_replacement(range(len(E)), 2):
        i, j = E[a]
        k, m = E[b]
        u, v = R[a]
        w, z = R[b]
        c["pairs"] += 1
        if (a, k) not in refine or (b, i) not in refine:
            if all(
                u * w * p + u * z * r + v * w * s + v * z * t >= 0
                for p, r, s, t in zip(q(i, k), q(i, m), q(j, k), q(j, m))
            ):
                continue
        sb, tb = lift(b)
        target = plus(mul(par(a, k), sb), mul(par(a, m), tb))
        require(pos(target), "cross polynomial")
        c["cross polynomials"] += 1
    lift.cache_clear()
    par.cache_clear()
    q.cache_clear()


def run_cell(P, p, possible, adj, select, rec, c):
    D, F, R = rec
    value = on_cell(P, p)
    require([i for i in possible if not pos(value(i))] == D, "active list")
    if not D:
        require(F == R == [], "unused")
        c["direct"] += 1
    else:
        E = [(i, j) for i in D for j in adj[i]]
        crossing(value, D, E, select(F), R, c)
        c["constant" if len(F) == 1 else "linear"] += 1
    value.cache_clear()


def inputs(A):
    g = old.census()[557][1]
    C, T = old.data(g)
    scores = dict(old.prior.check9.read()[1])[557]
    U = [(1,) + old.winner(T, z) for z in scores]
    rows, f = cone.rays(U)
    for a in A:
        old.prior.vector(a, 29)
    require(len(A) == len(f) and set(map(tuple, A)) == f, "directions")
    require(len(C) == 6 and covers(C, CELLS), "cover")
    return U, rows, C, T


def base(A, T, C, rows, k, W, c):
    s = CELLS[k]
    H = old.coefficients(T, C, s)
    c["terms"] += len(H)
    require(all(not any(cone.reduce(v, rows)) for v in H.values()), "span")
    P = [{m: z for m, v in H.items() if (z := cone.dot(f, v))} for f in A]
    need = [j for j, p in enumerate(P) if j not in POSSIBLE[k] and not pos(p)]
    require([i for i, w in W] == need, "base")
    for j, w in W:
        old.zero_check(P[j], s, w, c)
    return [{tuple(s.index(i) for i in m): w for m, w in p.items()} for p in P]


def verify(A, ids, B, tables):
    U, rows, C, T = inputs(A)
    select = forms(U, A, ids, B)
    total = Counter(rays=len(A), matrices=len(B))
    require(len(tables) == 2, "charts")
    for k, (W, cells) in enumerate(tables):
        c = Counter()
        P = base(A, T, C, rows, k, W, c)
        D = POSSIBLE[k]
        adj = {i: [j for h, j in old.pairs(A, U, [i])] for i in D}
        for p, rec in zip(chart(k), cells, strict=True):
            run_cell(P, p, D, adj, select, rec, c)
        print(k, dict(sorted(c.items())), flush=True)
        total.update(c)
    return total


if __name__ == "__main__":
    print(557, dict(sorted(verify(*read()).items())))
