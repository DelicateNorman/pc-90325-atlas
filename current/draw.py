"""Rebuild local laws at rational rates, then compare every score winner
to direct enumeration of all rooted trees on the expanded graph."""

from collections import Counter
from itertools import product
from fractions import Fraction as Q
from math import prod
from scipy.optimize import linprog
from sympy import Matrix
from verify import require


def split(a, b, c, d):
    return [Q(a, a + b), Q(c, c + d), Q(a, a + c), Q(b, b + d)]


def laws(A, B, x, h, box):
    r, s, p, q = split(*A, *B)
    R, T, Z, cycle = (x[0] * x[-1], x[0] * h, x[-1] * h, h * h)
    G = R + T + Z + cycle
    outcomes = []
    columns = []
    for m in range(4):
        for u, v, c, d in product((0, 1), repeat=4):
            mark = (c, d)
            if m == 0 and not mark[u] and mark[v]:
                continue
            if m in (1, 3) and not mark[u]:
                continue
            if m == 2 and mark[v]:
                continue
            col = [int(m == idx) for idx in range(4)]
            col.extend([int(u == 0), int(m == 0 and v == 0), int(m == 2 and v == 0)])
            for j, y in enumerate(mark):
                col.extend(
                    [
                        int(m not in (2, 3)) * y,
                        int(m != 0) * y,
                        int(j != u) * (1 - y),
                        int(m == 0 and j != v) * y,
                    ]
                )
            if box:
                col.extend(
                    [
                        (cycle * (m == 2) - Z * (m == 3)) * (u == 0),
                        (m in (1, 3)) * c,
                        (m in (1, 3)) * d,
                    ]
                )
            else:
                col.append(int(m < 2 and u == 0))
            outcomes.append((m, (u, v, c, d)))
            columns.append(col)
    target = [R, T, Z, cycle, G * r, R * s, Z * s]
    for a, g, idx in ((p, r, s), (q, 1 - r, 1 - s)):
        target.extend(
            [(R + T) * a, (T + Z + cycle) * a, G * (1 - a) * (1 - g), R * a * (1 - idx)]
        )
    if box:
        target.extend([0, (T + cycle) * r, (T + cycle) * (1 - r)])
        for k in (1, 2):
            col = [0] * len(target)
            col[-k] = -1
            columns.append(col)
    else:
        target.append((R + T) * r)
    # Use the numerical optimizer only to choose a small subset of columns.
    result = linprog(
        [0] * len(columns),
        A_eq=list(zip(*columns)),
        b_eq=list(map(float, target)),
        options={"threads": 1},
    )
    require(result.success, "support")
    support = [k for k, y in enumerate(result.x) if y > 1e-10]
    M = Matrix([columns[k] for k in support]).T
    y = Matrix(target)
    coef = M.gauss_jordan_solve(y)[0]
    require(M * coef == y and all(a > 0 for a in coef), "rational support")
    dist = [Counter() for _ in range(6)]
    for j, w in zip(support, coef):
        if j < len(outcomes):
            m, t = outcomes[j]
            dist[m][t] += Q(int(w.p), int(w.q)) / target[m]
    for idx in (0, 1):
        if box:
            side = (2,) if idx else (1, 3)
            means = [
                sum(target[m] * y * t[k] for m in side for t, y in dist[m].items())
                / sum(target[m] for m in side)
                for k in (2, 3)
            ]
        for i, z in enumerate((s if idx else r, 1 - s if idx else 1 - r)):
            if not z:
                continue
            free = (means[1 - i] - int(idx == 0) * (1 - z)) / z if box else (q, p)[i]
            for w, b in enumerate((1 - free, free)):
                t = [i, i, 0, 0]
                t[2 + i] = 1 - idx
                t[3 - i] = w
                if b:
                    dist[4 + idx][tuple(t)] += b * z
    require(
        all(sum(row.values()) == 1 and min(row.values()) >= 0 for row in dist), "mass"
    )
    return dist


def trees(E, n, r):
    for t in product(
        *[[k for k, (u, v) in enumerate(E) if u == i] for i in range(n) if i != r]
    ):
        seen = {r}
        for _ in range(n):
            seen.update(E[k][0] for k in t if E[k][1] in seen)
        if len(seen) == n:
            yield t


