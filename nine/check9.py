"""Nine-test equivalence: integer checks, no optimizer or external data."""

from collections import Counter
from pathlib import Path
import json
import lzma
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "rank5"))
import check as prior  # noqa: E402
from cases import census, require, enc  # noqa: E402
from trees import data, winner  # noqa: E402

TESTS = (286, 488, 531, 533, 534, 535, 548, 554, 557)
NEW = (302, 312, 313, 332)
# Old ID: (target ID, new vertex, images of old vertices).
SPLIT = {
    317: (548, 3, "0152746"),
    321: (557, 3, "0152746"),
    323: (557, 1, "5306472"),
    331: (548, 2, "6745031"),
    349: (488, 2, "5016734"),
}


def split(G, i, item):
    j, a, text = item
    n, g = G[i]
    m, h = G[j]
    p = list(map(int, text))
    require(
        j in TESTS
        and n == 7
        and m == 8
        and len(p) == n
        and sorted(p + [a]) == list(range(m)),
        "split labels",
    )
    require(sum(x == 0 for x, y in g) == sum(y == 0 for x, y in g) == 2, "degree")
    edges = [(p[x], p[y] if y else a) for x, y in g] + [(a, p[0])]
    require(tuple(sorted(edges)) == h, "split arcs")


def counts(T):
    # Count all ordered families by their four nonreference totals.
    C = {(0, 0, 0, 0): 1}
    for choices in T:
        N = Counter()
        for arcs, row in choices:
            for v, w in C.items():
                N[tuple(a + b for a, b in zip(v, row))] += w
        C = N
    return sum(C.values()), len(C), sum(x == 1 for x in C.values())


def compare(g, scores):
    _, T = data(g)
    total, num, unique = counts(T)
    exposed = {winner(T, w) for w in scores}
    require(unique == len(exposed) == len(scores), "family equality")
    return total, num, unique


def read():
    return json.loads(lzma.decompress((ROOT / "more.json.xz").read_bytes()))


def run():
    records, scores = read()
    G = census()
    require(sorted([*TESTS, *NEW, *SPLIT]) == sorted(prior.OPEN), "partition")
    require([row[0] for row in records] == list(NEW), "new records")
    require([row[0] for row in scores] == list(TESTS), "nine records")
    c = Counter()
    for row in records:
        i = row[0]
        require(row[3] == "group", "direct method")
        prior.verify(*G[i], row, c)
    print("four direct", dict(sorted(c.items())))
    for i, item in SPLIT.items():
        split(G, i, item)
    print("splits", [(i, j) for i, (j, a, p) in SPLIT.items()])
    print("id | all families | totals | unique = exposed | arcs")
    for i, sc in scores:
        n, g = G[i]
        print(i, *compare(g, sc), enc(g), sep=" | ")
    print("PASS: 4 more direct, 5 implications, 9 test graphs")


if __name__ == "__main__":
    run()
