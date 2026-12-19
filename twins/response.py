"""Three exact fixed-drive tests. Python 3.10+, standard library."""

from collections import Counter
from pathlib import Path
import json
import lzma
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "fields"))
from directions import compare, cv, require  # noqa: E402

ZERO = (0,) * 5
E = [tuple(int(i == j) for i in range(5)) for j in range(5)]
FIELD = {
    "1366": [
        (j, tuple((t + r).count(x) for x in "uvbac"), w)
        for j, t, w in [
            (-1, "", 4),
            (-1, "v", 3),
            (2, "b", -1),
            (1, "v", -1),
            (1, "vv", -1),
            (0, "uv", -1),
        ]
        for r in ("v", "ub")
    ],
    "1126": [(0, ZERO, 1)],
    "1136": [(1, E[1], -1), (2, E[2], 1), (0, E[1], 1)],
}


def plus(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def mult(p, q):
    out = Counter()
    for m, h in p.items():
        for n, k in q.items():
            out[plus(m, n)] += h * k
    return out


def flows(name):
    one = Counter({ZERO: 1})
    u, v, b, a, c = [Counter({key: 1}) for key in E]
    L = one + u + v
    D = one + a
    if name == "1126":
        D = mult(D, one + c)
    if name == "1366":
        D += c
    X = mult(L, D)
    Y = mult(b, X)
    R = mult(u + v, D)
    S = mult(mult(b, u), D)
    P = mult(L, a)
    if name == "1126":
        J = mult(P, c)
        return {
            "03": mult(L, one + c),
            "04": P + J,
            "13": Y + J,
            "25": R + S,
            "26": D + mult(mult(b, one + v), D),
            "32": mult(L, one + c) + Y + J,
            "41": J,
            "42": P,
            "50": R,
            "51": S,
            "60": D,
            "61": mult(mult(b, one + v), D),
        }
    if name == "1366":
        H = mult(b, P)
        J = mult(mult(L, b), c)
        return {
            "03": R,
            "04": D,
            "05": H,
            "13": S,
            "14": mult(mult(b, one + v), D),
            "25": J,
            "26": X + H + mult(L, b),
            "32": R + S,
            "42": D + mult(mult(b, one + v), D),
            "51": H + J,
            "60": X + H,
            "61": mult(b, L),
        }
    Z = mult(c, X)
    return {
        "03": Z,
        "04": R + S,
        "05": D + mult(mult(b, one + v), D),
        "13": P,
        "16": L,
        "26": Z + Y + P,
        "32": Z + P,
        "41": R,
        "42": S,
        "51": D,
        "52": mult(mult(b, one + v), D),
        "60": X + Y + Z,
    }


def unpack(pairs):
    T = {}
    for key, h in pairs:
        m = tuple(key)
        require(
            len(m) == 5 and all(type(j) is int and j >= 0 for j in m) and m not in T,
            "exponent",
        )
        require(len(h) == 31 and all(type(x) is int for x in h) and h[0] > 0, "pair")
        T[m] = h
    require(any(m[1] == 0 for m in T), "denominator")
    return T


def balance(name, g, T):
    q = flows(name)
    require(set(q) == {f"{i}{j}" for i, j in g}, "arcs")
    base = {i: min(j for t, j in g if t == i) for i in range(7)}
    free = [e for e in g if e[1] != base[e[0]]]
    check = [Counter() for _ in range(7)]
    for i, j in g:
        p = q[f"{i}{j}"]
        require(p and min(p.values()) > 0 and any(m[1] == 0 for m in p), "positive")
        check[i].update(p)
        check[j].subtract(p)
        for col, edge in enumerate(free):
            x = {
                m: (h[5 * (i - 1) + 1 + col] if i else 0)
                + (h[0] if (i, j) == edge else 0)
                for m, h in T.items()
            }
            for m, w in mult(p, x).items():
                check[i][col, m] += w
                check[j][col, m] -= w
    require(all(not any(p.values()) for p in check), "balance")


def diff(T, field):
    out = {}
    for m, h in T.items():
        for i, t, w in field:
            power = 1 if i == -1 else m[i]
            if power:
                k = (
                    plus(m, t)
                    if i == -1
                    else tuple(x - y for x, y in zip(plus(m, t), E[i]))
                )
                dest = out.setdefault(k, [0] * 31)
                for col, z in enumerate(h):
                    dest[col] += power * w * z
    return {k: h for k, h in out.items() if any(h)}


def positive(Y):
    n = sum(m[1] == 0 for m in Y)
    require(n and all(h[0] > 0 for h in Y.values()), "derivative")
    return n


def check(name, data, record):
    tag, _, scores, *_ = data
    g = cv.arcs(tag)
    require(cv.code(tag) == name and cv.strong(g), "graph")
    V = cv.strict(cv.encode(g), scores)
    G = [[1, *row] for row in V]
    pairs, L, steps, recs = record
    T = unpack(pairs)
    balance(name, g, T)
    for a, W in L:
        require(len(a) == 31 and all(type(x) is int for x in a) and a[0] > 0, "lift")
        require(cv.identity(V, (a[0], a[1:]), W) == 2, "not quadratic")
        G.append(a)
    require([(i, tuple(m), w) for i, m, w in steps] == FIELD[name], "direction")
    Y = diff(T, FIELD[name])
    n = positive(Y)
    compare(Y, G, recs)
    print(
        name,
        len(V),
        len(T),
        len(L),
        sum(len(w) for a, w in L),
        len(Y),
        n,
        sum(len(w) for m, k, w in recs),
    )


def read():
    data = json.loads(lzma.decompress((ROOT / "twins.json.xz").read_bytes()))
    require(set(data) == set(FIELD), "cases")
    return data


if __name__ == "__main__":
    graphs = cv.read()
    for code, record in read().items():
        check(code, graphs[code], record)
