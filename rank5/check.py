"""Order-five independent cycle bound: verify the stated complement of 18 graphs."""

from collections import Counter
from pathlib import Path
import json
import lzma
from cases import require, census, enc, rankbad
from trees import data, coefficients, covers, winner
from charts import block, larger
from groups import inspect
import matrix

ROOT = Path(__file__).resolve().parent


def read():
    return json.loads(lzma.decompress((ROOT / "five.json.xz").read_bytes()))


def verify(n, g, r, c):
    i, name, scores, kind, p = r
    require(enc(g) == name, "graph order")
    if kind == "tail":
        require(p == rankbad(n, g) and p > 0, "mask")
        c["tail"] += 1
        return
    C, T = data(g)
    V = [winner(T, w) for w in scores]
    require(len(V) > 0 and len(V) == len(set(V)), "vertices")
    if kind == "matrix":
        matrix.inspect(C, T, V, p, c)
        c["matrix"] += 1
        return
    require(kind == "group", "method")
    for s, op, leaves in p:
        block(s, range(len(C)))
        K = coefficients(T, C, s)
        if not op:
            maps = [K]
        else:
            tag, a, b, lft, rgt = op
            require(
                tag == "b"
                and type(a) is type(b) is int
                and a in s
                and b in s
                and a != b
                and lft == rgt == [],
                "subdivision",
            )
            maps = [larger(K, a, b), larger(K, b, a)]
            c["splits"] += 1
        require(K, "zero polynomial")
        for T1, leaf in zip(maps, leaves, strict=True):
            inspect(T1, V, leaf, c)
        c["group cells"] += 1
    require(covers(C, [s for s, _, _ in p]), "cover")
    c["group"] += 1


OPEN = {
    286,
    302,
    312,
    313,
    317,
    321,
    323,
    331,
    332,
    349,
    488,
    531,
    533,
    534,
    535,
    548,
    554,
    557,
}


def index(G, table):
    lines = ["id | n | arcs | proof"]
    for i, (n, g) in enumerate(G):
        proof = table.get(i, "?")
        lines.append(f"{i} | {n} | {enc(g)} | {proof}")
    return "\n".join(lines) + "\n"


def verify_paths(G, ids):
    for i in ids:
        if i < 366:
            paths = "01 03 04 51 53 54 621 63 64"
        elif i == 488:
            paths = "03 014 025 63 64 65 73 74 75"
        else:
            paths = "01 02 03 41 42 473 51 562 53"
        n, g = G[i]
        edges = {frozenset(e) for e in g}
        words = [list(map(int, p)) for p in paths.split()]
        a = {w[0] for w in words}
        b = {w[-1] for w in words}
        require(len(a) == len(b) == 3 and not a & b, "sides")
        require({(w[0], w[-1]) for w in words} == {(x, y) for x in a for y in b}, "K33")
        inside = [x for w in words for x in w[1:-1]]
        require(
            len(inside) == len(set(inside)) and not (a | b) & set(inside), "disjoint"
        )
        require(
            all(frozenset(e) in edges for w in words for e in zip(w, w[1:])), "path"
        )


def main():
    c = Counter()
    G = census()
    usable = set()
    table = {}
    for r in read():
        i = r[0]
        require(type(i) is int and 0 <= i < len(G) and i not in usable, "id")
        verify(*G[i], r, c)
        usable.add(i)
        table[i] = r[3]
    print("methods", dict(sorted(c.items())))
    unclassified = set(range(len(G))) - usable
    print("unclassified", len(unclassified), sorted(unclassified))
    require(unclassified == OPEN, "scope")
    require((ROOT / "index.txt").read_text() == index(G, table), "table")
    require(c["tail"] == 2 and c["matrix"] == 162 and c["group"] == 376, "counts")
    verify_paths(G, unclassified)
    print("PASS: 538 direct types, two tail exclusions, 18 unclassified")


if __name__ == "__main__":
    main()
