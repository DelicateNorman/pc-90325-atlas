"""Exact small-network checks of the reversible core construction."""

from itertools import product, combinations
from fractions import Fraction as F
from math import prod
from collections import Counter
from verify import require


def span(n, E):
    for h in combinations(E, n - 1):
        S = {0}
        for _ in range(n):
            S |= {a for a, b in h if b in S} | {b for a, b in h if a in S}
        if len(S) == n:
            yield h


def trees(g, r):
    N = 1 + max(max(e) for e in g)
    for t in product(
        *[[j for j, (u, v) in enumerate(g) if u == a] for a in range(N) if a != r]
    ):
        f = {g[j][0]: g[j][1] for j in t}
        f[r] = r
        for _ in range(N - 1):
            if len(set(f.values())) == 1:
                break
            f = {a: f[b] for a, b in f.items()}
        if set(f.values()) == {r}:
            yield t


def draw(p):
    return [(i, w) for i, w in enumerate(p) if w]


def couple(A, B, p):
    order = sorted(range(len(p)), key=p.__getitem__)
    u = 0
    for i in order:
        x = 0
        for j in order:
            mass = min(u + A[i], x + B[j]) - max(u, x)
            if mass > 0:
                require(p[i] >= p[j], "likelihood")
                yield i, j, mass
            x += B[j]
        u += A[i]


def decisions(active, A, B):
    p = [F(a, a + b) for a, b in zip(A, B)]
    R = [F(x, sum(A)) for x in A]
    S = [F(y, sum(B)) for y in B]
    if all(active):
        cuts = sorted({0, 1, *p})
        for i, j, m in couple(R, S, p):
            for a, b in zip(cuts, cuts[1:]):
                C = [int(a >= t) for t in p]
                require(C[i] == 0 or C[j] == 1, "lead")
                yield (i, j), C, m * (b - a)
    else:
        side = active.index(True)
        for choice, m in draw([R, S][side]):
            for C in product([0, 1], repeat=len(A)):
                if C[choice] != side:
                    continue
                v = m * prod(
                    (p[k] if t == 0 else 1 - p[k])
                    for k, t in enumerate(C)
                    if k != choice
                )
                if v:
                    yield ((choice, None) if side == 0 else (None, choice)), C, v


def check(n, edges, blocks):
    # Input edges are unoriented, with symmetric total weights. A block
    # entry is (target, neighbor 1, neighbor 2, list 1, list 2).
    def edge(a, b):
        return tuple(sorted((a, b)))

    g = []
    w = []

    def insert(a, b, x):
        g.append((a, b))
        w.append(x)
        return len(g) - 1

    chosen = set()
    tables = []
    t = n
    for h, i, j, A, B in blocks:
        marks = {}
        for u, vec in [(i, A), (j, B)]:
            require((u, h) not in chosen and sum(vec) == edges[edge(u, h)], "flows")
            chosen.add((u, h))
        for slot, (a, b) in enumerate(zip(A, B, strict=True)):
            if a and b:
                marks[slot, 0] = insert(i, t, a)
                marks[slot, 1] = insert(j, t, b)
                insert(t, h, a + b)
                t += 1
            elif a:
                marks[slot, 0] = insert(i, h, a)
            elif b:
                marks[slot, 1] = insert(j, h, b)
        tables.append(marks)
    direct = {}
    for a, b in edges:
        for u, v in [(a, b), (b, a)]:
            if (u, v) not in chosen:
                direct[u, v] = insert(u, v, edges[a, b])

    G = [list(trees(g, r)) for r in range(t)]
    ref = []
    for group in G:
        require(group, "connected")
        vals = [prod(w[j] for j in T) for T in group]
        ref.append(
            [
                F(sum(x for T, x in zip(group, vals) if e in T), sum(vals))
                for e in range(len(g))
            ]
        )
    Tlist = list(span(n, edges))
    total = sum(prod(edges[e] for e in T) for T in Tlist)
    mass = 0
    checks = 0
    result = [Counter() for _ in G]
    for T in Tlist:
        W = F(prod(edges[e] for e in T), total)
        distributions = []
        pairs = []
        for h, i, j, A, B in blocks:
            pair = (edge(h, i), edge(h, j))
            pairs.append(pair)
            distributions.append(list(decisions([e in T for e in pair], A, B)))
        for selection in product(*distributions):
            z = W * prod(m for U, C, m in selection)
            mass += z
            checks += 1
            above = {e: set() for e in T}
            for (U, C, m), (x, y) in zip(selection, pairs):
                if None not in U:
                    if C[U[0]] == 0:
                        above[x].add(y)
                    else:
                        above[y].add(x)
            rank = {e: 0 for e in T}
            for _ in T:
                rank = {e: 1 + max((rank[x] for x in above[e]), default=0) for e in T}
            require(all(rank[e] > rank[x] for e in T for x in above[e]), "order")
            score = [0] * len(g)
            for (a, b), k in direct.items():
                score[k] = 4 * rank.get(edge(a, b), -1)
            for (U, C, m), pair, M in zip(selection, pairs, tables):
                for (slot, side), e in M.items():
                    score[e] = 4 * rank[pair[side]] if U[side] == slot else -4
                for slot, side in enumerate(C):
                    if (slot, 1 - side) not in M:
                        continue
                    a, b = M[slot, side], M[slot, 1 - side]
                    if score[a] <= score[b]:
                        score[a] = score[b] + 1
                        require(
                            U[side] != slot
                            and (
                                score[a] < 0
                                or (pair[side] in T and score[a] < 4 * rank[pair[side]])
                            ),
                            "comparison",
                        )
            for r, group in enumerate(G):
                vals = [sum(score[e] for e in row) for row in group]
                require(vals.count(max(vals)) == 1, "strict")
                for e in group[vals.index(max(vals))]:
                    result[r][e] += z
    require(mass == 1, "mass")
    require(
        all(ref[r][e] == result[r][e] for r in range(t) for e in range(len(g))),
        "marginals",
    )
    print(n, t, len(g), len(Tlist), checks, sum(map(len, G)), t * len(g), flush=True)


if __name__ == "__main__":
    check(
        3,
        {(0, 1): 4, (1, 2): 4, (0, 2): 4},
        [(i, (i + 1) % 3, (i + 2) % 3, [1, 3], [3, 1]) for i in range(3)],
    )
    check(
        3,
        {(0, 1): 9, (1, 2): 5, (0, 2): 12},
        [(0, 1, 2, [2, 4, 3, 0], [1, 5, 0, 6]), (1, 0, 2, [1, 8], [2, 3])],
    )
    check(
        4,
        {(0, 1): 4, (1, 2): 2, (2, 3): 3, (0, 3): 6, (1, 3): 1},
        [(0, 1, 3, [2, 2], [3, 3]), (2, 1, 3, [1, 1], [2, 1])],
    )
    check(
        5,
        {(0, 1): 4, (1, 2): 5, (0, 2): 2, (0, 3): 2, (0, 4): 6, (3, 4): 1},
        [(0, 1, 2, [1, 3], [1, 1]), (0, 3, 4, [1, 1], [1, 5])],
    )
