"""Independent full-arc counts and tree correspondences; test corruptions."""

from collections import Counter
from copy import deepcopy
from itertools import product
from math import prod
from check9 import read, SPLIT, compare, split, prior
from cases import census, require
import audit


def trees(g):
    n = len(g) - 4
    out = [[e for e in g if e[0] == i] for i in range(n)]
    roots = []
    for r in range(n):
        rows = []
        for arcs in product(*(out[x] for x in range(n) if x != r)):
            reach = {r}
            for _ in range(n - 1):
                reach |= {a for a, b in arcs if b in reach}
            if len(reach) == n:
                rows.append(frozenset(arcs))
        roots.append(rows)
    return roots


def all_arcs(g, sc):
    T = trees(g)
    m = len(T)
    # Each arc can occur at most m-1 times; no carries in base m.
    code = {e: m**i for i, e in enumerate(g)}
    vals = [[sum(code[e] for e in arcs) for arcs in t] for t in T]
    k = m // 2
    L = Counter(map(sum, product(*vals[:k])))
    R = Counter(map(sum, product(*vals[k:])))
    A = Counter()
    for left, x in L.items():
        for r, y in R.items():
            A[left + r] += x * y
    require(prod(map(len, T)) == sum(A.values()), "family total")
    free = [(a, b) for a, b in g if b > min(t for u, t in g if u == a)]
    exposed = set()
    for score in sc:
        winners = []
        for t in T:
            w = [sum(v for v, e in zip(score, free) if e in arcs) for arcs in t]
            require(w.count(max(w)) == 1, "tied scores")
            winners.append(t[w.index(max(w))])
        exposed.add(sum(code[e] for arcs in winners for e in arcs))
    require({u for u, v in A.items() if v == 1} == exposed, "full counts")
    return sum(A.values()), len(A), len(exposed)


def correspond(G, i, item):
    j, a, text = item
    p = list(map(int, text))
    T = trees(G[i][1])
    U = trees(G[j][1])
    for r, t in enumerate(T):
        entries = {
            frozenset([(p[x], p[y] if y else a) for x, y in arcs] + [(a, p[0])])
            for arcs in t
        }
        require(
            len(entries) == len(t) == len(U[p[r]]) and entries == set(U[p[r]]),
            "tree lift",
        )
    return sum(map(len, T))


def controls(G, records, scores):
    count = 0

    def reject(f, why):
        nonlocal count
        try:
            f()
        except ValueError as e:
            require(why in str(e), str(e))
            count += 1
            return
        raise RuntimeError(why)

    for r in records:

        def damage(act):
            x = deepcopy(r)
            block = x[4][0][2][0][2][0]
            entries = block[1]
            w = next(w for w in entries if w[0] != "s" and w[0])
            act(x, block, entries, w)
            prior.verify(*G[x[0]], x, Counter())

        reject(lambda: damage(lambda x, b, e, w: e.pop()), "shorter")
        reject(
            lambda: damage(lambda x, b, e, w: w[1][-1].__setitem__(2, w[1][-1][2] + 1)),
            "product coefficients",
        )
        reject(
            lambda: damage(lambda x, b, e, w: w[0].append(w[0][0])), "reused product"
        )
        reject(lambda: damage(lambda x, b, e, w: x[2].__setitem__(0, [0] * 4)), "tie")
        reject(
            lambda: damage(lambda x, b, e, w: b[0].__setitem__(0, b[0][-1])),
            "index set",
        )
    i, s = scores[0]
    reject(lambda: compare(G[i][1], s[1:]), "family equality")
    reject(lambda: compare(G[i][1], s[:-1] + s[:1]), "family equality")
    reject(lambda: split(G, 317, (548, 3, "0152476")), "split arcs")
    reject(lambda: split(G, 317, (548, 0, "0152746")), "split labels")
    return count


def run():
    G = census()
    records, scores = read()
    c = Counter()
    for r in records:
        audit.audit(G, r, c)
    print("cofactor and evaluation checks", dict(sorted(c.items())), flush=True)
    print(
        "lifted trees", {i: correspond(G, i, x) for i, x in SPLIT.items()}, flush=True
    )
    nums = Counter()
    for i, s in scores:
        g = G[i][1]
        row = all_arcs(g, s)
        require(row == compare(g, s), "count mismatch")
        nums.update(dict(zip(("families", "aggregate vectors", "unique"), row)))
    print("nine full-arc counts", dict(nums), flush=True)
    print("rejected", controls(G, records, scores), "negative controls")


if __name__ == "__main__":
    run()
