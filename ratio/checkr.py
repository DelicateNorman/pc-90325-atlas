"""Crossing bounds for 535, using ratios of positive arc flows."""

from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path
import json
import lzma
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "minor"))
import checkm as old  # noqa: E402
from checkm import add, mul, require, cone, zero_check  # noqa: E402
from trees import covers  # noqa: E402
from charts import block  # noqa: E402

D = [35, 52, 168]
ENTRIES = (17, 24, 20, 21)


def read():
    return json.loads(lzma.decompress((ROOT / "535.json.xz").read_bytes()))


def quadratic(U, A):
    rows, f = cone.rays(U)
    for v in A:
        old.prior.vector(v, 29)
    require(set(map(tuple, A)) == f and len(f) == len(A), "rays")
    for j in ENTRIES:
        require(
            not any(cone.reduce([int(i == j) for i in range(29)], rows)),
            "minor coordinate",
        )
    Q = [
        [a[20] * b[21] + b[20] * a[21] - a[17] * b[24] - b[17] * a[24] for b in A]
        for a in A
    ]
    return rows, Q


def rates(s, g, C):
    return [{(j,): 1 for j in s if g.index(arc) in C[j]} for arc in [(1, 5), (6, 5)]]


def scales(s, g, C, P, table, edges, c):
    a, M = rates(s, g, C)
    require(a and M, "empty flow")
    result = {}
    for i, j, order, w in table:
        require(
            type(order) is int
            and order in (0, 1)
            and (i, j) in edges
            and (i, j) not in result,
            "ratio key",
        )
        x, y = (a, M) if order == 0 else (M, a)
        zero_check(add((1, mul(x, P[j])), (1, mul(y, P[i]))), s, w, c)
        result[i, j] = (x, y)
    return result


def ratio(Q, P, s, vw, a, b, w, c):
    i, j = a
    k, m = b
    require(a in vw and Q[j][k] == 0 and Q[j][m] == -1, "ratio pairing")
    x, y = vw[a]
    z = add(
        (Q[i][k], mul(y, P[m])), (1, mul(x, P[k])), (-min(0, Q[i][m]), mul(y, P[k]))
    )
    zero_check(z, s, w, c)
    c["ratio tests"] += 1


def cross(E, s, P, Q, t, vw, R, c):
    rows = iter(R)
    for a, b in combinations_with_replacement(E, 2):
        i, j = a
        k, m = b
        B = Q[i][k]

        def val(u, v):
            return u * v * B + u * Q[i][m] + v * Q[j][k] + Q[j][m]

        c["pairs"] += 1
        if val(t[a], t[b]) >= 0:
            continue
        row = next(rows, None)
        require(row and row[:2] == [list(a), list(b)], "cross order")
        if row[2] == "r":
            swap, w = row[3:]
            require(type(swap) is int and swap in (0, 1), "direction")
            left, right = (b, a) if swap else (a, b)
            ratio(Q, P, s, vw, left, right, w, c)
        else:
            u, v, w = row[3:]
            require(
                row[2] == "m"
                and type(u) is type(v) is int
                and 0 <= u <= t[a]
                and 0 <= v <= t[b]
                and (a != b or u == v),
                "reduced shifts",
            )
            require(
                Q[i][m] + v * B >= 0 and Q[j][k] + u * B >= 0 and val(u, v) < 0,
                "mixed signs",
            )
            f = old.goal(P, (a, b), {a: u, b: v}, B, 0, 0, -val(u, v), 1, [], s)
            zero_check(f, s, w, c)
            c["product tests"] += 1
    require(next(rows, None) is None, "extra row")


def coverage(C, cells):
    require(covers(C, [r[0] for r in cells]), "chart cover")


def graph(A, cells):
    g = old.census()[535][1]
    C, T = old.data(g)
    scores = dict(old.prior.check9.read()[1])[535]
    U = [(1,) + old.winner(T, w) for w in scores]
    rows, Q = quadratic(U, A)
    E = old.pairs(A, U, D)
    coverage(C, cells)
    c = Counter(rays=len(A), edges=len(E))
    for s, W, L, F, R in cells:
        block(s, range(len(C)))
        K = old.coefficients(T, C, s)
        require(all(not any(cone.reduce(v, rows)) for v in K.values()), "span")
        P = [{m: z for m, v in K.items() if (z := cone.dot(f, v))} for f in A]
        t = old.bounds(P, Q, D, E, s, W, L, c)
        vw = scales(s, g, C, P, F, E, c)
        cross(E, s, P, Q, t, vw, R, c)
        c["terms"] += len(K)
    return c


if __name__ == "__main__":
    print(535, dict(sorted(graph(*read()).items())))
