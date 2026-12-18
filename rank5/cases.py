"""Generate the rank five census independently of all witnesses."""

from functools import lru_cache
from itertools import combinations, permutations, product


def entire(n, g):
    for d in [0, 1]:
        S = {0}
        for _ in range(n - 1):
            S |= {e[d] for e in g if e[1 - d] in S}
        if len(S) < n:
            return False
    return True


def skeletons(n):
    d = 11 - n

    def extend(i, A, k):
        if i == n:
            yield A
            return
        for S in combinations([j for j in range(i + 1, n) if k[j]], k[i]):
            q = k[:]
            for j in S:
                q[j] -= 1
            yield from extend(i + 1, A + tuple((i, j) for j in S), q)

    seen = set()
    Ps = [
        (0,) + x + y
        for x in permutations(range(1, d + 1))
        for y in permutations(range(d + 1, n))
    ]
    for A in extend(
        1, tuple((0, j) for j in range(1, d + 1)), [0] + [2] * d + [3] * (n - 1 - d)
    ):
        if A in seen:
            continue
        for p in Ps if n == 7 else permutations(range(n)):
            seen.add(tuple(sorted(tuple(sorted((p[a], p[b]))) for a, b in A)))
        if not entire(n, tuple(A) + tuple((b, a) for a, b in A)):
            continue
        sym = []
        for p in Ps if n == 7 else permutations(range(n)):
            if all((p[a], p[b]) in A or (p[b], p[a]) in A for a, b in A):
                sym.append(p)
        yield A, sym


def graphs(n):
    for A, sym in skeletons(n):
        seen = set()
        for g in product(*[(e, e[::-1]) for e in A]):
            if not entire(n, g):
                continue
            g = tuple(sorted(g))
            if g in seen:
                continue
            for p in sym:
                seen.add(tuple(sorted((p[a], p[b]) for a, b in g)))
            yield A, g


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def enc(g):
    return " ".join(f"{a}{b}" for a, b in g)


def rankbad(n, g):
    for a in range(1, 1 << n):
        H = [(u, v) for u, v in g if (a >> u) & 1]
        if len(H) > a.bit_count() + len({x for e in H for x in e}) - 2:
            return a
    return 0


@lru_cache(None)
def census():
    G = []
    for n, w, count in [(7, 4, 366), (8, 5, 192)]:
        H = list(graphs(n))
        require(len({s for s, g in H}) == w and len(H) == count, "orbits")
        G.extend((n, g) for _, g in H)
    return G
