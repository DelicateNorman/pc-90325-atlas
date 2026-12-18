"""Certificate for the fixed-drive question on Wagner orientation 548."""

from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, product
from pathlib import Path
import json
import lzma
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "minor"))
import checkm as old  # noqa: E402
from checkm import add, require, cone  # noqa: E402
from trees import covers  # noqa: E402

CELLS = [[0, 1, 2, 3, 5], [0, 1, 2, 4, 5]]
ACTIVE = [[30], [30, 58, 130]]
SPECIAL = [(6, 48), (10, 25), (25, 68), (25, 114), (25, 162)]


def read():
    return json.loads(lzma.decompress((ROOT / "548.json.xz").read_bytes()))


def form(U, A, ids, B):
    n = len(ids)
    require(
        n == len(B) == 16 and all(type(i) is int and 0 <= i < len(U) for i in ids),
        "basis ids",
    )
    for row in B:
        old.prior.vector(row, n)
    require(B == list(map(list, zip(*B))), "symmetry")
    V = [U[i] for i in ids]
    # mass variable 0; seven row variables 1..7 and columns 8..11.
    labels = [(0,)] + [(r, c) for r in range(1, 8) for c in range(8, 12)]

    def matprod(v):
        return [cone.dot(v, b) for b in B]

    H = list(map(matprod, zip(*V)))
    Z = Counter()
    for j, col in enumerate(zip(*V)):
        for k, v in enumerate(H):
            Z[tuple(sorted(labels[j] + labels[k]))] += cone.dot(col, v)
    require(not any(Z.values()), "rank-one identity")
    D = [[cone.dot(a, u) for u in V] for a in A]
    return [[cone.dot(b, h) for b in D] for h in map(matprod, D)]


def crossings(P, Q, E, r, s, table, skip, c):
    todo = iter(table)
    exceptional = []
    for a, b in combinations_with_replacement(E, 2):
        i, j = a
        k, m = b

        def signs(u, v):
            B = Q[i][k]
            return (
                B,
                Q[i][m] + v * B,
                Q[j][k] + u * B,
                -(Q[j][m] + u * Q[i][m] + v * Q[j][k] + u * v * B),
            )

        c["pairs"] += 1
        if signs(r[a], r[b])[3] <= 0:
            continue
        if (j, m) in skip:
            require(i == k == 30, "special edge")
            exceptional.append((j, m))
            continue
        row = next(todo, None)
        require(row and row[:2] == [list(a), list(b)], "pair table")
        mode, u, v, w = row[2:]
        require(
            type(u) is type(v) is type(mode) is int
            and mode in (1, 5)
            and 0 <= u <= r[a]
            and 0 <= v <= r[b]
            and (a != b or u == v),
            "product parameters",
        )
        B, d, e, g = signs(u, v)
        require(min(d, e) >= 0 and g > 0, "mixed signs")
        z = old.goal(P, (a, b), {a: u, b: v}, B, d, e, g, mode, [], s)
        old.zero_check(z, s, w, c)
        c["tag " + str(mode)] += 1
    require(next(todo, None) is None and exceptional == skip, "coverage")


# Sparse polynomial operations with exponents in base 64.
# Products have degrees at most 42,28,14,14 respectively.
ONE = {0: 1}
T, X, Y, V = [{64**j: 1} for j in range(4)]


def mul(*factors):
    z = ONE
    for f in factors:
        h = Counter()
        for a, p in z.items():
            for b, q in f.items():
                h[a + b] += p * q
        z = {m: w for m, w in h.items() if w}
    return z


def plus(*factors):
    return add(*((1, f) for f in factors))


T1, X1, Y1, V1 = map(lambda f: plus(ONE, f), (T, X, Y, V))
A0, B0, C0, F0 = mul(X, T1, X1), mul(T, T, X), mul(T1, T1, X1, Y1), mul(T, X)
W0 = mul(T, T, T1)


def substitution(P, indices, d, c=C0, scale=ONE):
    factors = {
        0: mul(A0, scale),
        1: mul(B0, scale),
        2: mul(c, scale),
        3: d,
        5: mul(F0, scale),
    }

    @lru_cache(None)
    def mon(m):
        return mul(mon(m[:-1]), factors[m[-1]]) if m else ONE

    result = {i: add(*((w, mon(m)) for m, w in P[i].items() if w)) for i in indices}
    mon.cache_clear()
    return result


def evaluation(Q, H, j, m):
    N = H[30]  # signed P30
    return add(
        (Q[30][30], mul(H[j], H[m])),
        (-Q[30][j], mul(H[m], N)),
        (-Q[30][m], mul(H[j], N)),
        (Q[j][m], mul(N, N)),
    )


def code(m):
    require(len(m) == 4 and all(type(i) is int and 0 <= i < 64 for i in m), "exponent")
    return sum(k * 64**j for j, k in enumerate(m))


def amgm(z, w):
    R = Counter(z)
    for mid, a, r, s in w:
        k = code(mid)
        u = code(a)
        v = code([2 * i - j for i, j in zip(mid, a)])
        require(
            type(r) is type(s) is int
            and min(r, s) > 0
            and R[k] < 0
            and 4 * r * s >= R[k] ** 2,
            "AM-GM",
        )
        R[k] = 0
        R[u] -= r
        R[v] -= s
        require(R[u] >= 0 and R[v] >= 0, "budget")
    require(all(x >= 0 for x in R.values()), "remainder")


