"""Exhaustive verification through five states or four independent cycles."""

from net import cases, data
from cone import check, hull, exposed, pairs

SPECIAL = "01 04 12 13 20 24 30 43"
SIX = "01 02 14 15 24 30 35 43 52"
RELATIONS = {
    "01 04 12 20 24 30 31 43": ((3, 4), (0, 1, 2)),
    "01 02 12 24 30 31 40 43": ((0, 4), (1, 2)),
    "01 02 12 13 24 30 40 43": ((2, 3), (1, 4)),
    "01 02 12 14 25 30 43 53 54": ((2, 3), (1, 4)),
    "01 02 14 25 30 42 43 51 53": ((3, 4), (0, 1, 2)),
}


def shifts(name, z, k, h):
    if name == SPECIAL and z == (0, 1, 2, 3):
        check(k == 4 and h == ((0, 2, 1), (0, 0, 1), (0, 0, 0), (1, 3, 2), (3, 1, 2)))
        spec = [
            ((4,), [(-1, 0, 0), (-1, 0, 1)]),
            ((3,), [(1, 0, -1), (0, 1, -1)]),
            ((3, 4), [(-1, 0, 0), (1, 1, -1)]),
        ]
    elif name == SIX and z == (0, 1, 1, 2, 3):
        check(k == 7)
        spec = [((2,), [(1, -1, 0), (0, -1, 1)]), ((5,), [(1, -1, 0), (0, 1, -1)])]
    elif name == SIX and z == (0, 1, 2, 2, 3):
        check(k == 8)
        spec = [
            ((2,), [(0, -1, 0), (0, -1, 1)]),
            ((5,), [(1, 0, 0), (0, 1, -1)]),
            ((2, 5), [(0, -1, 0), (1, 0, 0)]),
        ]
    else:
        return
    for rows, vs in spec:
        for v in vs:
            yield tuple(
                tuple(x + (a if i in rows else 0) for x, a in zip(r, v, strict=True))
                for i, r in enumerate(h)
            )


def test(n, g):
    name = " ".join(str(u) + str(v) for u, v in g)
    rows, C, H = data(n, g)
    A = exposed(rows)
    rank, size, ev = hull(sorted(A))
    forbidden = set()
    if name in RELATIONS:
        left, right = RELATIONS[name]
        check(
            sorted(e for j in left for e in C[j])
            == sorted(e for j in right for e in C[j])
        )
        forbidden = set(left)
    margins = {}
    dropped = 0
    special = 0
    for z, (k, h) in H.items():
        if forbidden and forbidden <= set(z):
            dropped += 1
            continue
        exp = tuple(z.count(j) for j in range(len(C)))
        adjusted = list(shifts(name, z, k, h))
        if adjusted:
            check(min(ev((k,) + sum(h, ()))) < 0)
            for M in adjusted:
                check(min(ev((k,) + sum(M, ()))) >= 0, "shift outside cone")
                special += 1
        else:
            margins[exp] = ev((k,) + sum(h, ()))
    check(special == 6 * (name == SPECIAL) + 10 * (name == SIX))
    squares = 0
    for j in range(size):
        D = {z: 2 * v[j] for z, v in margins.items()}
        ans = pairs(D)
        check(ans is not None, (name, j, D))
        for y, z, w in ans:
            check(tuple(a + b for a, b in zip(y, w)) == tuple(2 * a for a in z))
            D[y] -= 1
            D[w] -= 1
            D[z] += 2
        check(min(D.values()) >= 0)
        squares += len(ans)
    print(
        f"{name:23s}  {len(A):2d} {rank:2d} {size:2d} {len(H):2d} {dropped:2d} {squares:2d} {special:2d}"
    )
    return H, A


if __name__ == "__main__":
    print("graph                     D  r  f  M  X  P  S")
    for n in range(2, 7):
        G = [g for g in cases(n) if n <= 5 or len(g) <= 9]
        check(len(G) == [0, 0, 1, 12, 11][n - 2])
        for g in G:
            test(n, g)
    print("PASS: complete reduced census, spans, dual cones, squares and shifts")
