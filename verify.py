"""Reconstruct all targets. Do not use this run's counts to infer coverage."""

import lzma
import json
from pathlib import Path
from collections import Counter
from cases import graphs, enc, require, thin
from trees import covers, coefficients, data, winner
from charts import block, leaves
from identity import verify

ROOT = Path(__file__).resolve().parent


def inputs():
    return json.loads(lzma.decompress((ROOT / "cert.json.xz").read_bytes()))


def baseline():
    # Metadata for comparison only; counts for the complement use thin().
    s = (ROOT / "comparison.txt").read_text().split()
    require(len(set(s)) == len(s) == 83, "baseline")
    return set(map(int, s))


def targets(g, charts, stats):
    C, trees = data(g)
    cells = []
    result = set()
    for s, operation in charts:
        block(s, range(len(C)))
        cells.append(tuple(s))
        T = coefficients(trees, C, s)
        require(T, "no trees in cell")
        result.update(leaves(T, s, operation, stats))
    require(len(set(cells)) == len(cells) and covers(C, cells), "cover")
    stats["cells"] += len(cells)
    return trees, sorted(result)


def check(rec):
    i, name, scores, charts, proofs = rec
    require(type(i) is int and 0 <= i < len(graphs()), "id")
    g = graphs()[i]
    require(enc(g) == name and not thin(g), "arcs or duplicate density case")
    stats = Counter(graphs=1)
    trees, H = targets(g, charts, stats)
    vertices = [winner(trees, s) for s in scores]
    require(len(set(vertices)) == len(vertices) > 0, "repeated matrix")
    stats["scores"] = len(scores)
    require(len(H) == len(proofs) > 0, "target count")
    for v, t in zip(H, proofs, strict=True):
        stats[verify(v, vertices, t)] += 1
    return stats


def run():
    G = graphs()
    prior = baseline()
    rows = {}
    counts = {"previous": Counter(), "additional": Counter()}
    for rec in inputs():
        c = check(rec)
        i = rec[0]
        require(i not in rows, "duplicate graph")
        rows[i] = c
        counts["previous" if i in prior else "additional"].update(c)
    require(prior <= rows.keys(), "missing previous case")
    density = {i: thin(g) for i, g in enumerate(G) if thin(g)}
    todo = sorted(set(range(len(G))) - rows.keys() - density.keys())
    for tag, c in counts.items():
        print(tag, dict(sorted(c.items())))
    print("tail exclusions", len(density))
    print("additional IDs", *sorted(rows.keys() - prior))
    print("remaining", len(todo), "IDs", *todo)
    require(len(rows) == 150 and len(density) == 17 and len(todo) == 33, "totals")
    lines = [
        "id | arcs | group | tail mask | cells | cuts | products | linear | quadratic"
    ]
    for i, g in enumerate(G):
        tag = (
            "tail"
            if i in density
            else "previous"
            if i in prior
            else "additional"
            if i in rows
            else "?"
        )
        c = rows.get(i, Counter())
        lines.append(
            " | ".join(
                map(
                    str,
                    [
                        i,
                        enc(g),
                        tag,
                        density.get(i, 0),
                        *(
                            c[k]
                            for k in [
                                "cells",
                                "cuts",
                                "products",
                                "linear",
                                "quadratic",
                            ]
                        ),
                    ],
                )
            )
        )
    path = ROOT / "census.txt"
    require(path.read_text() == "\n".join(lines) + "\n", "census bytes")
    print("all graph records, covers and integer identities verified")


if __name__ == "__main__":
    run()
