"""Local groups, disjoint supports, no repeated products."""

from itertools import combinations_with_replacement
from cases import require
from identity import verify
from quartic import check_products, gap, residual


def distinct(seq, allowed):
    require(
        type(seq) is list
        and all(type(i) is int and i in allowed for i in seq)
        and len(set(seq)) == len(seq),
        "index set",
    )


def parts(edges):
    adj = {}
    for a, b in edges:
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    colors = {}
    for a in adj:
        if a in colors:
            continue
        colors[a] = 1
        todo = [a]
        while todo:
            x = todo.pop()
            for y in adj[x]:
                if y not in colors:
                    colors[y] = -colors[x]
                    todo.append(y)
                require(colors[y] != colors[x], "odd cycle")
    return set(colors)


def inspect(T, V, leaf, counts, check=check_products):
    wit, extra, groups = leaf
    M = sorted(T)
    G = [T[k] for k in M]
    require(len(wit) == len(M), "length")
    regular = {i for i, w in enumerate(wit) if w is not None}
    for i in regular:
        counts[verify(G[i], V, wit[i])] += 1
    distinct(extra, regular)
    base = [(1,) + tuple(-x for x in v) for v in V]
    missing = set(range(len(G))) - regular
    counts["special"] += len(missing)
    counts["groups"] += len(groups)
    counts["leaves"] += 1
    used = set()
    for block, entries in groups:
        distinct(block, missing)
        require(block, "empty block")
        missing.difference_update(block)
        edges = set()
        for (m, n), (links, terms) in zip(
            combinations_with_replacement(block, 2), entries, strict=True
        ):
            validate(
                m, n, M, G, extra, base, regular, edges, links, terms, counts, check
            )
        touched = parts(edges)
        require(touched.isdisjoint(used), "overlapping supports")
        used.update(touched)
    require(not missing, "incomplete")


def validate(m, n, M, G, extra, base, regular, edges, links, terms, counts, check):
    F = (
        base
        + [residual(G[j]) for j in ([m] if m == n else [m, n])]
        + [gap(G[j]) for j in extra]
    )
    counts["cross" if m != n else "diagonal"] += 1
    if not links:
        counts["exclusion"] += 1
    for a, b in links:
        distinct([a, b], regular)
        require(a < b and (a, b) not in edges, "reused product")
        require(sorted(M[a] + M[b]) == sorted(M[m] + M[n]), "degree")
        edges.add((a, b))
        counts["products"] += 1
    check(F, G, m, n, links, terms)
