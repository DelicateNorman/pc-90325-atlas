# 4. The residual list

IDs here are local to this supplement, starting at zero. At seven vertices fix the degree-four vertex as 0. At eight fix any vertex as 0. In both cases fix its neighbors to be the initial segment starting at 1. Fill the remaining degrees recursively by choosing the higher neighbors of each vertex in turn.

Keep one representative per undirected permutation orbit, ignoring disconnected graphs. For seven vertices it suffices to permute the neighbors and nonneighbors separately, fixing 0; for eight we use every permutation. Enumerate all orientations on each retained skeleton, require reachability both ways from 0 and take one representative per skeleton automorphism orbit.

At seven vertices there are four skeletons with 366 types; at eight there are five with 192. Of the **558** types, 2 are excluded by §3, 376 have grouped or ordinary certificates and 162 have matrix certificates. The remaining **18** are as follows; see **index.txt** for every arc set.

**IDs 286, 302, 312, 313, 317, 321, 323, 331, 332, 349.** Nine undirected paths are
$$
       01,\ 03,\ 04;\quad 51,\ 53,\ 54;\quad 621,\ 63,\ 64.
$$
**ID 488.** Use
$$
        03,\ 014,\ 025;\quad 63,\ 64,\ 65;\quad 73,\ 74,\ 75.
$$
**IDs 531, 533, 534, 535, 548, 554, 557.** Use
$$
        01,\ 02,\ 03;\quad 41,\ 42,\ 473;\quad 51,\ 562,\ 53.
$$
Digits are vertices in order. These are subdivisions of $K_{3,3}$, also verified by code. They persist under further subdivision. As $K_{3,3}$ violates the simple planar bipartite edge bound $m\le2n-4$, none can occur in a planar graph. Thus the finite positive cases below suffice for the theorem.
