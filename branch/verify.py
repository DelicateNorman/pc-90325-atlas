"""Integer verification of the finite three-hub calculation."""

from collections import Counter
from itertools import permutations, product, combinations
from pathlib import Path
from math import prod
import json

ROOT = Path(__file__).resolve().parent


def require(check, why):
    if not check:
        raise ValueError(why)


def build(code):
    edges = []
    n = 3
    for i, t in enumerate(code):
        a = (i + 1) % 3
        b = (i + 2) % 3
        if t & 1:
            edges.append((a, i))
        if t & 2:
            edges.append((b, i))
        if t & 4:
            edges.extend([(a, n), (b, n), (n, i)])
            n += 1
    return n, sorted(edges)


def canonical(code):
    labels = []
    for p in permutations(range(3)):
        new = [0] * 3
        for i, t in enumerate(code):
            j = p[i]
            new[j] = t & 4
            for b in [1, 2]:
                if t & b:
                    new[j] |= (p[(i + b) % 3] - j) % 3
        labels.append(tuple(new))
    return min(labels)


def graphs():
    for code in product(range(1, 7), repeat=3):
        if canonical(code) != code:
            continue
        n, g = build(code)
        for r in range(n):
            S = {r}
            for _ in range(n - 1):
                S |= {a for a, b in g if b in S}
            if len(S) != n:
                break
        else:
            yield code, n, g


def rooted(n, g, r):
    for t in combinations(range(len(g)), n - 1):
        succ = {g[e][0]: g[e][1] for e in t}
        if r in succ or len(succ) != n - 1:
            continue
        for u in range(n):
            for _ in range(n - 1):
                if u != r:
                    u = succ[u]
            if u != r:
                break
        else:
            yield t


def check(n, g, scores, c):
    G = [list(rooted(n, g, r)) for r in range(n)]
    require(all(G), "connectivity")
    # Each directed arc occurs at most n-1 times, so digits do not carry.
    totals = [[sum(n**e for e in t) for t in options] for options in G]
    cnt = Counter(map(sum, product(*totals)))
    unique = {k for k, v in cnt.items() if v == 1}
    cols = [e for e, (a, b) in enumerate(g) if e and g[e - 1][0] == a]
    attained = set()
    for w in scores:
        require(len(w) == len(cols) and all(type(v) is int for v in w), "score")
        h = dict(zip(cols, w))
        k = 0
        for options, codes in zip(G, totals):
            vals = [sum(h.get(e, 0) for e in t) for t in options]
            require(vals.count(max(vals)) == 1, "tie")
            k += codes[vals.index(max(vals))]
        attained.add(k)
    require(attained == unique and len(attained) == len(scores), "unique set")
    c.update(
        classes=1,
        trees=sum(map(len, G)),
        families=prod(map(len, G)),
        totals=len(cnt),
        unique=len(unique),
    )


def read():
    return json.loads((ROOT / "scores.json").read_text())


def verify(data, show=True):
    out = {n: Counter() for n in range(3, 7)}
    for (numbers, scores), (code, n, g) in zip(data, graphs(), strict=True):
        require(tuple(numbers) == code, "graph")
        check(n, g, scores, out[n])
    if show:
        for n, c in out.items():
            print(n, dict(sorted(c.items())))
        print("total", dict(sorted(sum(out.values(), Counter()).items())))
    return out


if __name__ == "__main__":
    verify(read())
