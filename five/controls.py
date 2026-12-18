"""Controls for the 557 proof, including a failed constant choice at tied flows."""

from collections import Counter
from copy import deepcopy
from itertools import permutations
from math import prod
import check5 as main
from check5 import old, require, cone


def run():
    A, ids, B, tables = main.read()
    g = old.census()[557][1]
    C, T = old.data(g)
    scores = dict(old.prior.check9.read()[1])[557]
    U = [(1,) + old.winner(T, w) for w in scores]
    rows, _ = cone.basis(U)
    counts = Counter()

    def reject(reason, fn):
        try:
            fn()
        except ValueError as exc:
            require(str(exc) == reason, str(exc))
            counts[reason] += 1
            return
        raise RuntimeError("accepted damaged certificate")

    def alter(w, indices, v):
        a = deepcopy(w)
        x = a
        for j in indices[:-1]:
            x = x[j]
        x[indices[-1]] = v
        return a

    H = [U[j] for j in ids]
    reject("basis", lambda: main.forms(U, A, ids[:1] + ids[:-1], B))
    for b in B:
        reject("identity", lambda: main.coeff(H, alter(b, [0, 0], b[0][0] + 1)))
    reject("symmetry", lambda: main.coeff(H, alter(B[0], [0, 1], B[0][0][1] + 1)))
    reject("integer vector", lambda: main.coeff(H, alter(B[0], [0, 0], 0.25)))
    forms = main.forms(U, A, ids, B)
    for k, (W, cells) in enumerate(tables):
        reject("base", lambda: main.base(A, T, C, rows, k, W[1:], Counter()))
        P = main.base(A, T, C, rows, k, W, Counter())
        allowed = main.POSSIBLE[k]
        adj = {i: [j for _, j in old.pairs(A, U, [i])] for i in allowed}
        for p, r in zip(main.chart(k), cells):
            D, F, sh = r
            if not D or len(F) != 1:
                continue

            def test(rec):
                main.run_cell(P, p, allowed, adj, forms, rec, Counter())

            reject("active list", lambda: test([[], [], []]))
            reject("edge count", lambda: test([D, F, sh[:-1]]))
            reject("form list", lambda: test([D, F * 2, sh]))
            reject("form list", lambda: test([D, [-1], sh]))
            reject("shift", lambda: test([D, F, alter(sh, [0, 1], 0)]))
            reject("shift inequality", lambda: test([D, F, alter(sh, [0, 0], 10**30)]))
            break
    # Probe the mixed and diagonal crossing inequalities separately in II.
    key = (0, 2, 4, 1, 3)
    D, F, R = cells[list(permutations(range(5))).index(key)]
    value = main.on_cell(P, main.ordered(key))
    edges = [(i, j) for i in D for j in adj[i]]
    for e in ((168, 18), (221, 30), (232, 30)):
        shift = R[edges.index(e)]

        def probe(selection):
            main.crossing(value, D, [e], forms(selection), [shift], Counter())

        probe(F)
        fail = "cross polynomial" if e == (168, 18) else "mixed polynomial"
        reject(fail, lambda: probe([6]))
        reject(fail, lambda: probe(F[::-1]))
    fixed(P, A, U, forms, cells, C)
    print("damaged inputs rejected", counts.total(), dict(sorted(counts.items())))


def fixed(P, A, U, forms, cells, C):
    # Natural cycle order in chart II: 0,1,2,3,5.
    x = (1, 512, 3, 3072, 3)
    rates = [sum(v for v, j in zip(x, [0, 1, 2, 3, 5]) if i in C[j]) for i in range(12)]
    require(min(rates) > 0, "flow")

    def val(i):
        return sum(a * prod(x[t] for t in m) for m, a in P[i].items())

    N, p = -val(168), val(18)
    require(N > p > 0 and (168, 18) in old.pairs(A, U, [168]), "witness")
    trial = forms([6])
    require(
        [trial(i, j)[0] for i, j in ((168, 168), (168, 18), (18, 18))] == [4, -2, 0],
        "constant trial",
    )
    print("constant trial pairing", 4 * p * (p - N))
    for key in ((0, 2, 4, 1, 3), (0, 4, 2, 1, 3)):
        gaps = [0] * 5
        last = 0
        for j in key:
            gaps[j], last = x[j] - last, x[j]
        require(min(gaps) == 0, "tie")
        _, F, _ = cells[list(permutations(range(5))).index(key)]
        q = forms(F)

        def pair(i, j):
            return sum(x * y for x, y in zip(q(i, j), gaps, strict=True))

        z = p * p * pair(168, 168) + 2 * p * N * pair(168, 18) + N * N * pair(18, 18)
        require(z > 0, "corrected pairing")
        print("at tie", key, z)


if __name__ == "__main__":
    run()
