"""Local changes of cycle coordinates on the nonnegative orthant."""

from itertools import product
from cases import require


def collect(terms):
    table = {}
    for key, h in terms:
        key = tuple(sorted(key))
        if key not in table:
            table[key] = h
        else:
            table[key] = tuple(a + b for a, b in zip(table[key], h, strict=True))
    return table


def larger(T, i, j):
    # t_i=u_i+u_j, t_j=u_j. Expand a repeated factor repeatedly.
    return collect(
        (m, h)
        for key, h in T.items()
        for m in product(*[(i, j) if v == i else (v,) for v in key])
    )


def block(s, limit):
    require(
        type(s) is list
        and s
        and all(type(i) is int and i in limit for i in s)
        and sorted(set(s)) == s,
        "cycle set",
    )


def leaves(T, s, operation, stats):
    require(type(operation) is list, "operation")
    if not operation:
        stats["leaves"] += 1
        stats["terms"] += len(T)
        yield from T.values()
    elif operation[0] == "b":
        _, i, j, left, right = operation
        require(type(i) is type(j) is int and i != j and i in s and j in s, "split")
        stats["cuts"] += 1
        yield from leaves(larger(T, i, j), s, left, stats)
        yield from leaves(larger(T, j, i), s, right, stats)
    else:
        kind, w, child = operation
        require(kind == "r", "multiplier")
        block(w, s)
        stats["products"] += 1
        yield from leaves(
            collect((m + (i,), v) for m, v in T.items() for i in w), s, child, stats
        )
