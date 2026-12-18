# 8. The matrix test

For 162 types we instead verify $(Z,N)\in\operatorname{cone}\{(1,V_i)\}$. This gives a single law on the centered matrices valid for all drives on each of those graphs. No such strengthening is used for the grouped argument.

As in S, §12 check membership of every coefficient in the span of the generators. Project to pivot coordinates injective on this span. Start the dual cone calculation from the inequalities for an independent basis of generators. Its rays are the dual basis directions. Impose each remaining inequality by keeping feasible rays and adding all positive-negative pairs combined to give zero on the new constraint. These suffice: pair each negative contribution with positive contributions until none is negative. The cone is pointed by the initial basis and has a strictly feasible functional by the mass coordinate. Retaining rays with inclusion-maximal tight sets preserves all extreme directions: a nonextreme direction lies in a face containing an extreme ray with more tight constraints.

For each dual ray $f$ the scalar test is nonnegativity of $P=f(Z,N)$. The verifier checks the coefficients directly, or permits a subdivision by comparison as in §5 **specific to this functional**. In each final test we check
$$
            sP=R+\sum_j w_j t^{k_j}Q_j(t)^2
$$
where $s,w_j$ are positive integers, $R$ has nonnegative coefficients and the $Q_j$ have integer coefficients of either sign. The verifier computes $R$ by subtraction. This proves all dual inequalities independently, hence cone membership by separation.

Together these tests verify 538 types. The two tail tests complete the claimed coverage of 540. The 18 remaining types have the paths of §4, proving the stated theorem. No negative result follows from a failed search.
