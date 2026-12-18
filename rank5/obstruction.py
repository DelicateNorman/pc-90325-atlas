"""Find explicit subdivisions of K3,3 by suppressing internal vertices."""

from itertools import combinations, product
from check import census, OPEN


def witness(n, g):
    for h in combinations(g, n + 3):
        adj = [set() for _ in range(n)]
        for a, b in h:
            adj[a].add(b)
            adj[b].add(a)
        core = [i for i, row in enumerate(adj) if len(row) == 3]
        if len(core) != 6 or min(map(len, adj)) != 2:
            continue
        paths = {}
        for i in core:
            for j in adj[i]:
                p = [i, j]
                while len(adj[p[-1]]) == 2:
                    u, v = p[-2:]
                    p.append(next(iter(adj[v] - {u})))
                paths[i, p[-1]] = p
        for left in combinations(core, 3):
            right = sorted(set(core) - set(left))
            if all((x, y) in paths for x, y in product(left, right)):
                return " ".join(
                    "".join(map(str, paths[x, y])) for x, y in product(left, right)
                )


if __name__ == "__main__":
    G = census()
    for i in sorted(OPEN):
        print(i, witness(*G[i]))
