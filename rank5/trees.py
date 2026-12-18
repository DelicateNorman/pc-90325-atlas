"""Regenerate exposed-family matrices and cycle expansions."""

from itertools import combinations, product
from functools import lru_cache
from cases import require


def rooted(g, r):
    n = len(g) - 4
    V = range(n)
    # Check n-1 chosen arcs lead to a single root.
    for w in combinations(range(len(g)), n - 1):
        f = {g[e][0]: g[e][1] for e in w}
        if len(f) != n - 1 or r in f:
            continue
        for a in V:
            b = a
            for _ in range(n - 1):
                if b == r:
                    break
                b = f[b]
            if b != r:
                break
        else:
            yield w


def cycles(g):
    ans = []
    for s in range(3, len(g) - 3):
        for w in combinations(range(len(g)), s):
            f = {g[e][0]: g[e][1] for e in w}
            if len(f) != s or set(f) != set(f.values()):
                continue
            a = min(f)
            path = [a]
            while f[path[-1]] != a:
                path.append(f[path[-1]])
            if len(path) == s:
                ans.append((tuple(path), w))
    return [w for path, w in sorted(ans, key=lambda it: (len(it[0]), it[0]))]


def data(g):
    cols = [i for i, (a, b) in enumerate(g) if any(x == a for x, y in g[:i])]
    require(len(cols) == 4, "chords")
    trees = [
        [(w, tuple(int(c in w) for c in cols)) for w in rooted(g, r)]
        for r in range(len(g) - 4)
    ]
    require(all(trees), "no tree")
    return cycles(g), trees


def vector(rows):
    return tuple(y - x for r in rows[1:] for x, y in zip(rows[0], r))


def winner(trees, score):
    require(
        type(score) is list and len(score) == 4 and all(type(x) is int for x in score),
        "score",
    )
    rows = []
    for group in trees:
        vals = [sum(a * b for a, b in zip(row, score)) for w, row in group]
        m = max(vals)
        require(vals.count(m) == 1, "score tie")
        rows.append(group[vals.index(m)][1])
    return vector(rows)


def coefficients(trees, C, s):
    indices = [[i for i in s if j in C[i]] for j in range(len(trees) + 4)]
    W = {}
    for r, group in enumerate(trees):
        for w, row in group:
            for x in product(*(indices[j] for j in w)):
                z = tuple(sorted(x))
                if z not in W:
                    W[z] = [[0] * 5 for _ in trees]
                t = W[z][r]
                t[0] += 1
                for j, b in enumerate(row, 1):
                    t[j] += b
    R = {}
    for z, rows in W.items():
        h = rows[0][0]
        require(h > 0 and all(row[0] == h for row in rows), "partition sum")
        R[z] = (h,) + vector([row[1:] for row in rows])
    return R


def covers(C, indices):
    cells = list(map(frozenset, indices))

    @lru_cache(None)
    def check(active, pivots):
        if any((active | pivots) <= s for s in cells):
            return True
        if not active:
            return False
        return any(
            all(
                check(frozenset(j for j in active if b not in C[j]), pivots | {i})
                for b in C[i]
            )
            for i in active
        )

    return check(frozenset(range(len(C))), frozenset())
