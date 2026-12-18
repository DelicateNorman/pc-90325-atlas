# 14. Excluding the last supports

We give the needed part of [4, Theorem 2]. At the maximum solve $Lv=u$; the range is the zero-sum subspace by strong connectivity and balance. Set $\Delta=B^\top v$. The stacked matrix
$$
                \begin{pmatrix} B\\ T\operatorname{diag}(\Delta)
                \end{pmatrix}
$$
has independent columns. Indeed if $h\ne0$ is in its kernel, move along $q+t h$ up to a first zero coordinate, choosing a suitable sign. Before that endpoint the same $v$ solves $L(t)v=u$, so
$$
              u^\top x(t)=-v^\top B\operatorname{diag}(q+t h)d
$$
is affine. Both signs of small $t$ are feasible, as normalization is immaterial by scaling. By maximality the objective is constant. At the endpoint the flow cannot vanish identically, since $T\operatorname{diag}(\Delta)(q+t h)=u\ne0$. After normalization this would give a maximizing sequence tending to a proper support, excluded by §13.

For the arcs leaving a nonempty set of $a$ tails, let $k$ count all endpoints. Only $k+a$ rows can contribute. Summing the first block gives zero. Summing the second gives $v^\top$ times the first, a second independent relation. Thus the number of such arcs cannot exceed $k+a-2$. This excludes all 17 recorded masks.

The 150 direct cases in §6 and the $30+21-18=33$ in §§11–12 account for every other type. This contradicts the existence of a least failure and proves the theorem. Since exposure implies unique constructability, any counterexample to C now needs at least seven vertices. By [3] it also needs cycle rank at least five. We do not claim the existence of any such counterexample.
