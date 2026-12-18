"""Independent checks on the 535 cone and crossing inequalities."""

from collections import Counter
from itertools import combinations_with_replacement

import checkr
from checkr import require
import audit
from auditm import inner, rank, facets, test, vec, multiply, lower, combine


def det(z):
    # rows 5, 6; last column first
    a, b = z[17:21], z[21:25]
    return a[-1] * b[0] - b[-1] * a[0]


def pair(a, b):
    return det([x + y for x, y in zip(a, b)]) - det(a) - det(b)


def shift(A, key, u):
    i, j = key
    return [y + u * x for x, y in zip(A[i], A[j])]


def times(p, flow):
    out = Counter()
    for m, w in p.items():
        for k in flow:
            out[tuple(sorted((*m, k)))] += w
    return out


def check_cell(A, U, g, edges, cell, c):
    s, W, L, F, R = cell
    (H,) = audit.compare(g, s, [], c)
    require(rank(U) == rank(U + list(H.values())), "span")
    P = [{m: inner(f, v) for m, v in H.items()} for f in A]
    active = (35, 52, 168)
    for i, p in enumerate(P):
        if i not in active:
            audit.square(p, dict(W).get(i, []), s, c)
    shifts = dict.fromkeys(edges, 0)
    for i, j, t, w in L:
        shifts[i, j] = t
        audit.square({m: P[j][m] + t * P[i][m] for m in H}, w, s, c)
    M = {a: shift(A, a, t) for a, t in shifts.items()}
    for i in active:
        require(all(pair(A[i], A[k]) > 0 for k in active), "strict")
        require(all(pair(A[i], h) >= 0 for h in M.values()), "mixed")
    scales = {}
    for i, j, b, w in F:
        require((i, j, b) in ((35, 33, 0), (52, 29, 1), (168, 29, 1)), "scale")
        x, y = [0], sorted(set(s) & {3, 4, 5})
        if b:
            x, y = y, x
        z = times(P[j], x)
        z.update(times(P[i], y))
        audit.square(z, w, s, c)
        scales[i, j] = x, y
    records = {(tuple(a), tuple(b)): z for a, b, *z in R}
    require(len(records) == len(R), "unique keys")
    V = list(map(vec, P))
    for a, b in combinations_with_replacement(edges, 2):
        c["pairs"] += 1
        if pair(M[a], M[b]) >= 0:
            continue
        mode, *params, w = records.pop((a, b))
        if mode == "r":
            (swap,) = params
            (i, j), (k, m) = (b, a) if swap else (a, b)
            x, y = scales[i, j]
            require(pair(A[j], A[k]) == 0 and pair(A[j], A[m]) == -1, "signs")
            t = pair(A[i], A[k])
            d = pair(A[i], A[m])
            z = times(P[k], x)
            z.update({h: t * v for h, v in times(P[m], y).items()})
            if d < 0:
                z.update({h: -d * v for h, v in times(P[k], y).items()})
            audit.square(z, w, s, c)
            c["ratios"] += 1
        else:
            require(mode == "m", "product tag")
            u, v = params
            require(0 <= u <= shifts[a] and 0 <= v <= shifts[b], "weakening")
            i, j = a
            k, m = b
            J, K = shift(A, a, u), shift(A, b, v)
            h = pair(J, K)
            require(h < 0 and min(pair(J, A[k]), pair(A[i], K)) >= 0, "product signs")
            z = multiply(combine((1, V[j]), (u, V[i])), combine((1, V[m]), (v, V[k])))
            test(
                combine((pair(A[i], A[k]), z), (h, multiply(lower(V[i]), lower(V[k])))),
                w,
            )
            c["products"] += 1
    require(not records, "unused record")


def run():
    c = Counter()
    g = checkr.old.census()[535][1]
    A, cells = checkr.read()
    scores = dict(checkr.old.prior.check9.read()[1])[535]
    U = [[1] + v for v in audit.exposed(g, scores, c)]
    edges = facets(U, A, [35, 52, 168], (17, 24, 20, 21), c)
    C, _ = checkr.old.data(g)
    require(Counter(C[2] + C[4]) == Counter(C[1] + C[5]), "cycle relation")
    require([row[0] for row in cells] == [[0, 1, 2, 3, 5], [0, 1, 3, 4, 5]], "cells")
    print("dimension", rank(U), "scores", len(U), "edges", len(edges), flush=True)
    for cell in cells:
        check_cell(A, U, g, edges, cell, c)
    print(dict(sorted(c.items())))


if __name__ == "__main__":
    run()
