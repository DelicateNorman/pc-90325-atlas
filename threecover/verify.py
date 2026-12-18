"""Finite orientation and fixed-drive checks. Python 3.10+, standard library."""

from collections import Counter, defaultdict
from itertools import permutations, product
from math import prod
from pathlib import Path
import json


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def arcs(tag):
    return sorted(
        (i, j) if v >> i & 1 else (j, i) for j, v in enumerate(tag, 3) for i in range(3)
    )


def code(tag):
    def perm(p):
        return sorted(sum(1 << p[i] for i in range(3) if m >> i & 1) for m in tag)

    return "".join(map(str, min(perm(p) for p in permutations(range(3)))))


def strong(g):
    for r in range(7):
        seen = {r}
        for _ in range(6):
            seen |= {j for i, j in g if i in seen}
        if len(seen) != 7:
            return False
    return True


def census():
    return Counter(code(t) for t in product(range(1, 7), repeat=4) if strong(arcs(t)))


def rooted(g, r):
    for choices in product(
        *[[k for k, (a, b) in enumerate(g) if a == i] for i in range(7) if i != r]
    ):
        seen = {r}
        for _ in range(6):
            seen.update(g[k][0] for k in choices if g[k][1] in seen)
        if len(seen) == 7:
            yield choices


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def encode(g):
    chords = [k for k, (i, j) in enumerate(g) if any(a == i for a, b in g[:k])]
    require(len(chords) == 5, "chords")
    trees = []
    for r in range(7):
        row = {t: tuple(int(k in t) for k in chords) for t in rooted(g, r)}
        require(len(row) == len(set(row.values())) > 0, "tree encoding")
        trees.append(row)
    return trees


def unique(trees):
    # All multiplicities, with base-seven digits for the five totals.
    counts = Counter({0: 1})
    for row in trees:
        new = Counter()
        for z in row.values():
            b = sum(v * 7**i for i, v in enumerate(z))
            for w, k in counts.items():
                new[w + b] += k
        counts = new
    require(sum(counts.values()) == prod(map(len, trees)), "all families")
    return len(counts), sum(v == 1 for v in counts.values())


def contrast(rows):
    return tuple(b - a for v in rows[1:] for a, b in zip(rows[0], v, strict=True))


def strict(trees, scores):
    fam = set()
    V = []
    for w in scores:
        require(len(w) == 5 and all(type(x) is int for x in w), "score")
        roots = []
        for row in trees:
            a = sorted((dot(v, w), v) for v in row.values())
            require(len(a) == 1 or a[-1][0] > a[-2][0], "tie")
            roots.append(a[-1][1])
        fam.add(tuple(roots))
        V.append(contrast(roots))
    require(len(fam) == len(V), "duplicate")
    return V


def cycles(g):
    C = set()
    for n in (4, 6):
        for p in permutations(range(7), n):
            if p[0] != min(p):
                continue
            edges = list(zip(p, p[1:] + p[:1]))
            if all(a in g for a in edges):
                C.add(tuple(sorted(g.index(e) for e in edges)))
    return C


def expand(trees, C):
    # Pick a cycle for each of six factors.
    T = defaultdict(lambda: [[0] * 6 for _ in range(7)])
    for r, row in enumerate(trees):
        for t, v in row.items():
            for seq in product(*[[i for i, c in enumerate(C) if k in c] for k in t]):
                a = T[tuple(sorted(seq))][r]
                a[0] += 1
                for i, w in enumerate(v):
                    a[i + 1] += w
    out = {}
    for m, rows in T.items():
        mass = rows[0][0]
        require(mass > 0 and all(x[0] == mass for x in rows), "mass")
        out[m] = (mass, contrast([z[1:] for z in rows]))
    return out


def index(i, n):
    return type(i) is int and 0 <= i < n


def identity(V, target, W):
    k, a = target
    D = [[k * y - x for x, y in zip(a, v)] for v in V]
    require(W and len(W[0]) in (2, 3), "empty rule")
    out = Counter()
    for item in W:
        require(
            len(item) == len(W[0])
            and all(type(x) is int for x in item)
            and item[-1] > 0
            and all(index(i, len(V)) for i in item[:-1]),
            "weight",
        )
        if len(item) == 2:
            i, b = item
            for j, p in enumerate(D[i]):
                out[j] += b * p
        else:
            i, j, b = item
            for p, x in enumerate(D[i]):
                if not x:
                    continue
                for q, y in enumerate(D[j]):
                    if y:
                        m, n = sorted((p // 5, q // 5))
                        u, v = sorted((p % 5, q % 5))
                        out[m, n, u, v] += b * x * y
    require(not any(out.values()), "identity")
    return len(W[0]) - 1


def coeff(name, g, trees, V, C, omit, records):
    require(len(C) == 6 and set(map(tuple, C)) == cycles(g), "cycles")
    T = expand(trees, C)
    if name == "1336":
        require(index(omit, 6), "omitted index")
        E = set().union(*(set(c) for i, c in enumerate(C) if i != omit))
        require(len(E) == 11 and strong([g[i] for i in E]), "deleted support")
        require(
            all(any(j in c and c0 != omit for c0, c in enumerate(C)) for j in E),
            "support",
        )
        require(all(set(c) <= E or i == omit for i, c in enumerate(C)), "private arc")
    else:
        require(omit is None, "face")
    todo = {m for m in T if omit is None or omit in m}
    checks = Counter()
    for m, W in records:
        m = tuple(m)
        require(m in todo, "monomial")
        todo.remove(m)
        checks[identity(V, T[m], W)] += 1
    require(not todo, "missing")
    return len(T), len(T) - len(records), checks[1], checks[2]


def read():
    return json.loads(Path(__file__).with_name("data.json").read_text())


def run():
    A = census()
    data = read()
    require(len(A) == 15 and set(A) == set(data), "inventory")
    print("orientations", sum(A.values()), len(A))
    print("code labelled trees families totals unique")
    tests = []
    for name, (tag, C, scores, omit, w) in sorted(data.items()):
        require(
            len(tag) == 4
            and all(type(x) is int and 1 <= x <= 6 for x in tag)
            and code(tag) == name,
            "mask",
        )
        g = arcs(tag)
        trees = encode(g)
        counts, number = unique(trees)
        V = strict(trees, scores)
        require(number == len(V), "unique")
        print(
            name, A[name], sum(map(len, trees)), prod(map(len, trees)), counts, number
        )
        if name in {"1125", "1235", "1336"}:
            tests.append([name, *coeff(name, g, trees, V, C, omit, w)])
        else:
            require(not C and omit is None and not w, "extra")
    print("code terms deleted linear quadratic")
    for row in tests:
        print(*row)


if __name__ == "__main__":
    run()
