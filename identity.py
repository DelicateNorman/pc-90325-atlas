"""Integer verification, with no tolerance and no inferred weights."""

from cases import require


def pair(a, b, n):
    return min(a, b) * n + max(a, b)


# Coefficient bucket for the product of the a-th and b-th flattened entries.
KEY = [
    [16 * pair(a // 4, b // 4, 5) + pair(a % 4, b % 4, 4) for b in range(20)]
    for a in range(20)
]


def verify(H, V, witness):
    require(type(witness) is list and witness, "empty witness")
    n = len(witness[0])
    require(n in [2, 3], "arity")
    D = {}
    for t in witness:
        require(
            type(t) is list
            and len(t) == n
            and all(type(z) is int for z in t)
            and t[-1] > 0,
            "term",
        )
        for i in t[:-1]:
            require(0 <= i < len(V), "vertex index")
            if i not in D:
                D[i] = [
                    (a, d) for a, x in enumerate(V[i]) if (d := H[a + 1] - H[0] * x)
                ]
    if n == 2:
        residual = [0] * 20
        for i, w in witness:
            for a, x in D[i]:
                residual[a] += w * x
    else:
        residual = [0] * 400
        for i, j, w in witness:
            for a, x in D[i]:
                k = KEY[a]
                u = w * x
                for b, y in D[j]:
                    residual[k[b]] += u * y
    require(not any(residual), "identity")
    return "linear" if n == 2 else "quadratic"
