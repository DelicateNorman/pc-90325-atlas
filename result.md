# Local cycle coordinates for Markov response

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)

## 1. A finite extension of the fixed-drive result

Consider the 200 isomorphism types of strongly connected simple orientations on six vertices with ten arcs and minimum undirected degree three. Use the zero-based IDs of [Titov, #3137](https://github.com/DTitovAI/physics-commons-research/blob/7b9daf5e5d64cbddb7112965a2eeb4ff589de1f4/pc-90325-marked-orders/checks.txt), reproduced with arcs in the accompanying census.

**Theorem.** On every type marked *additional* or *previous* in our census and for arbitrary positive rates, the stationary log response to each fixed drive is a mixture of centered tree sums of simultaneously exposed families. In particular, [PC-90325](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90325) holds on these types.

Of the 150 direct cases, 83 marked *previous* are included for reproducibility only. The **67 additional cases** are:

2, 8, 9, 18, 30, 37, 42, 44, 48, 49, 50, 52, 54, 60, 62, 67, 68, 69, 70, 72, 74, 75, 76, 77, 79, 81, 85, 86, 87, 93, 96, 97, 107, 109, 110, 111, 113, 114, 116, 118, 119, 121, 122, 123, 125, 126, 133, 136, 138, 139, 144, 145, 146, 148, 149, 161, 163, 165, 166, 173, 183, 184, 187, 192, 193, 194, 196.

**Consequence using earlier reductions.** A least failure for the exposed hull with at most six states must be among 33 types (§7). The theorem itself is independent of those reductions.

The key change is to certify the ratio of tree polynomials locally. We can choose a different cycle decomposition in different regions, subdivide again and even change the common polynomial denominator. This avoids imposing separate constraints on terms which never need to occur independently. The finite certificates are part of the proof.
