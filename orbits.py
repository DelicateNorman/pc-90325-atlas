"""Check coverage without selecting representatives by skeleton automorphisms."""

from itertools import permutations, combinations, product
from cases import graphs, require, thin


def orbit(g):
    return {tuple(sorted((p[a], p[b]) for a, b in g)) for p in permutations(range(6))}


def valid(g):
    conn = [[i == j or (i, j) in g for j in range(6)] for i in range(6)]
    for k, i, j in product(range(6), repeat=3):
        if conn[i][k] and conn[k][j]:
            conn[i][j] = True
    return all(map(all, conn))


def check():
    seen = set()
    for g in graphs():
        h = orbit(g)
        require(
            len(g) == len(set(tuple(sorted(e)) for e in g)) == 10 and valid(g),
            "orientation",
        )
        require(h.isdisjoint(seen), "overlap")
        seen.update(h)
        if thin(g):
            a = [e for e in g if (thin(g) >> e[0]) & 1]
            require(
                len({x for e in a for x in e}) + len({x for x, y in a}) < len(a) + 2,
                "density",
            )
    skeletons = total = 0
    for S in combinations(combinations(range(6), 2), 10):
        if min(sum(v in e for e in S) for v in range(6)) < 3:
            continue
        skeletons += 1
        for g in product(*[(e, e[::-1]) for e in S]):
            if valid(g):
                seen.remove(tuple(sorted(g)))
                total += 1
    require(not seen, "missing")
    print(
        "labelled skeletons",
        skeletons,
        "strong orientations",
        total,
        "orbits",
        len(graphs()),
    )


if __name__ == "__main__":
    check()
