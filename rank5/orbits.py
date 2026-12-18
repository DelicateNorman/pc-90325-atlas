"""Independent checks on both the skeleton list and the orientation orbits."""

from cases import census, require
from itertools import permutations, combinations, product
from collections import defaultdict
from functools import lru_cache


@lru_cache(None)
def count(deg):
    if not deg:
        return 1
    if deg[0] == 0:
        return 1
    total = 0
    for s in combinations([j for j, d in enumerate(deg) if j and d > 0], deg[0]):
        nxt = [d - int(j in s) for j, d in enumerate(deg) if j]
        total += count(tuple(sorted(nxt, reverse=True)))
    return total


def check(n):
    reps = defaultdict(list)
    for k, g in census():
        if k != n:
            continue
        h = tuple(sorted(tuple(sorted(e)) for e in g))
        require(
            len(h) == len(set(h)) == n + 4 and all(0 <= a < b < n for a, b in h),
            "simple",
        )
        require(min(sum(x in e for e in h) for x in range(n)) >= 3, "degree")
        reps[h].append(g)
    deg = tuple([4] * (8 - n) + [3] * (2 * n - 8))
    # The only disconnected case is two K4s at n=8.
    total = (7 if n == 7 else 1) * count(deg) - (35 if n == 8 else 0)
    known = set()
    directed = 0
    for h, L in reps.items():
        orbit = set()
        auto = []
        for p in permutations(range(n)):
            r = tuple(sorted(tuple(sorted((p[a], p[b]))) for a, b in h))
            orbit.add(r)
            if r == h:
                auto.append(p)
        require(known.isdisjoint(orbit), "isomorphic skeleton")
        known.update(orbit)
        directions = set()
        for g in L:
            D = {tuple(sorted((p[a], p[b]) for a, b in g)) for p in auto}
            require(directions.isdisjoint(D), "isomorphic digraph")
            directions.update(D)
        directed += len(directions) * len(orbit)
        valid = set()
        for g in product(*[(e, e[::-1]) for e in h]):
            # Every proper nonempty cut has an exit.
            if all(
                any((s >> u) & 1 and not (s >> v) & 1 for u, v in g)
                for s in range(1, (1 << n) - 1)
            ):
                valid.add(tuple(sorted(g)))
        require(valid == directions, "directed coverage")
    require(len(known) == total, "skeleton coverage")
    print(
        n,
        "connected labelled skeletons",
        total,
        "strong orientations",
        directed,
        "types",
        sum(map(len, reps.values())),
    )


if __name__ == "__main__":
    for n in [7, 8]:
        check(n)
