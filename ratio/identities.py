"""Prove the factorizations on all six cycle variables via simplex interpolation."""

from itertools import combinations_with_replacement
from math import prod
from checkr import read, require, old


def target(T, flows):
    sums = []
    for group in T:
        row = [0] * 5
        for tree, ind in group:
            w = prod(flows[e] for e in tree)
            for j, v in enumerate((1,) + ind):
                row[j] += w * v
        sums.append(row)
    Z = sums[0][0]
    require(all(row[0] == Z for row in sums), "mass")
    return [Z] + [row[j] - sums[0][j] for row in sums[1:] for j in range(1, 5)]


def run():
    A, _ = read()
    g = old.census()[535][1]
    C, T = old.data(g)
    count = positive = 0
    for seq in combinations_with_replacement(range(6), 8):
        x = [seq.count(j) for j in range(6)]
        a, b, c, d, z, r = (
            x[0],
            x[1] + x[4],
            x[2] + x[5],
            x[3],
            x[4] + x[5],
            x[1] + x[2],
        )
        R, L, u, M = a + b, c + d, b + c, d + z
        W, H = R + L, a + M
        flows = [R, L, b, a, c, d, W, u, H, M, r, z]
        require(
            flows == [sum(x[k] for k in range(6) if j in C[k]) for j in range(12)],
            "rates",
        )
        positive += int(min(flows) > 0)
        h = target(T, flows)

        def p(i):
            return sum(x * y for x, y in zip(h, A[i], strict=True))

        E = b * d - a * c - z * L
        J = u * z * W * L * (R * r * M - b * b * H)
        require(h[0] == W * R * L * M * H * u**2, "Z")
        require(p(29) == u * a * z * R * r * W * L, "29")
        require(p(33) == u * R * M * (E**2 + z * r * L**2), "33")
        require(p(35) == p(33) - J, "35")
        require(p(52) == u * W * R * H * c * z * (u + d) - J, "52")
        require(p(168) == u * W * R * M * H * c**2 - J, "168")
        require(
            a * p(33) + M * p(35)
            == u * M * (R * H * E**2 + z * L * ((b * H - a * r) ** 2 + a * b * r * W)),
            "first ratio",
        )
        for i, t in [(52, c * z * (u + d)), (168, M * c * c)]:
            require(
                M * p(29) + a * p(i) == a * u * W * H * (R * t + z * L * b * b),
                "other ratio",
            )
        count += 1
    print(
        "simplex grid", count, "positive flows", positive, "boundary", count - positive
    )


if __name__ == "__main__":
    run()
