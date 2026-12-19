"""Apply the strengthened three-vertex-cover criterion."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "threecover"))
from recognize import graph, blocks, cover


def in_scope(part):
    neighbors = {}
    for x, y in part:
        neighbors.setdefault(x, set()).add(y)
        neighbors.setdefault(y, set()).add(x)
    V = {x for x in neighbors if len(neighbors[x]) >= 3}
    if len(V) <= 6 or len(part) - len(neighbors) + 1 <= 5:
        return True
    J = set()
    for start in V:
        for x in neighbors[start]:
            prev = start
            while x not in V:
                (other,) = neighbors[x] - {prev}
                prev, x = x, other
            if x != start:
                J.add(tuple(sorted((start, x))))
    return cover(J) is not None


def classify(n, edges):
    _, adj = graph(n, edges)
    outside = sum(not in_scope(part) for part in blocks(adj))
    return dict(
        status="outside scope" if outside else "proved", uncovered_blocks=outside
    )


if __name__ == "__main__":
    data = json.load(sys.stdin)
    print(json.dumps(classify(data["n"], data["arcs"])))
