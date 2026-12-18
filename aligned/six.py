"""Determine all rates on the six-state obstruction. Standard library only."""

from collections import Counter
from itertools import combinations, permutations, product
from fractions import Fraction as F
from pathlib import Path
from math import prod
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "rank5"))
import cone  # noqa: E402
from cases import require  # noqa: E402

ARCS = "03 04 15 24 31 32 41 50 52".split()
CYCLES = ["03150", "04150", "15241", "0324150"]


def group(r):
    for w in combinations(range(9), 5):
        f = {ARCS[i][0]: ARCS[i][1] for i in w}
        if len(f) != 5 or r in f:
            continue
        S = {r}
        for _ in range(5):
            S.update([a for a, b in f.items() if b in S])
        if len(S) == 6:
            yield w


def vec(X):
    return (1,) + tuple(int(i in t) for t in X for i in range(9))


def total(X):
    return tuple(sum(i in t for t in X) for i in range(9))


def score(V, w):
    return sum(int(e in V) * a for e, a in zip([1, 5, 8], w))


def lifts(G):
    cnt = Counter(total(X) for X in product(*G))
    U = {vec(X) for X in product(*G) if cnt[total(X)] == 1}
    W = set()
    for signs in product([-1, 1], repeat=3):
        for mag in permutations([1, 2, 4]):
            w = [x * y for x, y in zip(signs, mag)]
            values = [[score(t, w) for t in R] for R in G]
            require(all(r.count(max(r)) == 1 for r in values), "exposure")
            W.add(vec([L[r.index(max(r))] for L, r in zip(G, values)]))
    require(U == W, "all unique")
    print(
        "families", sum(cnt.values()), "totals", len(cnt), "unique and exposed", len(W)
    )
    return sorted(W)


def obstruction():
    f = [1] + [0] * 54
    for r, e, s in [
        (1, "04", -1),
        (2, "04", 1),
        (2, "52", -1),
        (0, "52", 1),
        (4, "32", -1),
        (0, "32", 1),
    ]:
        f[1 + r * 9 + ARCS.index(e)] += s
    return f


def coefficients(G):
    K = {}
    for r, R in enumerate(G):
        for t in R:
            for w in product(
                *[[i for i, c in enumerate(CYCLES) if ARCS[e] in c] for e in t]
            ):
                U = K.setdefault(tuple(sorted(w)), [[0] * 10 for _ in G])
                U[r][0] += 1
                for e in t:
                    U[r][1 + e] += 1
    A = {}
    for m, U in K.items():
        require(len(set(r[0] for r in U)) == 1, "partition")
        A[m] = [U[0][0]] + [x for row in U for x in row[1:]]
    return A


def cubic():
    # (a+d)(ab+d^2) + bd^2 - c[ab - d(a+d)]
    A = Counter()
    for k in range(4):
        for t in (0, 3):
            for p, q in ((0, 1), (3, 3), (2, 3)):
                A[tuple(sorted((k, 3, t, p, q)))] += 1
        A[tuple(sorted((k, 3, 1, 3, 3)))] += 1
        A[tuple(sorted((k, 3, 0, 1, 2)))] -= 1
    return {m: w for m, w in A.items() if w}


def run():
    G = [list(group(r)) for r in "012345"]
    U = lifts(G)
    A = coefficients(G)
    basis, H = cone.rays(U)
    require(all(not any(cone.reduce(v, basis)) for v in A.values()), "span")
    f = obstruction()

    def slack(x):
        return tuple(cone.dot(x, t) for t in U)

    require(min(slack(f)) == 0 and max(slack(f)) == 1, "obstruction")
    exceptional = []
    for h in H:
        if any(cone.dot(h, v) < 0 for v in A.values()):
            exceptional.append(h)
    require(
        len(exceptional) == 1 and cone.primitive(slack(exceptional[0])) == slack(f),
        "one test",
    )
    require(
        {m: cone.dot(f, v) for m, v in A.items() if cone.dot(f, v)} == cubic(),
        "identity",
    )
    print(
        "dimension",
        len(basis),
        "rays",
        len(H),
        "terms",
        len(A),
        "on unique",
        dict(Counter(slack(f))),
    )
    W = (1, 8, 8, 1)
    x = [sum(prod(W[i] for i in m) * v[k] for m, v in A.items()) for k in range(55)]
    require(F(cone.dot(f, x), x[0]) == F(-11, 1530), "example")
    print("example", cone.dot(f, x), x[0])


if __name__ == "__main__":
    run()
