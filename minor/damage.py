"""Negative controls on the new certificates and witness tables."""

from collections import Counter
from copy import deepcopy
from checkm import (
    bounds,
    census,
    coefficients,
    data,
    form,
    pairs,
    prior,
    product_tests,
    read,
    require,
    winner,
)
import common


def controls():
    count = 0

    def reject(key, fn):
        nonlocal count
        try:
            fn()
        except ValueError as exc:
            require(key in str(exc), str(exc))
            count += 1
            return
        raise RuntimeError("accepted damage: " + key)

    G = census()
    records, scores, rates = common.load()
    for i, A, D, base, shifts, table in read():
        C, T = data(G[i][1])
        s = list(range(5))
        U = [(1,) + winner(T, w) for w in scores[i]]
        _, Q = form(i, A, U)
        if i == 533:
            reject("rays", lambda: form(i, A[:-1], U))
        K = coefficients(T, C, s)
        P = [{m: z for m, x in K.items() if (z := prior.cone.dot(a, x))} for a in A]
        edges = pairs(A, U, D)

        def verify(W, B, J=D):
            return bounds(P, Q, J, edges, s, W, B, Counter())

        reject("active", lambda: verify(base, shifts, D + D))
        reject("base list", lambda: verify(base[1:], shifts))
        reject("shift", lambda: verify(base, shifts + shifts[:1]))
        reject("shift", lambda: verify(base, [shifts[0][:2] + [-1, []]]))
        reject("strict pairs", lambda: verify(base, shifts, list(range(len(A)))))
        t = verify(base, shifts)

        def test(L):
            product_tests(P, Q, edges, t, s, L, Counter())

        reject("cross order", lambda: test(table[1:]))
        reject("extra pair", lambda: test(table + table[:1]))
        L = deepcopy(table)
        L[0][2] = 0
        reject("envelope", lambda: test(L))
        if i == 533:
            L = deepcopy(table)
            last = next(z for z in L if z[2] == 6)
            last[3] = []
            reject("upper bound", lambda: test(L))
            L = deepcopy(table)
            next(z for z in L if z[2] == 6)[-1][1].clear()
            reject("polynomial remainder", lambda: test(L))
    for i, q, f, gap in rates:
        g = G[i][1]
        _, T = data(g)
        V = [winner(T, w) for w in scores[i]]
        reject("common-law gap", lambda: prior.separate(g, T, V, q, f, [0, 1]))
    p = deepcopy(records[538])
    p[4][0][2][0][0][0] = [[0, 1, 2]]
    reject("only linear", lambda: common.positive(p))
    print("negative controls rejected", count)


if __name__ == "__main__":
    controls()
