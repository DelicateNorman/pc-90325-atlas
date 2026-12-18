"""Integer verifier for the four-region argument on 554."""

from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import json
import lzma
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "switch"))
from checks import old, cone, require, add, mul, plus, ONE, T, X, Y, V, amgm, code  # noqa: E402

ALL = [44, 101, 102, 131, 236]
SETS = [[44, 236], [44], [44, 102], [44, 101, 131]]
ORD = [0, 1, 2, 2]
S = list(range(5))


def read():
    return json.loads(lzma.decompress((ROOT / "554.json.xz").read_bytes()))


def form(U, A, ids, B):
    require(
        len(ids) == len(B) == 17
        and all(type(i) is int and 0 <= i < len(U) for i in ids),
        "form indices",
    )
    for b in B:
        old.prior.vector(b, 17)
    require(B == list(map(list, zip(*B))), "symmetry")
    H = [U[j] for j in ids]
    require(len(cone.basis(H)[1]) == 17, "independence")

    def transform(r):
        return [cone.dot(r, b) for b in B]

    # Mass, then row-column products in row order
    tags = [(0,)] + [(1 + k // 4, 8 + k % 4) for k in range(28)]
    coeff = Counter()
    for p, u in zip(tags, zip(*H)):
        w = transform(u)
        for q, v in zip(tags, zip(*H)):
            coeff[tuple(sorted(p + q))] += cone.dot(w, v)
    require(not any(coeff.values()), "vanishing")
    L = [[cone.dot(f, h) for h in H] for f in A]
    return [[cone.dot(x, y) for y in L] for x in map(transform, L)]


def positive(p, reason):
    require(all(a >= 0 for a in p.values()), reason)


def variables():
    return [{64**j: 1} for j in range(5)]


def substitute(P, phi, ids):
    # Every variable degree in every product is below 64.
    cache = {(): ONE}

    def mon(m):
        if m not in cache:
            cache[m] = mul(mon(m[:-1]), phi[m[-1]])
        return cache[m]

    return {j: add(*((q, mon(m)) for m, q in P[j].items())) for j in ids}


def global_checks(P, W, c):
    a, b, cc, d, e = variables()
    p = substitute(P, variables(), [44, 153])
    total = plus(a, b, cc, d, e)
    residual = add(
        (1, mul(a, cc, d)),
        (-1, mul(a, plus(mul(cc, cc), mul(cc, e), mul(e, e)))),
        (-1, mul(e, plus(cc, e), plus(d, e))),
    )
    require(not plus(p[44], mul(plus(b, cc), plus(b, d), e, total, residual)), "P44")
    # Divide P153 by a+b+c+d+e, as a monic linear polynomial in b.
    parts = [{} for _ in range(4)]
    for k, v in p[153].items():
        n = (k // 64) % 64
        parts[n][k - 64 * n] = v
    h = plus(a, cc, d, e)
    A = parts[3]
    B = add((1, parts[2]), (-1, mul(A, h)))
    C = add((1, parts[1]), (-1, mul(B, h)))
    require(mul(C, h) == parts[0], "division")
    positive(A, "leading")
    positive(C, "constant")
    bound153(A, B, C)
    base = dict(W)
    require(
        [i for i, w in W]
        == [
            j
            for j, z in enumerate(P)
            if j != 153 and j not in ALL and min(z.values(), default=0) < 0
        ],
        "base",
    )
    for j, w in base.items():
        old.zero_check(P[j], S, w, c)


def bound153(A, B, C):
    a, _, cc, d, e = variables()
    neg = {m: z for m, z in B.items() if z < 0}
    for correction, at, et in [(a, T, plus(T, X)), (e, plus(T, X), T)]:
        # K = negative part of B minus a c^2 d min(a,e).
        K = add((-1, neg), (-1, mul(a, cc, cc, d, correction)))

        def expand(pol):
            vals = (at, ONE, Y, V, et)

            def term(k):
                return mul(
                    *(p for j, p in enumerate(vals) for _ in range((k // (64**j)) % 64))
                )

            return add(*((z, term(m)) for m, z in pol.items()))

        positive(expand(plus(B, K)), "middle")
        positive(expand(add((4, mul(A, C)), (-1, mul(K, K)))), "discriminant")


T1, X1, Y1, V1 = (plus(ONE, f) for f in (T, X, Y, V))
A0, C0, E0 = mul(X, T1, X1), mul(T, T, X), mul(T, X)
D0 = plus(mul(X, plus(mul(T, T), T1)), mul(T1, T1))
D1 = plus(D0, Y)
Z = plus(mul(T1, X1), T)
V2 = plus(V1, ONE)


def outside(P, tables, c):
    cases = [
        [mul(X, T1), mul(V, X1), mul(T, T, X1), mul(Y, X1), mul(T, X1)],
        [mul(A0, Y1), V, mul(C0, Y1), D0, mul(E0, Y1)],
    ]
    for phi, table in zip(cases, tables, strict=True):
        h = substitute(P, phi, ALL)
        for i, w in zip(ALL, table, strict=True):
            amgm(h[i], w)
            c["outside estimates"] += len(w)


def scale(a, h, d):
    return [mul(A0, h), a, mul(C0, h), d, mul(E0, h)]


def regions():
    return [
        scale(C0, V2, mul(D1, V2)),
        [plus(X, X), mul(V1, T), plus(T, T), plus(mul(V1, X1), Y), plus(ONE, ONE)],
        scale(mul(T, D1, plus(T, mul(Z, V))), mul(Z, V1), mul(D1, Z, V1)),
        scale(plus(mul(T, D1), V), ONE, D1),
    ]


def validate_edges(H, E, Q, D, moves):
    require(all(Q[i][k] > 0 for i in D for k in D), "strict")
    t = dict.fromkeys(E, (0, 1))
    for i, j, u, v in moves:
        require(
            (i, j) in t
            and t[i, j] == (0, 1)
            and type(u) is type(v) is int
            and min(u, v) > 0,
            "shift",
        )
        positive(add((v, H[j]), (u, H[i])), "shift polynomial")
        t[i, j] = u, v
    for (i, j), (u, v) in t.items():
        require(all(v * Q[j][k] + u * Q[i][k] >= 0 for k in D), "mixed")
    for a, b in combinations_with_replacement(E, 2):
        i, j = a
        k, m = b
        u, v = t[a]
        w, z = t[b]
        if u * w * Q[i][k] + u * z * Q[i][m] + v * w * Q[j][k] + v * z * Q[j][m] < 0:
            yield i, j, k, m


def small(P, H, Q, bad, w):
    n = add((-1, H[44]))
    positive(plus(H[236], n), "small domination")
    ordered = set()
    for i, j, k, m in bad:
        if j in (45, 46) and m != 21:
            i, j, k, m = k, m, i, j
        if m == 21 and j != 21:
            i, j, k, m = k, m, i, j
        require(Q[i][k] == 4, "small core")
        if j == 21:
            require(
                Q[21][k] >= 1 and Q[i][m] >= 1 and Q[j][m] >= (-2 if m == 21 else -1),
                "21 signs",
            )
        else:
            require(
                j in (7, 11, 14)
                and m in (45, 46)
                and Q[j][k] == 1
                and Q[i][m] == 2
                and Q[j][m] == -1,
                "small signs",
            )
            ordered.add((j, m))
    # P21 >= n by extracting a square.
    r = plus(mul(T, T, X), Y)
    p = add((1, mul(V2, r)), (-1, mul(T, X, X)))
    h = mul(T, T, T, X, X, X, T1, V2, V2, V2, V2, plus(*regions()[0]))
    positive(add((1, H[21]), (-1, n), (-1, mul(h, T, T, r, p, p))), "21 square")
    for j, m in ordered:
        z = add((1, H[m]), (2, H[j]), (-1, n))
        if (j, m) == (11, 46):
            amgm(z, w)
        elif (j, m) == (11, 45):
            L = plus(A0, D0, E0)
            require(mul(H[45], Y) == mul(n, L), "45 ratio")
            f = substitute(P, scale(C0, V2, mul(plus(D1, L), V2)), [11, 45, 44])
            positive(
                add(
                    (4, mul(f[11], f[45])),
                    (-1, mul(f[44], plus(f[45], f[11], f[11], f[44]))),
                ),
                "joint",
            )
        else:
            positive(z, "two endpoints")
    require(len(ordered) == 6, "small list")


def ratio_table(rows):
    z = {}
    for m, h in rows:
        require(
            type(h) is int and h > 0 and all(a <= 10 for a in m) and code(m) not in z,
            "ratio data",
        )
        z[code(m)] = h
    require(z, "empty")
    return z


def inner(H, Q, bad, ratio, c):
    r, q = map(ratio_table, ratio)
    # In this region t,x,y are positive, but the fourth variable may vanish.
    require(any(m < 64**3 for m in q), "denominator")
    n = add((-1, H[44]))
    positive(plus(H[102], n), "inner domination")
    require(mul(q, H[4]) == mul(r, n), "ratio")
    items = set()
    for i, j, k, m in bad:
        require(
            i == 44 and j == 4 and Q[i][k] == 2 and Q[j][k] == 0 and Q[j][m] == -1,
            "inner signs",
        )
        items.add((m, Q[i][m]))
    for j, w in items:
        positive(
            add((1, mul(r, add((2, H[j]), (w, n)))), (-1, mul(q, n))), "inner product"
        )
    c["ratio tests"] += len(items)


def verify(A, W, tables, forms, moves, w, ratio):
    g = old.census()[554][1]
    C, T0 = old.data(g)
    require(len(C) == 5, "cycles")
    scores = dict(old.prior.check9.read()[1])[554]
    U = [(1,) + old.winner(T0, z) for z in scores]
    rows, rays = cone.rays(U)
    for a in A:
        old.prior.vector(a, 29)
    require(len(A) == len(rays) and set(map(tuple, A)) == rays, "directions")
    K = old.coefficients(T0, C, S)
    require(all(not any(cone.reduce(v, rows)) for v in K.values()), "span")
    P = [{m: z for m, v in K.items() if (z := cone.dot(a, v))} for a in A]
    c = Counter(terms=len(K), rays=len(A))
    global_checks(P, W, c)
    outside(P, tables, c)
    require(len(forms) == 3, "forms")
    Q = [form(U, A, *row) for row in forms]
    for idx, (D, phi, L) in enumerate(zip(SETS, regions(), moves, strict=True)):
        E = old.pairs(A, U, D)
        H = substitute(P, phi, set(ALL) | {j for i, j in E})
        for j in ALL:
            if j not in D:
                positive(H[j], "active")
        q = Q[ORD[idx]]
        bad = list(validate_edges(H, E, q, D, L))
        c.update(
            shifts=len(L),
            edges=len(E),
            pairs=len(E) * (len(E) + 1) // 2,
            special=len(bad),
        )
        if idx == 0:
            small(P, H, q, bad, w)
        elif idx == 2:
            inner(H, q, bad, ratio, c)
        else:
            require(not bad, "automatic")
        print(idx, len(E), len(L), len(bad), flush=True)
    return c


if __name__ == "__main__":
    print(554, dict(sorted(verify(*read()).items())))
