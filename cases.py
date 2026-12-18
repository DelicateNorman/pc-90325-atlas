"""Six-vertex census. Index convention: Titov #3137, checks.txt."""

from itertools import combinations, permutations, product
from collections import Counter
from functools import lru_cache

N = 6
V = range(N)


def require(ok, why):
    if not ok:
        raise ValueError(why)


def strong(g):
    for mode in [False, True]:
        reached = {0}
        for _ in range(N - 1):
            reached |= {e[mode] for e in g if e[not mode] in reached}
        if len(reached) < N:
            return False
    return True


def enc(g):
    return " ".join(f"{a}{b}" for a, b in g)


def census():
    # Complement has maximum degree two: a path plus possibly a cycle.
    pairs = list(combinations(V, 2))
    for size in [6, 1, 2, 3]:
        remove = {(i, i + 1) for i in range(5) if i != size - 1}
        if size != 6:
            remove.add((size, 5))
        edges = [e for e in pairs if e not in remove]
        require(len(edges) == 10, "skeleton")
        perms = [
            p
            for p in permutations(V)
            if all(tuple(sorted((p[a], p[b]))) in remove for a, b in remove)
        ]
        visited = set()
        for flags in product([0, 1], repeat=10):
            if flags in visited:
                continue
            g = tuple(
                sorted((b, a) if u else (a, b) for (a, b), u in zip(edges, flags))
            )
            for p in perms:
                h = {(p[a], p[b]) for a, b in g}
                visited.add(tuple(int((b, a) in h) for a, b in edges))
            if strong(g):
                yield size, g


def thin(g):
    # Strict failure of the arc-set bound; NOT a certificate for each drive on this graph.
    for mask in range(1, 64):
        edges = [(a, b) for a, b in g if (mask >> a) & 1]
        ends = {v for e in edges for v in e}
        if len(edges) > len(ends) + mask.bit_count() - 2:
            return mask
    return 0


@lru_cache(None)
def graphs():
    items = list(census())
    require(
        Counter(a for a, _ in items) == {6: 129, 1: 24, 2: 19, 3: 28}, "orbit counts"
    )
    return tuple(g for _, g in items)
