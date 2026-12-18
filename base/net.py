"""Enumerate the reduced graphs and coefficients of balanced tree sums."""

from itertools import combinations, permutations, product
from collections import Counter, defaultdict


def connected(n, g):
    for r in range(n):
        a = {r}
        for _ in range(n - 1):
            a.update([b for i, b in g if i in a])
        if len(a) != n:
            return False
    return True


def cases(n):
    pairs = list(combinations(range(n), 2))
    for m in range((3 * n + 1) // 2, min(len(pairs), 2 * n - 2) + 1):
        seen = set()
        for x in combinations(pairs, m):
            if min(sum(i in e for e in x) for i in range(n)) < 3 or x in seen:
                continue
            sym = []
            for p in permutations(range(n)):
                y = tuple(sorted(tuple(sorted((p[i], p[j]))) for i, j in x))
                seen.add(y)
                if y == x:
                    sym.append(p)
            for bits in product([0, 1], repeat=m):
                g = tuple(sorted(e if s else e[::-1] for e, s in zip(x, bits)))
                if connected(n, g) and all(
                    g <= tuple(sorted((p[i], p[j]) for i, j in g)) for p in sym
                ):
                    yield g


def trees(n, g, r):
    for t in product(
        *[[j for j, (u, v) in enumerate(g) if u == i] for i in range(n) if i != r]
    ):
        a = {r}
        for _ in range(n - 1):
            a.update([g[j][0] for j in t if g[j][1] in a])
        if len(a) == n:
            yield t


def cycles(n, g):
    for k in range(2, n + 1):
        for p in permutations(range(n), k):
            if p[0] != min(p):
                continue
            try:
                yield tuple(g.index(e) for e in zip(p, p[1:] + p[:1]))
            except ValueError:
                pass


def data(n, g):
    chords = [j for j, (a, b) in enumerate(g) if a in [x for x, y in g[:j]]]
    ts = [list(trees(n, g, r)) for r in range(n)]
    rows = [[tuple(int(j in t) for j in chords) for t in group] for group in ts]
    cs = list(cycles(n, g))
    coef = defaultdict(lambda: [Counter() for _ in range(n)])
    for i, group in enumerate(ts):
        for k, t in enumerate(group):
            for z in product(*[[u for u, c in enumerate(cs) if j in c] for j in t]):
                coef[tuple(sorted(z))][i][rows[i][k]] += 1
    mats = {}
    for z, h in sorted(coef.items()):
        counts = {sum(v.values()) for v in h}
        assert len(counts) == 1
        mats[z] = (
            counts.pop(),
            tuple(
                tuple(sum(a * b[j] for b, a in v.items()) for j in range(len(chords)))
                for v in h
            ),
        )
    return rows, cs, mats
