"""Cross-check all labelled orientations using closed walks of length four."""

from collections import Counter
from itertools import product
from checkm import census, require, prior
from common import ALL, POSITIVE


def count(g):
    a = Counter((x, z) for x, y in g for u, z in g if u == y)
    return sum(w * a[y, x] for (x, y), w in a.items()) // 4


def strong(g):
    reach = [1 << i for i in range(8)]
    for x, y in g:
        reach[x] |= 1 << y
    for k in range(8):
        for i in range(8):
            if (reach[i] >> k) & 1:
                reach[i] |= reach[k]
    return all(x == 255 for x in reach)


def run():
    G = census()
    H = G[531][1]
    # Generate all rotations and reflections using the stored rim.
    R = prior.RIM
    catalog = {}
    for i in ALL:
        for a in (-1, 1):
            for b in range(8):
                p = [R[(a * R.index(j) + b) % 8] for j in range(8)]
                g = tuple(sorted((p[x], p[y]) for x, y in G[i][1]))
                require(g not in catalog, "duplicate orientation")
                catalog[g] = i
    c = Counter()
    for mask in product((False, True), repeat=12):
        g = tuple(sorted(e if t else e[::-1] for e, t in zip(H, mask)))
        if not strong(g):
            continue
        i = catalog.pop(g)
        k = count(g)
        require((k == 3) == (i in POSITIVE), "cycle test")
        c[k] += 1
    require(not catalog, "incomplete check")
    print("labelled counts by directed squares", dict(sorted(c.items())))


if __name__ == "__main__":
    run()
