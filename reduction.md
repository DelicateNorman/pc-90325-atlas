# 7. The remaining six-state types

Here alone we use the reductions of [3, §§1–8] and [4, Theorem 2]. Minimize vertices and then arcs in a failure of the exposed version, assuming one with at most six states. By [3] this requires six vertices, a simple orientation of minimum undirected degree three, at most ten arcs, and cycle rank $m-n+1>4$, hence exactly ten arcs.

The undirected complement has six vertices, five edges and maximum degree two. Counting components gives exactly one path (possibly a singleton), with at most one cycle. For path sizes $6,1,2,3$, orienting all remaining edges, requiring strong connectivity and quotienting by skeleton automorphisms gives $129,24,19,28$ types.

By [4] any nonempty arc set on $k$ endpoints with $a$ tails and $c$ weak components has size at most $k+a-2c$ at such a minimum. As in [5] check all nonempty sets of tails, taking every outgoing arc there. For **17** types we find a set with more than $k+a-2$ arcs, ruling out minimality. The census gives a witnessing bit mask, vertex zero in the low bit.

Titov [5] gives 85 direct cases, including two of those 17. We recertify the other 83, and add 67 of his 100 question marks. Thus $17+83+67=167$ types cannot be least failures. The **33 remaining IDs** are:

0, 3, 4, 6, 15, 16, 19, 33, 35, 38, 39, 40, 41, 45, 66, 73, 78, 83, 92, 103, 106, 112, 132, 135, 141, 172, 180, 185, 186, 188, 189, 195, 199.

None is asserted to fail. The statement does not reduce larger graphs to six, nor does a failure of the exposed version alone disprove the original conjecture.
