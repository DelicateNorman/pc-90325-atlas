"""Challenge the coefficient checks and orientation inventory."""

from collections import Counter
from verify import arcs, encode, read, coeff, identity, expand, strict, require


def run():
    count = Counter()

    def reject(label, expected, test):
        try:
            test()
        except ValueError as exc:
            require(str(exc) == expected, (label, exc))
            count[label] += 1
        else:
            raise RuntimeError(label)

    for tag, C, scores, omit, rules in read().values():
        g = arcs(tag)
        trees = encode(g)
        reject("zero", "tie", lambda: strict(trees, [[0] * 5]))
        reject("duplicate", "duplicate", lambda: strict(trees, [scores[0]] * 2))
        if not C:
            continue
        F = strict(trees, scores)
        T = expand(trees, C)
        reject("cycles", "cycles", lambda: coeff("", g, trees, F, C[:-1], omit, rules))
        reject(
            "omitted",
            "missing",
            lambda: coeff(
                "1336" if omit is not None else "", g, trees, F, C, omit, rules[:-1]
            ),
        )
        if omit is not None:
            reject(
                "wrong face",
                "monomial",
                lambda: coeff("1336", g, trees, F, C, 4, rules),
            )
        for key, W in rules:
            q = T[tuple(key)]
            reject(
                "weight", "weight", lambda: identity(F, q, [W[0][:-1] + [0]] + W[1:])
            )
            k, z = q
            if len(W[0]) == 2:
                reject(
                    "linear target",
                    "identity",
                    lambda: identity(F, (k, (z[0] + 1,) + z[1:]), W),
                )
            else:
                # Large shift makes every factor at the first coordinate strictly positive.
                reject(
                    "quadratic target",
                    "identity",
                    lambda: identity(F, (k, (-k - 1,) + z[1:]), W),
                )
    print("rejected", sum(count.values()), dict(count))


if __name__ == "__main__":
    run()
