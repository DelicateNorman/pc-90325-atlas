"""Mutation tests and witnesses against using the wrong quadratic."""

from collections import Counter
from copy import deepcopy
from math import prod
import checks as s
from checks import old, require


def controls():
    A, first, second, table, q, sq = s.read()
    g = old.census()[548][1]
    C, T = old.data(g)
    scores = dict(old.prior.check9.read()[1])[548]
    U = [(1,) + old.winner(T, w) for w in scores]
    rejected = Counter()

    def fail(reason, fn):
        try:
            fn()
        except ValueError as exc:
            require(reason == str(exc), str(exc))
            rejected[reason] += 1
            return
        raise RuntimeError("accepted damage: " + reason)

    def alter(a, key, v):
        b = deepcopy(a)
        p = b
        for i in key[:-1]:
            p = p[i]
        p[key[-1]] = v
        return b

    for k, cell in enumerate([first, second]):
        ids, B, W, L, R = cell

        def form(b):
            return s.form(U, A, ids, b)

        fail("integer vector", lambda: form(alter(B, [0, 0], 1.5)))
        fail("rank-one identity", lambda: form(alter(B, [0, 0], B[0][0] + 1)))
        fail("symmetry", lambda: form(alter(B, [0, 1], B[0][1] - 1)))
        fail("basis ids", lambda: s.form(U, A, ids[1:], B))
        Q = form(B)
        K = old.coefficients(T, C, s.CELLS[k])
        P = [{m: x for m, v in K.items() if (x := s.cone.dot(a, v))} for a in A]
        D = s.ACTIVE[k]
        E = old.pairs(A, U, D)

        def base(w, sh):
            return old.bounds(P, Q, D, E, s.CELLS[k], w, sh, Counter())

        fail("base list", lambda: base(W[1:], L))
        fail("shift", lambda: base(W, L + L[:1]))
        fail("mixed pair", lambda: base(W, []))
        r = base(W, L)
        skip = [] if k else s.SPECIAL

        def cross(rows):
            s.crossings(P, Q, E, r, s.CELLS[k], rows, skip, Counter())

        fail("pair table", lambda: cross(R[1:]))
        fail("coverage", lambda: cross(R + R[:1]))
        fail("product parameters", lambda: cross(alter(R, [0, 3], -1)))
        fail("product parameters", lambda: cross(alter(R, [0, 2], 7)))
        if k:
            continue
        F = s.form(U, A, *second[:2])
        z = P.copy()
        z[30] = {}
        fail("P30", lambda: s.factor(z))

        def low(a, b):
            s.low(P, F, a, b)

        fail("factor", lambda: low(q[1:], sq))
        fail("quotient", lambda: low(q + q[:1], sq))
        fail("scale", lambda: low(q, [0, sq[1]]))
        fail("low remainder", lambda: low(q, [sq[0], []]))
        fail("square weight", lambda: low(q, alter(sq, [1, 0, 0], -1)))
        fail("variable", lambda: low(q, alter(sq, [1, 0, 1], [4])))
        fail("degree", lambda: low(q, alter(sq, [1, 0, 1], [0] * 64)))
        bad = next(z for z in table if z[2])
        j, m, w = bad
        t = s.substitution(P, [30, j, m], s.plus(s.mul(s.W0, s.Y1), s.V))
        h = s.evaluation(Q, t, j, m)
        fail("remainder", lambda: s.amgm(h, w[1:]))
        fail("AM-GM", lambda: s.amgm(h, alter(w, [0, 2], 0)))
        fail("exponent", lambda: s.amgm(h, alter(w, [0, 1, 0], 64)))
        fail("budget", lambda: s.amgm(h, alter(w, [0, 2], 10**100)))

        def witness(weights, j, m, wrong, right):
            require((30, j) in E and (30, m) in E, "edge")
            require(
                all(
                    any(weights[h] > 0 and i in C[h] for h in range(6))
                    for i in range(12)
                ),
                "flow",
            )

            def val(i):
                return sum(y * prod(weights[b] for b in a) for a, y in P[i].items())

            u, v, n = val(j), val(m), -val(30)
            require(n > 0 and min(u, v) >= 0, "crossing")

            def pol(B):
                return (
                    B[30][30] * u * v
                    + (B[30][m] * u + B[j][30] * v) * n
                    + B[j][m] * n * n
                )

            require(pol(wrong) < 0 <= pol(right), "wrong rule")

        witness([4, 1, 136, 34, 0, 1], 4, 47, F, Q)
        t = 8192
        x = t * t // 8
        small = [
            x * (1 + t) * (1 + x),
            t * t * x,
            2 * (1 + t) ** 2 * (1 + x),
            0,
            0,
            t * x,
        ]
        for m in [68, 114]:
            witness(small, 25, m, Q, F)
    print(
        "wrong choices exposed",
        3,
        "mutations rejected",
        rejected.total(),
        dict(sorted(rejected.items())),
    )


if __name__ == "__main__":
    controls()
