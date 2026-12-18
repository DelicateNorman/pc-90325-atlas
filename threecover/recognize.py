"""Apply the graph criterion of §§3 and 7. No rates or drives required."""

import json
import sys
from verify import code, require

TESTS = set("1126 1136 1234 1255 1256 1356 1366".split())


def graph(n, edges):
    require(type(n) is int and n > 0, "positive number of vertices required")
    require(
        all(
            len(e) == 2
            and all(type(v) is int and 0 <= v < n for v in e)
            and e[0] != e[1]
            for e in edges
        ),
        "bad arc",
    )
    D = set(map(tuple, edges))
    adj = [set() for _ in range(n)]
    for side in (0, 1):
        nexts = [[] for _ in range(n)]
        for e in D:
            a, b = e[side], e[1 - side]
            nexts[a].append(b)
            adj[a].add(b)
        seen = {0}
        todo = [0]
        while todo:
            for t in nexts[todo.pop()]:
                if t not in seen:
                    seen.add(t)
                    todo.append(t)
        require(len(seen) == n, "not strongly connected")
    return D, adj


def blocks(adj):
    # Iterative depth-first search. Pop the edges of each finished block.
    number = {0: 0}
    low = {0: 0}
    stack = []
    visits = [(0, None, iter(adj[0]))]
    while visits:
        u, p, it = visits[-1]
        v = next(it, None)
        if v is None:
            visits.pop()
            if p is not None:
                low[p] = min(low[p], low[u])
                if low[u] >= number[p]:
                    part = []
                    while not part or part[-1] != (p, u):
                        part.append(stack.pop())
                    yield part
        elif v not in number:
            number[v] = low[v] = len(number)
            stack.append((u, v))
            visits.append((v, u, iter(adj[v])))
        elif v != p and number[v] < number[u]:
            low[u] = min(low[u], number[v])
            stack.append((u, v))


def cover(edges, H=()):
    e = next((e for e in edges if not any(v in H for v in e)), None)
    if e is None:
        return H
    if len(H) == 3:
        return None
    for v in e:
        out = cover(edges, H + (v,))
        if out is not None:
            return out
    return None


def check_block(D, part):
    A = {}
    for a, b in part:
        A.setdefault(a, set()).add(b)
        A.setdefault(b, set()).add(a)
    V = {v for v in A if len(A[v]) >= 3}
    if len(V) <= 6 or len(part) - len(A) + 1 <= 5:
        return set()
    links = set()
    paths = set()
    for u in V:
        for b in A[u]:
            v = u
            ok = True
            while True:
                ok = ok and (v, b) in D
                if b in V:
                    break
                require(len(A[b]) == 2, "broken chain")
                v, b = b, next(iter(A[b] - {v}))
            if u != b:
                links.add(tuple(sorted((u, b))))
                if ok:
                    paths.add((u, b))
    H = cover(links)
    if H is None:
        return None
    if len(H) < 3:
        return set()
    # Every K3,4 must use the entire cover on its three-vertex side.
    cand = {()}
    for v in V - set(H):
        masks = [
            a
            for a in range(1, 7)
            if all(((u, v) if a >> i & 1 else (v, u)) in paths for i, u in enumerate(H))
        ]
        cand |= {tuple(sorted(t + (a,))) for a in masks for t in cand if len(t) < 4}
    return {code(t) for t in cand if len(t) == 4} & TESTS


def classify(n, edges):
    D, A = graph(n, edges)
    left = set()
    outside = 0
    for part in blocks(A):
        L = check_block(D, part)
        if L is None:
            outside += 1
        else:
            left.update(L)
    tag = "outside scope" if outside else ("conditional" if left else "proved")
    return dict(status=tag, tests=sorted(left), uncovered_blocks=outside)


if __name__ == "__main__":
    data = json.load(sys.stdin)
    print(json.dumps(classify(data["n"], data["arcs"])))
