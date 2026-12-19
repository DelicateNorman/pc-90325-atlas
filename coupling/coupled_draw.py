"""Rebuild local laws at rational rates, then compare every score winner
to direct enumeration of all rooted trees on the expanded graph."""

from collections import Counter
from itertools import product
from fractions import Fraction as Q
from math import prod
from scipy.optimize import linprog
from sympy import Matrix
from paired import require
from draw import score, trees


def split(a, b, c, d):
    return [Q(a, a + b), Q(c, c + d), Q(a, a + c), Q(b, b + d)]


def laws(A, B, x, h, cap):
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
            col.append(int(m < 2 and u == 0))
            for low in range(1 + int(m == 2)):
                record = col + [low, low * int(u == 0), low * int(v == 0)]
                if cap:
                    for code in [(0, 1), (1, 0), (1, 1)]:
                        record.append(
                            ((x[0] + h) * int(m == 1) - x[0] * int(m == 3))
                            * int(mark == code)
                        )
                outcomes.append((7 - low if m == 2 else m, (u, v, c, d)))
                columns.append(record)
    target = [R, T, Z, cycle, G * r, R * s, Z * s]
    for a, g, idx in ((p, r, s), (q, 1 - r, 1 - s)):
        target.extend(
            [(R + T) * a, (T + Z + cycle) * a, G * (1 - a) * (1 - g), R * a * (1 - idx)]
        )
    scale = Q(h, h + x[-1])
    target.extend(
        [(R + T) * r, Z * (1 - scale), Z * (1 - scale) * r, Z * (1 - scale) * s]
    )
    if cap:
        target.extend([0] * 3)
        for j in range(3):
            columns.append(
                [-int(l0 == len(target) - 1 - j) for l0 in range(len(target))]
            )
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
    dist = [Counter() for _ in range(8)]
    for j, w in zip(support, coef):
        if j < len(outcomes):
            m, t = outcomes[j]
            val = Q(int(w.p), int(w.q))
            if m >= 6:
                dist[2][t] += val / Z
                dist[m][t] += val / (Z * (scale if m == 7 else 1 - scale))
            else:
                dist[m][t] += val / target[m]
    for idx in (0, 1):
        for i, z in enumerate((s if idx else r, 1 - s if idx else 1 - r)):
            if not z:
                continue
            free = (q, p)[i]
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


def joint(ids, D, i, x, h, couple):
    j = (i + 1) % 3
    if not couple or len(D[j]) < 8:
        for out in product(*(D[k][m].items() for k, m in enumerate(ids))):
            states, probs = zip(*out)
            yield states, prod(probs)
        return

    def marks(dist):
        freq = Counter()
        for state, w in dist.items():
            freq[state[2:]] += w
        return freq

    P = marks(D[i][1])
    Q0 = marks(D[i][3])
    lam = Q(h, h + x[i])
    require(all(P[k] >= lam * Q0[k] for k in Q0), "domination")
    for a, pa in D[i][1].items():
        w = lam * Q0[a[2:]] / P[a[2:]]
        for event, weight in [(7, w), (6, 1 - w)]:
            if not weight:
                continue
            for (b, pb), (c, pc) in product(D[j][event].items(), D[i - 1][4].items()):
                row = [None] * 3
                row[i], row[j], row[i - 1] = a, b, c
                yield row, pa * pb * pc * weight


def check(x, h, ratios, wrong=False):
    widths = [2 if row else 1 for row in ratios]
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
            D.append(table)
        else:
            r, s = ratios[i]
            t = Q(h, x[k])
            require(
                0 < s <= r < 1
                and (
                    widths[j] == 1 or x[i] >= x[k] or (r - s) / (1 - r) <= t * (1 + t)
                ),
                "hypotheses",
            )
            A = [a * r, a * (1 - r)]
            B = [b * s, b * (1 - s)]
            D.append(laws(A, B, x[i:] + x[:i], h, widths[j] == 2))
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
        for states, prob in joint(ids, D, i, x, h, idx == 1 and not wrong):
            pr = w * prob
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
    require(
        mass == sum(x[i] * x[i - 1] + h * x[i] for i in range(3)) + h * h, "mass check"
    )
    print(x, h, widths, sum(map(len, T)), count, n * len(E), flush=True)


if __name__ == "__main__":
    A = Q(2, 3), Q(1, 5)
    B = Q(13, 14), Q(1, 13)
    C = Q(99, 100), Q(1, 10000)
    D = Q(3, 4), Q(1, 4)
    tests = [
        ([1, 3, 5], 5, [A, B, C]),
        ([1, 13, 7], 51, [B, A, D]),
        ([2, 1, 3], 3, [D, A, B]),
        ([1, 2, 2], 2, [C, None, B]),
        ([1, 3, 5], 13, [None, B, C]),
        ([1, 2, 3], 90, [C, B, A]),
    ]
    bad = 0
    for args in tests:
        check(*args)
        try:
            check(*args, wrong=True)
        except ValueError as exc:
            require(
                isinstance(exc.args[0], tuple) and len(exc.args[0]) == 6, "unexpected"
            )
            bad += 1
    print("independent laws failing", bad)