def square_low(z, proof):
    n, terms = proof
    require(type(n) is int and n > 0, "scale")
    R = Counter(add((n, z)))

    def tag(m):
        require(all(type(i) is int and i in range(4) for i in m), "variable")
        return sum(64**i for i in m)

    for w, k, poly in terms:
        require(type(w) is int and w > 0 and poly, "square weight")
        for m, b in poly:
            require(type(b) is int, "square coefficient")
            require(all(k.count(j) + 2 * m.count(j) < 64 for j in range(4)), "degree")
        for (u, b), (v, d) in product(poly, repeat=2):
            R[tag(k) + tag(u) + tag(v)] -= w * b * d
    require(all(x >= 0 for x in R.values()), "low remainder")


def low(P, Q, quotient, proof):
    # First check the reduction before specializing the unrestricted d.
    h = substitution(P, [4, 47, 30], V)
    G = mul(
        T,
        T,
        T,
        T,
        X,
        X,
        X,
        X,
        X,
        X,
        X,
        T1,
        T1,
        T1,
        T1,
        T1,
        X1,
        X1,
        plus(B0, V, F0),
        plus(A0, B0, C0, V, F0),
        plus(C0, V, F0),
        plus(C0, V, F0),
    )
    R = {}
    reduced = []
    for key, z in quotient:
        m = code(key)
        i, j, k, power = key
        require(
            i <= 10
            and j <= 5
            and k <= 3
            and power <= 2
            and type(z) is int
            and m not in R,
            "quotient",
        )
        R[m] = z
        reduced.append(
            (z, mul({code([i, j, k, 0]): 1}, *[W0] * power, *[V1] * (2 - power)))
        )
    require(mul(G, R) == evaluation(Q, h, 4, 47), "factor")
    square_low(add(*reduced), proof)
    h = substitution(P, [6, 30, 5, 9], W0, scale=V1)
    require(all(x >= 0 for x in plus(h[6], h[30]).values()), "low shift")
    require(all(x >= 0 for x in evaluation(Q, h, 5, 9).values()), "low pair")


def upper(P, Q, table, c):
    indices = {30} | {i for pair in SPECIAL for i in pair}
    h = substitution(P, indices, mul(W0, V1), mul(T1, T1, X1, plus(Y1, V)))
    g = substitution(P, indices, plus(mul(W0, Y1), V))
    require([(j, m) for j, m, _ in table] == SPECIAL, "high list")
    for j, m, w in table:
        require(all(x >= 0 for x in evaluation(Q, h, j, m).values()), "middle")
        amgm(evaluation(Q, g, j, m), w)
        c["AM-GM"] += len(w)


def factor(P):
    a, b, c, d, f = [{(i,): 1} for i in CELLS[0]]

    def times(*polys):
        out = {(): 1}
        for p in polys:
            out = old.mul(out, p)
        return out

    h = plus(b, f)
    v = add((1, times(a, h, h)), (1, times(c, f, h)), (-1, times(a, b, c)))
    require(
        add((1, times(f, plus(b, d, f), plus(c, d, f), plus(a, b, c, d, f), v)))
        == P[30],
        "P30",
    )


def verify(A, first, second, table, quotient, squares):
    n, g = old.census()[548]
    C, T = old.data(g)
    scores = dict(old.prior.check9.read()[1])[548]
    U = [(1,) + old.winner(T, w) for w in scores]
    rows, f = cone.rays(U)
    require(n == 8 and covers(C, CELLS), "cells")
    for a in A:
        old.prior.vector(a, 29)
    require(set(map(tuple, A)) == f and len(f) == len(A), "directions")
    c = Counter(rays=len(A))
    forms = [form(U, A, *cell[:2]) for cell in (first, second)]
    for k, cell in enumerate((first, second)):
        s, D = CELLS[k], ACTIVE[k]
        K = old.coefficients(T, C, s)
        require(all(not any(cone.reduce(v, rows)) for v in K.values()), "span")
        P = [{m: x for m, v in K.items() if (x := cone.dot(a, v))} for a in A]
        E = old.pairs(A, U, D)
        Q = forms[k]
        W, L, R = cell[2:]
        r = old.bounds(P, Q, D, E, s, W, L, c)
        crossings(P, Q, E, r, s, R, [] if k else SPECIAL, c)
        c["terms"] += len(K)
        c["edges"] += len(E)
        if k == 0:
            factor(P)
            upper(P, Q, table, c)
            r[30, 6] = 1
            B = forms[1]
            require(
                B[30][30] > 0
                and all(B[j][30] + u * B[30][30] >= 0 for (_, j), u in r.items()),
                "switch signs",
            )
            crossings(P, B, E, r, s, [], [(4, 47), (5, 9)], c)
            low(P, B, quotient, squares)
            c["low squares"] += len(squares[1])
    return c


if __name__ == "__main__":
    print(548, dict(sorted(verify(*read()).items())))
