"""Exact directional certificates for strong orientations of K3,4."""

from collections import defaultdict
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import json
import lzma
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "threecover"))
import verify as cv  # noqa: E402
from verify import require  # noqa: E402


def cover(C, charts):
    @lru_cache(None)
    def go(A, J):
        if any(A | J <= s for s in charts):
            return True
        if len(J) >= 6:
            return False
        for a in A:
            if all(go(frozenset(j for j in A if e not in C[j]), J | {a}) for e in C[a]):
                return True
        return False

    return go(frozenset(range(len(C))), frozenset())


def add(out, m, b, v):
    if m not in out:
        out[m] = [0] * 31
    dest = out[m]
    for j, x in enumerate(v):
        dest[j] += b * x


def differentiate(T, steps):
    todo = defaultdict(list)
    for i, key, k in steps:
        todo[i].append((tuple(key), k))
    out = {}
    for m, v in T.items():
        for j in set(m):
            p = m.index(j)
            rest = m[:p] + m[p + 1 :]
            for key, k in todo[j]:
                add(out, tuple(sorted(rest + key)), k * m.count(j), v)
    return {m: v for m, v in out.items() if any(v)}


def positivity(support, keys):
    counts = []
    for n in range(1, len(support) + 1):
        for a in combinations(support, n):

            def all_arcs(ids):
                return len(set().union(*(support[j] for j in ids))) == 12

            if all_arcs(a) and not any(all_arcs(set(a) - {j}) for j in a):
                counts.append(sum(set(m) <= set(a) for m in keys))
    require(counts and min(counts) > 0, "positive mass")
    return counts


def compare(Y, G, recs):
    todo = set(Y)
    for m, den, pairs in recs:
        key = tuple(m)
        require(key in todo and type(den) is int and den > 0, "key or denominator")
        todo.remove(key)
        target = [den * z for z in Y[key]]
        require(target[0] > 0, "mass")
        for i, a in pairs:
            require(cv.index(i, len(G)) and type(a) is int and a > 0, "mixture")
            for j, b in enumerate(G[i]):
                target[j] -= a * b
        require(not any(target), "identity")
    require(not todo, "missing monomial")


def chart(C, T, G, record):
    s, path, steps, recs = record
    require(len(s) == len(set(s)) == 6 and all(cv.index(t, len(C)) for t in s), "cell")
    require(steps and len({len(q) for j, q, k in steps}) == 1, "field degree")
    for i, key, k in steps:
        require(
            i in s
            and type(i) is int
            and type(k) is int
            and k
            and all(t in s and type(t) is int for t in key),
            "field",
        )
    A = {m: v for m, v in T.items() if set(m) <= set(s)}
    support = {i: set(C[i]) for i in s}
    require(path == [], "subdivision")
    Y = differentiate(A, steps)
    compare(Y, G, recs)
    return len(steps[0][1]), len(steps), len(Y), positivity(support, Y)


def check(name, data, record):
    C, L, charts = record
    tag, _, scores, _, _ = data
    g = cv.arcs(tag)
    require(cv.code(tag) == name and cv.strong(g), "graph")
    require(
        set(map(tuple, C)) == cv.cycles(g) and len(C) == len(set(map(tuple, C))),
        "cycles",
    )
    trees = cv.encode(g)
    V = cv.strict(trees, scores)
    G = [[1, *v] for v in V]
    for a, W in L:
        require(len(a) == 31 and all(type(x) is int for x in a) and a[0] > 0, "lift")
        cv.identity(V, (a[0], a[1:]), W)
        G.append(a)
    T = {m: [k, *a] for m, (k, a) in cv.expand(trees, C).items()}
    covered = set()
    print(name, len(V), len(C), len(L), len(charts), flush=True)
    for record0 in charts:
        s, path = record0[:2]
        out = chart(C, T, G, record0)
        require(frozenset(s) not in covered, "repeated cell")
        covered.add(frozenset(s))
        print("  ", s, path, *out, flush=True)
    require(cover(C, covered), "cycles not covered")


def read():
    return json.loads(lzma.decompress((ROOT / "fields.json.xz").read_bytes()))


def run():
    data = cv.read()
    fields = read()
    require(set(fields) == {"1255", "1356", "1234", "1256"}, "cases")
    for name, row in fields.items():
        check(name, data[name], row)


if __name__ == "__main__":
    run()
