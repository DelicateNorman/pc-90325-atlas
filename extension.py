"""Verify the supplementary cases on top of the initial atlas."""

import json
import lzma
from collections import Counter
from cases import graphs, enc, thin, require
from trees import data, covers, winner, coefficients
from charts import larger, block
from verify import ROOT, inputs
from groups import inspect


def records():
    return json.loads(lzma.decompress((ROOT / "groups.json.xz").read_bytes()))


def cases(rec, c):
    i, name, scores, charts = rec
    require(type(i) is int and i in range(200), "index")
    g = graphs()[i]
    require(name == enc(g) and not thin(g), "orientation")
    C, T = data(g)
    V = [winner(T, w) for w in scores]
    require(len(set(V)) == len(V) > 0, "scores")
    c["scores"] += len(V)
    cells = []
    for s, op, leaves in charts:
        block(s, range(len(C)))
        cells.append(tuple(s))
        K = coefficients(T, C, s)
        require(K and type(op) is list, "cell")
        if not op:
            maps = [K]
        else:
            _, a, b, p, q = op
            require(
                op == ["b", a, b, [], []]
                and type(a) is type(b) is int
                and a != b
                and a in s
                and b in s,
                "split",
            )
            maps = [larger(K, a, b), larger(K, b, a)]
            c["cuts"] += 1
        for R, cert in zip(maps, leaves, strict=True):
            inspect(R, V, cert, c)
    c["cells"] += len(cells)
    require(covers(C, cells), "cover")


def strong_records():
    return json.loads(lzma.decompress((ROOT / "squares.json.xz").read_bytes()))


def run():
    import squarecheck

    todo = {i for i, g in enumerate(graphs()) if not thin(g)} - {r[0] for r in inputs()}
    c = Counter()
    done = []
    for rec in records():
        cases(rec, c)
        todo.remove(rec[0])
        done.append(rec[0])
    print("new records", len(done), done)
    print("new totals", dict(sorted(c.items())))
    d = Counter()
    additional = []
    for rec in strong_records():
        squarecheck.inspect(rec, d)
        additional.append(rec[0])
    require(len(set(additional)) == len(additional) == 21, "matrix cases")
    print("matrix IDs", additional)
    print("matrix totals", dict(sorted(d.items())))
    print("overlap", len(set(additional) & set(done)))
    require(
        len(done) == 30
        and len(set(done) & set(additional)) == 18
        and todo <= set(additional),
        "remaining cases",
    )
    print("all 33 remaining IDs verified")


if __name__ == "__main__":
    run()
