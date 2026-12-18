"""Second census and exact end-to-end lifts on unreduced examples."""

from collections import Counter
from itertools import permutations, product
from math import prod
from verify import read, require

H = range(3)


def build(tag):
    # Specify edges at each receiving hub directly.
    E = []
    for t, u in enumerate(tag):
        a, b = (t + 1) % 3, (t + 2) % 3
        if u in (1, 3, 5):
            E.append((a, t))
        if u in (2, 3, 6):
            E.append((b, t))
        if u >= 4:
            r = 3 + sum(v >= 4 for v in tag[:t])
            E.extend([(a, r), (b, r), (r, t)])
    return sorted(E)


def images(g, n):
    for p in permutations(H):
        for q in permutations(range(3, n)):
            w = p + q
            yield tuple(sorted((w[a], w[b]) for a, b in g))


def trees(g):
    n = max(max(e) for e in g) + 1
    R = []
    for r in range(n):
        group = []
        for t in product(
            *[[j for j, (u, v) in enumerate(g) if u == i] for i in range(n) if i != r]
        ):
            S = {r}
            while True:
                Q = S | {g[j][0] for j in t if g[j][1] in S}
                if S == Q:
                    break
                S = Q
            if len(S) == n:
                group.append(frozenset(t))
        R.append(group)
    return R


def count(G, m):
    # Extend partial totals, retaining only one path at singleton totals.
    candidates = {(0,) * m: ()}
    for options in G:
        out = {}
        for v, t in candidates.items():
            for e in options:
                k = tuple(w + int(i in e) for i, w in enumerate(v))
                out[k] = None if t is None or k in out else t + (e,)
        candidates = out
    return len(candidates), {f for f in candidates.values() if f is not None}


def best(group, scores):
    w = [sum(scores[j] for j in t) for t in group]
    require(w.count(max(w)) == 1, "maximum")
    return group[w.index(max(w))]


def library():
    lookup = {}
    orbits = set()
    c = Counter()
    for tag, W in read():
        g = build(tag)
        G = trees(g)
        orbit = min(images(g, len(G)))
        require(orbit not in orbits, "duplicate")
        orbits.add(orbit)
        size, U = count(G, len(g))
        solved = {}
        for w in W:
            it = iter(w)
            v = [
                0 if not i or g[i - 1][0] != a else next(it)
                for i, (a, b) in enumerate(g)
            ]
            require(next(it, None) is None, "length")
            F = tuple(best(group, v) for group in G)
            solved[F] = v
        require(set(solved) == U and len(U) == len(W), "catalog")
        lookup[tuple(g)] = solved
        c.update(totals=size, unique=len(U), families=prod(map(len, G)))
    labelled = 0
    full = set()
    for tag in product(range(1, 7), repeat=3):
        g = build(tag)
        G = trees(g)
        if all(G):
            labelled += 1
            full.add(min(images(g, len(G))))
    require(orbits == full, "missing")
    print("labelled", labelled, "classes", len(full), dict(sorted(c.items())))
    return lookup


def small_scores(edges, marks, core, head, L):
    # Retain one root and two entrances per marked comparison.
    targets = sorted(marks)
    n = 3 + len(targets)
    for p in permutations(H):
        relabel = {i: 3 + j for j, i in enumerate(sorted(targets, key=p.__getitem__))}
        label = {e: (p[edges[e][0]], p[head[e]]) for f in core for e in f}
        for i, (winner, loser) in marks.items():
            for e in (winner, loser):
                label[e] = (p[edges[e][0]], relabel[i])
        exits = {i: (relabel[i], p[i]) for i in targets}
        g = tuple(sorted([*label.values(), *exits.values()]))
        if g not in L:
            continue
        idx = {e: g.index(pair) for e, pair in label.items()}
        F = [None] * n
        for r in H:
            F[p[r]] = frozenset(idx[e] for e in core[r])
        for i, (e, f) in marks.items():
            F[relabel[i]] = F[p[edges[e][0]]] | {idx[e]}
        for r in range(n):
            F[r] = F[r] | {g.index(exits[i]) for i in targets if relabel[i] != r}
        scores = L[g][tuple(F)]
        return {e: scores[j] for e, j in idx.items()}
    raise ValueError("reduced graph")


def lift(g, F, L, stats):
    N = len(F)
    to = {a: b for a, b in g if a >= 3}
    head = {}
    hints = {r: set() for r in range(3, N)}
    for e, (a, b) in enumerate(g):
        if a >= 3:
            continue
        while b >= 3:
            hints[b].add(e)
            b = to[b]
        head[e] = b
    core = [{e for e in F[r] if e in head} for r in H]
    primary = set().union(*core)
    higher = {e: set() for e in head}
    for r, options in hints.items():
        diff = {e for e in F[r] if e in head}
        choices = [e for e in options if e in diff and diff - {e} == core[g[e][0]]]
        require(len(choices) == 1, "mark")
        higher[choices[0]].update(options - {choices[0]})
    marks = {}
    discarded = set()
    for i in H:
        strong = {
            e for e in head if head[e] == i and g[e][0] != i and higher[e] & primary
        }
        if strong:
            winners = [e for e in strong if not any(e in higher[z] for z in strong)]
            winner = min(winners)
            (loser,) = higher[winner] & primary
            marks[i] = winner, loser
            discarded.update(strong - {winner})
            stats["challenger"] += winner not in primary
    stats["middle"] += len(discarded)
    V = small_scores(g, marks, core, head, L)
    phi = [sum(V[e] for e in t) for t in core]
    # Insert ordered labels in a gap scaled by N+m+1.
    scale = N + len(g) + 1
    w = {e: (z + phi[g[e][0]]) * scale for e, z in V.items()}
    low = min(w.values()) - scale
    for e in sorted(discarded, key=lambda e: len(higher[e])):
        w[e] = w[marks[head[e]][1]] + 1 + len(higher[e])
    for e in head:
        if e not in w and g[e][0] != head[e]:
            w[e] = low + len(higher[e])
    for e in sorted(head, key=lambda e: len(higher[e])):
        if e in w:
            continue
        stats["return"] += 1
        w[e] = 1 + max([low - scale, *[w[h] for h in higher[e]]])
    require(all(w[e] > w[f] for e in head for f in higher[e]), "order")
    return [w[e] - phi[a] * scale if a < 3 else 0 for e, (a, b) in enumerate(g)]


def examples():
    # All arcs specified explicitly. Vertices 0,1,2 are the hubs.
    for s in [
        "03 04 13 15 16 24 25 27 32 43 50 65 71",
        "03 04 07 14 15 18 23 26 28 31 43 50 65 72 87",
        "03 04 05 13 15 16 23 24 26 40 52 61 34",
        "01 02 03 04 10 12 15 20 21 26 30 43 51 65",
        "03 05 06 10 14 15 23 26 31 43 52 64",
        "03 04 05 13 14 15 16 23 24 25 26 30 43 51 62",
    ]:
        yield sorted(tuple(map(int, e)) for e in s.split())


if __name__ == "__main__":
    L = library()
    c = Counter()
    for g in examples():
        G = trees(g)
        require(all(G), "test is not strong")
        n, U = count(G, len(g))
        for F in U:
            scores = lift(g, F, L, c)
            require(all(best(group, scores) == f for group, f in zip(G, F)), "lift")
        print("example", len(G), len(g), n, len(U), flush=True)
        c.update(lifted=len(U))
    print(dict(sorted(c.items())))
