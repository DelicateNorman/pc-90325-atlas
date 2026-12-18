"""Mutations expected to fail with specific reasons."""

from collections import Counter
from copy import deepcopy
import checkr as r


def run():
    A, cells = r.read()
    g = r.old.census()[535][1]
    C, T = r.old.data(g)
    S = dict(r.old.prior.check9.read()[1])[535]
    U = [(1,) + r.old.winner(T, w) for w in S]
    rejected = Counter()

    def fail(reason, fn):
        try:
            fn()
        except ValueError as e:
            r.require(str(e) in reason.split("|"), str(e))
            rejected[str(e)] += 1
        else:
            raise ValueError("mutation escaped: " + reason)

    fail("rays", lambda: r.quadratic(U, A[:-1]))
    fail("rays", lambda: r.quadratic(U, A[1:] + [A[1]]))
    _, Q = r.quadratic(U, A)
    edges = r.old.pairs(A, U, r.D)
    for cell in cells:
        s, W, L, F, R = cell
        fail("chart cover", lambda: r.coverage(C, [cell]))
        K = r.old.coefficients(T, C, s)
        P = [{m: v for m, h in K.items() if (v := r.cone.dot(f, h))} for f in A]

        def bound(w, shifts):
            return r.old.bounds(P, Q, r.D, edges, s, w, shifts, Counter())

        fail("base list", lambda: bound(W[1:], L))
        fail("shift", lambda: bound(W, L + L[:1]))
        fail("mixed pair", lambda: bound(W, []))
        t = bound(W, L)

        def scales(f):
            return r.scales(s, g, C, P, f, edges, Counter())

        ratios = scales(F)
        fail("ratio key", lambda: scales(F + F))
        f = deepcopy(F)
        f[0][2] = 1
        fail("polynomial remainder|negative|negative coefficient", lambda: scales(f))
        f = deepcopy(F)
        f[0][-1] = []
        fail("negative coefficient", lambda: scales(f))

        def check(rows, vw=ratios):
            r.cross(edges, s, P, Q, t, vw, rows, Counter())

        fail("ratio pairing", lambda: check(R, {}))
        fail("cross order", lambda: check(R[1:]))
        fail("extra row", lambda: check(R + R[:1]))
        z = deepcopy(R)
        z[0][3] = 1 - z[0][3]
        fail("ratio pairing", lambda: check(z))
        z = deepcopy(R)
        w = next(p[-1] for p in z if p[2] == "r" and p[-1])
        w[0] = 0
        fail("square scale", lambda: check(z))
        z = deepcopy(R)
        w = next(p[-1] for p in z if p[2] == "r" and p[-1])
        w[1].clear()
        fail("polynomial remainder", lambda: check(z))
        if any(row[2] == "m" for row in z):
            z = deepcopy(R)
            row = next(row for row in z if row[2] == "m")
            row[3] = t[tuple(row[0])] + 1
            fail("reduced shifts", lambda: check(z))
            z = deepcopy(R)
            row = next(row for row in z if row[2] == "m" and row[-1])
            row[-1] = []
            fail("negative coefficient", lambda: check(z))
    print("rejected", rejected.total(), dict(sorted(rejected.items())))


if __name__ == "__main__":
    run()
