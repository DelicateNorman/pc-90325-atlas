"""Secondary checks on the joint block and rejection of false certificates."""

from copy import deepcopy
from itertools import product
from collections import Counter, defaultdict
from check import read, census, verify, verify_paths
from cases import require
from trees import data, coefficients
from groups import buckets, parts


def codes(r):
    return r[4][0][2][0][2][0][1]


def reach(r, g):
    C, T = data(g)
    ((s, op, leaves),) = r[4]
    ((B, entries, tag),) = leaves[0][2]
    require(not op and tag == "joint" and len(B) == 9, "expected joint case")
    keys = sorted(coefficients(T, C, s))

    # Compute products by explicit exponent addition, starting from
    # ordered pairs, for every subset of positive exceptional terms.
    def key(i, j):
        return tuple(keys[i].count(x) + keys[j].count(x) for x in s)

    lookup = {}

    def edges(query):
        if query[0] == "s":
            return edges(query[2]) | edges(query[3])
        return set(map(tuple, query[0]))

    for (_, chunk), q in zip(buckets(keys, B, True), entries, strict=True):
        cls = frozenset(chunk)
        require(cls not in lookup, "duplicate subcase")
        lookup[cls] = edges(q)
    seen = set()
    for mask in product((0, 1), repeat=len(B)):
        active = [i for i, v in zip(B, mask) if v]
        D = defaultdict(Counter)
        for i in active:
            for j in active:
                D[key(i, j)][min(i, j), max(i, j)] += 1
        used = set()
        for degree, counts in D.items():
            cls = frozenset(counts)
            seen.add(cls)
            require(
                all(v == 1 + int(i != j) for (i, j), v in counts.items()),
                "off diagonal",
            )
            for edge in lookup[cls]:
                require(key(*edge) == degree and edge not in used, "pair allocation")
                used.add(edge)
    require(seen == set(lookup), "branch sets")
    print(
        "ID 248:",
        2 ** len(B),
        "positive subsets,",
        len(seen),
        "table entries,",
        len(set.union(*lookup.values())),
        "distinct products",
    )


def run():
    G = census()
    D = {r[0]: r for r in read()}
    reach(D[248], G[248][1])
    count = 0

    def reject(i, change, why):
        nonlocal count
        r = deepcopy(D[i])
        change(r)
        try:
            verify(*G[i], r, Counter())
        except ValueError as e:
            require(why in str(e), str(e))
            count += 1
            return
        raise RuntimeError(why)

    def branch(r):
        return next(c for c in codes(r) if c[0] == "s")

    def pair(r):
        return next(c for c in codes(r) if c[0] != "s" and c[0])

    def duplicate(r):
        t = pair(r)[0]
        t.append(t[0])

    def weight(r):
        pair(r)[1][-1][-1] += 1

    reject(0, lambda r: r.__setitem__(4, 0), "mask")
    reject(248, lambda r: codes(r).pop(), "shorter")
    reject(248, lambda r: branch(r).__setitem__(1, 24), "sign index")
    reject(248, lambda r: branch(r).pop(), "unpack")
    reject(
        248, lambda r: branch(r).__setitem__(2, branch(r)[3]), "product coefficients"
    )
    reject(248, duplicate, "reused product")
    reject(248, weight, "product coefficients")
    reject(248, lambda r: r[2].__setitem__(0, [0] * 4), "tie")
    reject(248, lambda r: r[4][0][2][0][2].clear(), "incomplete")
    reject(248, lambda r: r[4].clear(), "cover")
    reject(3, lambda r: r[4][0].pop(), "ray list")

    def square(r):
        return next(z for s, t in r[4][1] for j, z in t if z and z[0] != "b")

    reject(3, lambda r: square(r).__setitem__(0, 0), "square scale")
    reject(3, lambda r: square(r)[1].clear(), "polynomial remainder")
    reject(3, lambda r: square(r)[1][0].__setitem__(0, -1), "square weight")
    for fn in [lambda: parts([(1, 2), (2, 3), (3, 1)]), lambda: verify_paths(G, {248})]:
        try:
            fn()
        except ValueError:
            count += 1
        else:
            raise RuntimeError("false graph accepted")
    print("negative controls rejected", count)


if __name__ == "__main__":
    run()
