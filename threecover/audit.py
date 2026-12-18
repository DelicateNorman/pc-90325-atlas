"""Alternate orientation census, all 12 totals and directed cofactors."""

from collections import Counter
from itertools import product, combinations, permutations, combinations_with_replacement
from math import prod
from flint import fmpz_mpoly_ctx
import verify as v
from verify import require


def labels():
    counts = Counter()
    for bits in product(range(2), repeat=12):
        masks = [sum(bits[3 * j + i] << i for i in range(3)) for j in range(4)]
        if not all(0 < a < 7 for a in masks):
            continue
        if (
            min(sum(bits[i::3]) for i in (0, 1, 2)) == 0
            or max(sum(bits[i::3]) for i in (0, 1, 2)) == 4
        ):
            continue
        code = min(
            tuple(
                sorted(
                    sum(bits[3 * j + i] * (1 << k) for k, i in enumerate(p))
                    for j in range(4)
                )
            )
            for p in permutations(range(3))
        )
        counts["".join(map(str, code))] += 1
    return counts


def full(g, scores):
    A = [[] for _ in range(7)]
    for t in combinations(range(12), 6):
        succ = {g[k][0]: g[k][1] for k in t}
        if len(succ) != 6:
            continue
        (r,) = set(range(7)) - set(succ)
        succ[r] = r
        for _ in range(3):
            succ = {a: succ[b] for a, b in succ.items()}
        if all(x == r for x in succ.values()):
            A[r].append(t)
    powers = [[sum(8**i for i in t) for t in row] for row in A]
    left = Counter(map(sum, product(*powers[:3])))
    right = Counter(map(sum, product(*powers[3:])))
    U = Counter()
    for i, f in left.items():
        for j, h in right.items():
            U[i + j] += f * h
    hits = set()
    E = [k for k, (a, b) in enumerate(g) if b != min(z for x, z in g if x == a)]
    for score in scores:
        vals = dict(zip(E, score, strict=True))
        tops = []
        for row in A:
            pairs = sorted((sum(vals.get(i, 0) for i in t), t) for t in row)
            require(len(row) == 1 or pairs[-1][0] > pairs[-2][0], "tie")
            tops.extend(pairs[-1][1])
        hits.add(sum(8**i for i in tops))
    require({k for k, c in U.items() if c == 1} == hits, "12-count set")
    require(sum(U.values()) == prod(map(len, A)), "counts")
    return sum(U.values()), len(U), len(hits)


def determinant(M, unit):
    # Append rows successively; sign by inversions of the column order.
    memo = {0: unit}
    for row in M:
        more = Counter()
        for mask, m in memo.items():
            for j, a in enumerate(row):
                if not a or mask >> j & 1:
                    continue
                z = mask | 1 << j
                sign = (-1) ** ((mask >> (j + 1)).bit_count())
                more[z] += sign * m * a
        memo = more
    return memo[63]


def cofactors(g, C):
    ring = fmpz_mpoly_ctx.get(tuple("abcdef"))
    X = ring.gens()
    chord = [i for i, (a, b) in enumerate(g) if b > min(y for x, y in g if a == x)]
    D = []
    for r in range(7):
        R = []
        for h in [-1] + chord:
            A = [[0] * 7 for _ in range(7)]
            for i, (a, b) in enumerate(g):
                z = sum(X[j] for j, c in enumerate(C) if i in c)
                if i == h:
                    z = 2 * z
                A[a][a] += z
                A[a][b] -= z
            F = [row[:r] + row[r + 1 :] for row in A[:r] + A[r + 1 :]]
            det = determinant(F, ring.constant(1))
            R.append(det if h < 0 else det - R[0])
        D.append(R)
    mass = D[0][0]
    require(all(r[0] == mass for r in D), "cofactors")
    Y = [mass] + [x - y for row in D[1:] for x, y in zip(row[1:], D[0][1:])]
    A = [w.to_dict() for w in Y]
    keys = set().union(*A)
    return {
        tuple(j for j, k in enumerate(m) for _ in range(int(k))): (
            int(A[0][m]),
            tuple(int(a.get(m, 0)) for a in A[1:]),
        )
        for m in keys
    }


def polar(V, target, w):
    k, h = target
    used = {i for row in w for i in row[:-1]}
    D = {i: [k * a - b for a, b in zip(V[i], h)] for i in used}
    if len(w[0]) == 2:
        require(all(sum(z * D[i][j] for i, z in w) == 0 for j in range(30)), "linear")
        return 0

    def basis(n):
        for i, j in combinations_with_replacement(range(n), 2):
            yield sorted({i, j})

    n = 0
    for rows, cols in product(basis(6), basis(5)):
        X = {i: sum(d[r * 5 + c] for r, c in product(rows, cols)) for i, d in D.items()}
        require(sum(z * X[i] * X[j] for i, j, z in w) == 0, "polarization")
        n += 1
    return n


def run():
    A = v.census()
    require(labels() == A, "labels")
    checks = 0
    print("orientations", sum(A.values()))
    for name, (tag, C, scores, omit, W) in sorted(v.read().items()):
        g = sorted(
            (i, j) if tag[j - 3] & (1 << i) else (j, i)
            for i, j in product(range(3), range(3, 7))
        )
        report = full(g, scores)
        R = v.encode(g)
        require((len(scores),) == report[2:] and v.unique(R) == report[1:], "counts")
        print(name, *report, flush=True)
        if C:
            T = cofactors(g, C)
            require(T == v.expand(R, C), "cofactor polynomials")
            V = v.strict(R, scores)
            for m, w in W:
                checks += polar(V, T[tuple(m)], w)
            if omit is not None:
                missing = set(range(12)) - set().union(
                    *(set(c) for i, c in enumerate(C) if i != omit)
                )
                require([g[e] for e in missing] == [(6, 2)], "private arc")
    print("polarization points", checks)


if __name__ == "__main__":
    run()
