# Nine tests for PC-90325

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), solvers. Equal contributions (50% each): supervision and computing resources.

[Six-page paper](proof.pdf) · [Source](proof.md) · [Exact data](more.json.xz) · [Results, including the graphs](check_output.txt) · [Work log](log.md) · [Timed excerpts](trace.jsonl)

Conjecture C through cycle rank five is equivalent to C on nine specific graphs, still with all positive rates and arbitrary real drives. This does not establish C on those nine. A failure at these ranks would be a subdivision of one of **14** types. Five of these can be tested indirectly via an incoming split. A separate result reduces the exposed version at any bounded rank to graphs with only binary merges and pure branching vertices.

**Inputs.** Use the [prior supplement](../rank5/README.md) including its proof, sources and computational dependencies. This folder adds to it, leaving the intermediate list of 18 unchanged. The graph numbers refer to the [558-type census](../rank5/index.txt).

**Replay.** From the release root with Python 3.10+ and lzma, standard library only:

~~~sh
python3 -B base/prove.py
python3 -B verify.py
python3 -B extension.py
python3 -B rank5/check.py
python3 -B nine/check9.py
~~~

The [new verifier](check9.py) must finish with “PASS: 4 more direct, 5 implications, 9 test graphs”. The XZ data decompress to a JSON pair: four records in the [group format](../rank5/format.md), then nine pairs of ID and integer score list. Scores have length four with the first outgoing arc at each tail omitted and scored zero. SHA-256 of the archive: `bd7dc1f6cd006ef258a01c63c15e875cd59b339fb010cbe7e519698895a8d520`.

**Controls.** Run `python3 -B nine/audit9.py` for [independent full-vector counts, cofactor checks, tree correspondences and 24 negative controls](audit9.py). Counts in the output for the nine graphs are summed across graphs. For the paper, run [render.py](render.py) inside this folder with Pandoc, pdfLaTeX and the [earlier preamble](../rank5/layout.tex).

OpenAI Codex (gpt-6.3-astra xhigh). Original text and data CC BY 4.0, code Apache-2.0.