def score(widths, M, a, rows):
    # Each hub has a first and a second destination. The switching hub
    # has a smaller penalty than either other hub.
    g = {(i, j): -8 for i in range(3) for j in range(3) if i != j}
    phi = [0] * 3
    if M == 3:
        for i in range(3):
            g[i, (i + 2) % 3] = 0
    else:
        i = a
        j = (i + 1) % 3
        k = (i + 2) % 3
        if M == 0 and not rows[i][2 + rows[i][0]]:
            j, k = k, j
        g[i, j] = g[j, i] = 0
        g[i, k] = phi[k] = -4
        g[k, j if M else i] = 0
    out = []
    for i, (u, v, c, d) in enumerate(rows):
        j = (i + 1) % 3
        k = (i + 2) % 3
        b, g0 = g[j, i] + phi[j], g[k, i] + phi[k]
        for idx in range(widths[i]):
            mark = (c, d)[idx]
            z = b if u == idx else -40
            w = g0 if v == idx else -40
            if mark and z <= w:
                z = w + 1
            if not mark and w <= z:
                w = z + 1
            require(
                (z == b if u == idx else z < b) and (w == g0 if v == idx else w < g0),
                "adjusted scores",
            )
            out.extend([z - phi[j], w - phi[k], 0])
    return out


def check(x, h, ratios, wrong=False):
    widths = [2 if row else 1 for row in ratios]
    box = widths.count(2) > 1
    E = []
    q = []
    D = []
    n = 3
    for i, w in enumerate(widths):
        j = (i + 1) % 3
        k = (i + 2) % 3
        a = x[i] + h
        b = x[k]
        if w == 1:
            A = [a]
            B = [b]
            table = [{(0, 0, idx in (1, 3, 4), 0): Q(1)} for idx in range(6)]
            table[0] = {(0, 0, 1, 0): Q(a - h, a + b), (0, 0, 0, 0): Q(b + h, a + b)}
            if wrong:
                table[0] = {(0, 0, 1, 0): Q(a, a + b), (0, 0, 0, 0): Q(b, a + b)}
            D.append(table)
        else:
            r, s = ratios[i]
            A = [a * r, a * (1 - r)]
            B = [b * s, b * (1 - s)]
            D.append(laws(A, B, x[i:] + x[:i], h, box))
        for f, g in zip(A, B):
            E.extend([(j, n), (k, n), (n, i)])
            q.extend([f, g, f + g])
            n += 1
    T = [list(trees(E, n, i)) for i in range(n)]

    def total(t):
        return prod(q[k] for k in t)

    exact = []
    for row in T:
        b = Counter()
        for t in row:
            b.update({k: total(t) for k in t})
        m = sum(map(total, row))
        exact.append([Q(b[j], m) for j in range(len(E))])
    mass = 0
    count = 0
    obs = [Counter() for _ in T]
    modes = [
        (idx, i, x[i] * (h if idx else x[i - 1])) for i in range(3) for idx in (0, 1)
    ] + [(3, 0, h * h)]
    for idx, i, w in modes:
        ids = [3, 3, 3]
        if idx != 3:
            ids[i], ids[(i + 1) % 3], ids[i - 1] = idx, 2 if idx else 5, 4
        for out in product(*(D[j][k].items() for j, k in enumerate(ids))):
            states, probs = zip(*out)
            pr = w * prod(probs)
            sc = score(widths, idx, i, states)
            count += 1
            mass += pr
            for r, row in enumerate(T):
                val = [sum(sc[k] for k in t) for t in row]
                top = max(val)
                require(val.count(top) == 1, "tie")
                obs[r].update({k: pr for k in row[val.index(top)]})
    for r, row in enumerate(exact):
        for j, y in enumerate(row):
            require(y * mass == obs[r][j], (x, h, r, E[j], y, obs[r][j] / mass))
    print(x, h, widths, sum(map(len, T)), count, n * len(E), flush=True)


if __name__ == "__main__":
    A = Q(5, 7), Q(1, 3)
    B = Q(13, 14), Q(1, 13)
    C = Q(3, 5), Q(3, 5)
    check([1, 1, 1], 2, [A, B, C])
    check([3, 8, 2], 4, [B, A, (Q(1, 4), Q(1, 5))])
    check([11, 5, 9], 1, [C, A, B])
    check([1, 2, 3], 35, [A, None, None])
    check([7, 2, 1], 22, [None, B, None])
    check([1, 1, 1], 3, [None, None, (Q(99, 100), Q(1, 100))])
    for idx in range(3):
        z = [None] * 3
        z[idx] = A
        try:
            check([1, 2, 3], 35, z, wrong=True)
        except ValueError as e:
            require(
                isinstance(e.args[0], tuple) and len(e.args[0]) == 6, "unexpected error"
            )
        else:
            raise ValueError("incorrect singleton choice accepted")
    print("uncorrected singleton choices rejected", 3)
