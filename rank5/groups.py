"""Local groups, disjoint supports, no repeated products."""

from itertools import combinations_with_replacement, combinations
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


def buckets(M, block, joint):
    d = {}
    for a, b in combinations_with_replacement(block, 2):
        key = tuple(sorted(M[a] + M[b])) if joint else (a, b)
        d.setdefault(key, []).append((a, b))
    for i, L in enumerate(d.values()):
        for k in range(len(L), 0, -1):
            for pairs in combinations(L, k):
                yield i, pairs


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
    for block, entries, *mode in groups:
        require(mode in ([], ["joint"]), "block mode")
        distinct(block, missing)
        require(block, "empty block")
        missing.difference_update(block)
        edges = set()
        owner = {}
        for (bucket, pairs), proof in zip(
            buckets(M, block, bool(mode)), entries, strict=True
        ):
            m, n = pairs[0]
            active = (
                sorted({x for p in pairs for x in p})
                if mode
                else list(dict.fromkeys([m, n]))
            )
            F = base + [residual(G[j]) for j in active] + [gap(G[j]) for j in extra]
            # Count a product only once across mutually exclusive sign branches.
            union = set()

            def test(H, code):
                if code[0] == "s":
                    _, idx, left, right = code
                    require(type(idx) is int and 0 <= idx < len(V[0]), "sign index")
                    col = tuple(int(t == idx + 1) for t in range(len(G[m])))
                    counts["sign splits"] += 1
                    test(H + [col], left)
                    test(H + [tuple(-x for x in col)], right)
                    return
                links, terms = code
                leaf_edges = set()
                validate(
                    pairs, M, G, H, regular, leaf_edges, links, terms, counts, check
                )
                union.update(leaf_edges)

            test(F, proof)
            for edge in union:
                require(
                    owner.setdefault(edge, bucket) == bucket, "shared between buckets"
                )
            edges.update(union)
        touched = parts(edges)
        require(touched.isdisjoint(used), "overlapping supports")
        used.update(touched)
    require(not missing, "incomplete")


def validate(pairs, M, G, F, regular, edges, links, terms, counts, check):
    m, n = pairs[0]
    counts["joint" if len(pairs) > 1 else ("cross" if m != n else "diagonal")] += 1
    if not links:
        counts["exclusion"] += 1
    for a, b in links:
        distinct([a, b], regular)
        require(a < b and (a, b) not in edges, "reused product")
        require(sorted(M[a] + M[b]) == sorted(M[m] + M[n]), "degree")
        edges.add((a, b))
        counts["products"] += 1
    check(F, G, pairs, links, terms)
