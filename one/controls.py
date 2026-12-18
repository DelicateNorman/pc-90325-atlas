"""Reject numerical, combinatorial and algebraic damage in the new files."""

from collections import Counter
from copy import deepcopy
import check1 as m
from check1 import old, require


def change(a, keys, v):
    b = deepcopy(a)
    x = b
    for i in keys[:-1]:
        x = x[i]
    x[keys[-1]] = v
    return b


def run():
    A, W, tables, F, L, w, ratio = m.read()
    g = old.census()[554][1]
    C, T = old.data(g)
    scores = dict(old.prior.check9.read()[1])[554]
    U = [(1,) + old.winner(T, s) for s in scores]
    K = old.coefficients(T, C, list(range(5)))
    P = [{j: t for j, v in K.items() if (t := m.cone.dot(a, v))} for a in A]
    reasons = Counter()

    def reject(reason, fn):
        try:
            fn()
        except ValueError as err:
            require(reason == str(err), str(err))
            reasons[reason] += 1
            return
        raise RuntimeError("escaped: " + reason)

    for ids, B in F:
        reject("form indices", lambda: m.form(U, A, ids[:-1], B))
        reject("independence", lambda: m.form(U, A, ids[:-1] + ids[:1], B))
        reject("symmetry", lambda: m.form(U, A, ids, change(B, [0, 1], 10000)))
        reject("integer vector", lambda: m.form(U, A, ids, change(B, [0, 0], 1.5)))
        reject("vanishing", lambda: m.form(U, A, ids, change(B, [0, 0], B[0][0] + 1)))

    def basic(j, base=W):
        z = P.copy()
        if j is not None:
            z[j] = {}
        return m.global_checks(z, base, Counter())

    reject("base", lambda: basic(None, W[1:]))
    reject("P44", lambda: basic(44))
    bad = P.copy()
    bad[153] = {(): 1}
    reject("division", lambda: m.global_checks(bad, W, Counter()))
    reject(
        "leading",
        lambda: m.global_checks(
            P[:153]
            + [
                {
                    (1, 1, 1): -1,
                    (0, 1, 1): -1,
                    (1, 1, 2): -1,
                    (1, 1, 3): -1,
                    (1, 1, 4): -1,
                }
            ]
            + P[154:],
            W,
            Counter(),
        ),
    )
    a, _, cc, d, e = m.variables()
    B = m.add((1, m.mul(a, a, cc, cc, d)), (-1, m.mul(a, e, cc, cc, d)))
    reject("discriminant", lambda: m.bound153({}, B, {}))

    def outer(data):
        m.outside(P, data, Counter())

    reject("remainder", lambda: outer(change(tables, [0, 1], [])))
    reject("AM-GM", lambda: outer(change(tables, [1, 2, 0, 2], 0)))
    reject("exponent", lambda: outer(change(tables, [0, 1, 0, 0, 1], 64)))
    reject("budget", lambda: outer(change(tables, [1, 2, 0, 3], 10**100)))
    for i, D in enumerate(m.SETS):
        E = old.pairs(A, U, D)
        # Only the first shift is needed for these malformed prefixes.
        H = m.substitute(P, m.regions()[i], set(D) | {L[i][0][1]})
        Q = m.form(U, A, *F[m.ORD[i]])

        def edge(z):
            return list(m.validate_edges(H, E, Q, D, z))

        reject("shift", lambda: edge(change(L[i][:1], [0, 2], 0)))
        reject("shift", lambda: edge(L[i][:1] * 2))
        reject("shift", lambda: edge(change(L[i][:1], [0, 3], -1)))
        if i == 0:
            H = m.substitute(P, m.regions()[i], set(D) | {j for p, j in E})
            r = edge(L[i])
            reject("small list", lambda: m.small(P, H, Q, [], w))
            reject("remainder", lambda: m.small(P, H, Q, r, []))
            reject("AM-GM", lambda: m.small(P, H, Q, r, change(w, [0, 3], 0)))
        if i == 2:
            H = m.substitute(P, m.regions()[i], {44, 102, 4})

            def inn(data):
                m.inner(H, Q, [], data, Counter())

            reject("ratio", lambda: inn([ratio[0][1:], ratio[1]]))
            reject("ratio data", lambda: inn(change(ratio, [1, 1, 1], -1)))
            reject("ratio data", lambda: inn([ratio[0] + ratio[0][:1], ratio[1]]))
            reject("empty", lambda: inn([[], ratio[1]]))
            reject("denominator", lambda: inn([ratio[0], [[[0, 0, 0, 1], 1]]]))
    print("rejected", reasons.total(), dict(sorted(reasons.items())))


if __name__ == "__main__":
    run()
