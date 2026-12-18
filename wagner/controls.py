"""Check the residual skeleton independently and exercise rejection paths."""

from copy import deepcopy
from itertools import product, permutations
from collections import Counter
import checkw as main
from checkw import require


def count_orbits(G):
    # Work with an octagon numbered consecutively, testing every cut.
    sides = [(j, (j + 1) % 8) for j in range(8)] + [(j, j + 4) for j in range(4)]
    H = set(map(frozenset, sides))

    def image(p):
        return {frozenset((p[a], p[b])) for a, b in sides}

    automorphisms = [p for p in permutations(range(8)) if image(p) == H]

    def canonical(g):
        return min(tuple(sorted((p[a], p[b]) for a, b in g)) for p in automorphisms)

    strong = Counter()
    for mask in product((False, True), repeat=12):
        edges = [e[::-1] if v else e for e, v in zip(sides, mask)]
        if all(
            any((s >> a) & 1 and not (s >> b) & 1 for a, b in edges)
            for s in range(1, 255)
        ):
            strong[canonical(edges)] += 1
    R = main.RIM
    W = image(R)
    ids = {
        i: canonical([(R.index(x), R.index(y)) for x, y in g])
        for i, (n, g) in enumerate(G)
        if n == 8 and set(map(frozenset, g)) == W
    }
    require(
        set(ids.values()) == set(strong) and len(ids) == len(strong),
        "orientation orbits",
    )
    require(set(main.TESTS) <= set(ids), "missing test")
    print(
        "symmetries",
        len(automorphisms),
        "strong",
        sum(strong.values()),
        "classes",
        len(ids),
        "test orbit sizes",
        [strong[ids[i]] for i in main.TESTS],
    )


def controls(G):
    count = 0

    def reject(why, fn):
        nonlocal count
        try:
            fn()
        except ValueError as e:
            require(why in str(e), str(e))
            count += 1
            return
        raise RuntimeError(why)

    scores = dict(main.check9.read()[1])
    for i, q, f, gap, cells in main.read():
        g = G[i][1]
        C, T = main.data(g)
        V = [main.winner(T, w) for w in scores[i]]
        reject("positive rates", lambda: main.separate(g, T, V, [0] + q[1:], f, gap))
        reject(
            "common-law gap", lambda: main.separate(g, T, V, q, f, [gap[0] - 1, gap[1]])
        )
        reject(
            "exposure inequality", lambda: main.separate(g, T, V, q, [-1] + f[1:], gap)
        )
        for s, extra, A, tab in cells:
            K = main.coefficients(T, C, s)
            for u, w in extra:
                bad = deepcopy(w)
                bad[0][-1] += 1
                reject("identity", lambda: main.lift(u, bad, V))
                reject("mass", lambda: main.lift([0] + u[1:], w, V))
                reject("empty", lambda: main.lift(u, [], V))
            reject("missing square", lambda: main.scalar(K, A, tab[1:], s, Counter()))
            bad = deepcopy(tab)
            bad[0][1][1].clear()
            reject("polynomial remainder", lambda: main.scalar(K, A, bad, s, Counter()))
            if i == 286:
                reject(
                    "dual list",
                    lambda: main.cell(K, V, extra, A[:-1], tab, s, Counter()),
                )
                reject("dual list", lambda: main.cell(K, V, [], A, tab, s, Counter()))
        if len(cells) > 1:
            require(not main.covers(C, [cells[0][0]]), "missing chart")
            count += 1
    print("negative controls", count)


if __name__ == "__main__":
    G = main.census()
    count_orbits(G)
    controls(G)
