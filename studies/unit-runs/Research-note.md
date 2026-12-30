# Unit runs at a fixed Collatz boundary

## Inverse images, shared trajectories and the dependence of observed rates on conditioning

Research note for review · Version 1.0.0

### Abstract

For compressed Collatz trajectories ending at their first visit to 1, we examine a crossing at 64 remaining shortcut steps. The length of the run of unit blocks ending at a specified odd landing $y$ has sharp upper bound $1+\nu_3(y+1)$ under an original-start convention. This gives an exact description of the starts realizing at least three unit blocks. Conditioning on a visit to 175 allows exactly two such crossing edges, the same two as conditioning on 103. Moving one step farther to 263 admits two additional edges. Among paths visiting 103, the starts with at least five units form one doubling family and two exceptions. A finite inverse enumeration without the visit condition gives 1,386,952 possible three-unit edges and a unique start attaining the global boundary-specific maximum of 16 units. Separately, 89.81% of three-unit observations up to ten million use just two edges. Comparing the Rozier and Terracol catalogue with other starts illustrates the sensitivity of frequencies to the chosen downstream condition.

### 1. Definitions and motivation

Use the shortcut map $T(x)=x/2$ for even inputs and $T(x)=(3x+1)/2$ for odd inputs. Write $\tau(x)$ for the number of shortcut steps to the first visit to 1, where finite. All trajectory statements concern positive starts for which this visit occurs. Inverting from a finite target requires no assumption about the behavior of other starts.

For an odd state $x>1$, a block ends at $y=(3x+1)/2^k$ with $k=\nu_2(3x+1)$. If the original start $n$ is even, first remove all its factors of two as one block of length $\nu_2(n)$. Every later block starts at an odd state. Set $R=\tau(x)$, so the next value is $R-k$. All distances here use first arrival at 1. The upper-bound escape convention of the block diagnostic studies has a different endpoint.

A pass goes from $64\le R\le95$ to $32\le R-k\le63$. Each trajectory has at most one such event. Write $L$ for the number of consecutive blocks of length one ending with the passing block, including that block. A non-unit crossing has $L=0$. A trajectory with no crossing is excluded from pass denominators. Pattern A means $L\ge3$. Every pass with $L\ge1$ has $R=64$ and lands at an odd $y$ with $\tau(y)=63$. We use “edge” for the ordered pair of actual integers at the crossing.

The motivating example is the earlier RT550 note. Rozier and Terracol [1, §5] had already identified the overlapping segments through 11 or 103. The earlier note counted 469 A starts using the two edges $107\to161$ and $323\to485$, obtained the criterion involving 47 and 143 on the 103 branch and compared rates for that branch. We take these as starting observations. The arguments below extend the classification and test the sensitivity of that comparison. No priority claim is made.

### 2. A general inverse criterion

**Proposition 1.** Fix an odd $y>1$ with $\tau(y)=63$, and put $h=\nu_3(y+1)$. For $m\ge1$ define

$$
g_m(y)=2^m(y+1)/3^m-1,\qquad g_0(y)=y.
$$

For length at least $m$ ending at $y$, the exact set of starts is the union of the following two sets, omitting terms when their condition fails.

1. All starts whose trajectories visit $g_m(y)$, if $h\ge m$.
2. The single initial value $2g_{m-1}(y)$, if $h\ge m-1$.

Consequently the largest attainable run is $h+1$ in the original-start convention. With the initial halving block discarded, the maximum possible number of unit steps into $y$ is $h$. When $h=0$ no ordinary unit edge ends there.

**Proof.** For a unit block with odd source $x$, the result is odd and satisfies $T(x)+1=3(x+1)/2$. Inverting $m$ times gives $g_m(y)$. Integrality is equivalent to $3^m\mid(y+1)$. Since $y+1$ is even, each inverse is odd. At each forward step the next state is odd, so exactly one factor of two is removed. These positive inverse states exceed 1. If the first block in the run starts even, it must start the entire trajectory and remove exactly one factor of two. The remaining $m-1$ blocks have odd sources. This yields the second set, including the case $m=1$. Either construction realizes the claimed run, and no other start convention is allowed. The proof works at any fixed positive remaining time at an odd landing when the boundary is the preceding unit step. ∎

In particular A is possible at $y$ exactly when $9\mid y+1$. For an ordinary three-step chain, $27\mid y+1$ is required. The edge source is then $(2y-1)/3$ in both constructions. For a direct forward test, pattern A occurs precisely for a visit to an odd $x$ with $\tau(x)=66$ and $x\equiv15\pmod{16}$, or for the original even start with $\tau(n)=66$ and $n\equiv14\pmod{16}$. Indeed, the odd chain has the form $(16a-1,24a-1,36a-1,54a-1)$ and the initial-even chain has the form $(16b-2,8b-1,12b-1,18b-1)$ for positive integers $a,b$. The second case cannot be propagated to other trajectories that happen to visit the same even integer.

### 3. The exact scope of the two edges

For a downstream state $z>1$ with $r=\tau(z)\le63$, put $P_0(z)=\{z\}$ and take successive shortcut preimages

$$
P_{i+1}(z)=\{2u:u\in P_i(z)\}\ \cup\
\{(2u-1)/3:u\in P_i(z),\ u\equiv2\pmod3,\ u\ne2\}.
$$

Excluding the odd preimage 1 of 2 prevents a return through 1. The admissible A landings are exactly the odd elements $y$ of $P_{63-r}(z)$ satisfying $9\mid y+1$. This follows from Proposition 1 and the deterministic alignment of times along a trajectory.

**Proposition 2.** On trajectories visiting 175, pattern A occurs exactly when the path visits 47 or 143, or the start is 142 or 430. The same criterion holds on the 103 branch. The two possible edges are unchanged along the common compressed suffix

$$
91\to137\to103\to155\to233\to175.
$$

At the next compressed and shortcut state, 263, exactly four edges are possible.

**Proof.** The following finite inverse layers can be checked by the two-branch recurrence above. [The complete odd rows](results/local_inverse.csv) include depths, multiplicity-free layer sizes, valuations and both witness types.

| State | Remaining time | Depth | All preimages | Odd | Eligible landings |
|---|---:|---:|---:|---:|---|
| 91 | 59 | 4 | 4 | 2 | 161, 485 |
| 137 | 58 | 5 | 8 | 3 | 161, 485 |
| 103 | 56 | 7 | 11 | 3 | 161, 485 |
| 155 | 55 | 8 | 20 | 4 | 161, 485 |
| 233 | 54 | 9 | 29 | 7 | 161, 485 |
| 175 | 52 | 11 | 39 | 9 | 161, 485 |
| 263 | 51 | 12 | 73 | 18 | 161, 485, 4427, 13283 |

For 175 the odd preimages are 161, 485, 1461, 4405, 4417, 13253, 13273, 39765 and 39821. Only the first two pass the divisibility test. Their compressed paths merge at 91. For 263 the new eligible landings use an alternative compressed route through 467 and 701. Explicit witnesses follow.

| Odd root | Initial-even alternative | Last three odd states starting after the root | $h$ |
|---:|---:|---|---:|
| 47 | 142 | 71 → 107 → 161 | 4 |
| 143 | 430 | 215 → 323 → 485 | 5 |
| 1311 | 3934 | 1967 → 2951 → 4427 | 3 |
| 3935 | 11806 | 5903 → 8855 → 13283 | 4 |

Since $T(175)=263$, all four witnesses remain available at every later point of this shared tail. Thus 175 is the last point of this particular suffix preserving the two-edge restriction. This is a statement about which edges are possible for A. A specified edge alone does not determine the preceding blocks. ∎

### 4. Exact long-run families and their frequency

**Corollary.** Among starts visiting 103, or more generally 175, $L\ge5$ holds exactly for

$$
\{63\cdot2^a:a=0,1,\ldots\}\ \cup\ \{62,190\}.
$$

Only $n=126$ gives $L=6$. Longer runs are impossible on these branches.

**Proof.** At $y=161$, $h=4$ and $g_4=31$, giving only the even exception 62 for five units. At $y=485$, $h=5$, $g_5=63$ and $g_4=95$. The starts are the predecessors of 63 together with 190. Every shortcut preimage of a multiple of three is its double, since the odd inverse is unavailable. At six units only $2g_5(485)=126$ remains. ∎

For $N\ge190$ the count through $N$ is exactly $\lfloor\log_2(N/63)\rfloor+3$. In the catalogue the only such start is 2016. There are eight more in the comparison interval. At the next branch, the new edge into 4427 has exactly the analogous A family $\{1311\cdot2^a:a\ge0\}\cup\{3934\}$ because $3\mid1311$.

**A limiting statement that does follow.** The fraction with $L\ge5$ among A starts visiting 103 tends to zero. Here the numerator is logarithmic. For a self-contained denominator bound, take an odd $u>1$ coprime to 3. Among $1\le k\le6$ the powers of 2 traverse all units modulo 9. Exactly two choices make $2^ku$ congruent to 4 or 7 modulo 9. They yield distinct positive odd preimages $(2^ku-1)/3$ coprime to 3 and less than $(64/3)u$. At any common depth the inverse paths have distinct starting integers by forward determinism. Starting at 47 gives at least $2^{\lfloor\log_{64/3}(N/47)\rfloor}$ A starts through 103 for $N\ge47$. This suffices.

Using the published fixed-target bound of Krasikov and Lagarias [2, Theorem 6.1] gives the stronger upper bound $O(\log N/N^{0.84})$ for the fraction. Indeed 47 is coprime to 3. Likewise all predecessors of 125 have exactly three units since the block $125\to47$ has length 3. All predecessors of 31 except 62 have exactly four. Both 125 and 31 are coprime to 3. Each exact length 3 and 4 therefore has at least $N^{0.84}-1$ starts for sufficiently large $N$. The elementary proof of the vanishing fraction is independent of [2]. None of these bounds determines the limit of the A fraction among all passes.

### 5. The full finite layer and a unique extremizer

**Computer-assisted finite result.** Over all starts reaching 1, the maximum of $L$ at this boundary is **16**, attained only at **710491111422** in the original-start convention. In the convention that discards the initial even block, the maximum is 15.

Two integer recursions enumerate every odd $y$ with $\tau(y)=63$. The first starts at 1 with a budget of 63, spends $k$ units per odd inverse $(2^ky-1)/3$ and excludes $k=2$ at 1. For $y$ congruent to 1 modulo 3, positive even $k$ work. For residue 2, odd $k$ work. Multiples of 3 have no odd-block inverse. The second recursion takes individual shortcut preimages, excludes $1\to2$ in forward time, and keeps odd leaves only. The budgets decrease strictly. Every first-hit path occurs once in each enumeration since the forward map and its block decomposition are unique. The programs use exact integers and agree on the counts, minima and sums stratified by $h$, as well as the three relevant residues modulo 54.

The layer has 12,474,275 odd states. Exactly 1,386,952 support A. Of these 924,654 have $h=2$ and can occur only from the one corresponding even start. The other 462,298 admit an ordinary odd chain. These are counts of distinct possible edges, without weighting by starts. The [census](results/census.csv) has one row with $h=15$ containing one target, $y=155559858431237$, and no higher row. Proposition 1 gives $n=2g_{15}(y)=710491111422$. Direct iteration gives 16 ones followed by $4,2,5,6,3,2,13,14,6,8$, summing to 79. Thus the 16th block crosses from 64 to 63. This bound applies only to runs ending at the specified crossing. The enumeration is reproducible and has not been formally verified in a proof assistant.

### 6. What varies with the comparison

We search $3\le n\le4614$ and $1\le j\le92$ for $3^q<2^j$ and $T^j(n)\ge n$ with $q$ odd inputs. The 593 recorded tuples agree with the transcribed benchmark in the coordinate study [3]. After deduplication there are 550 starts. The other group is the complement in that same interval. We condition each pass denominator on visiting each successive odd state of the common suffix. Differences are catalogue minus comparison, in percentage points.

| Visit required | Catalogue | Other | Difference |
|---|---:|---:|---:|
| None | 469/538 | 699/1044 | +20.221 |
| 91 | 469/524 | 685/743 | -2.690 |
| 137 | 469/538 | 685/788 | +0.246 |
| 103 | 469/538 | 685/799 | +1.443 |
| 155, 233 or 175, each separately | 469/538 | 685/830 | +4.645 |
| 263 | 469/538 | 692/843 | +5.087 |

From 91 through 175 the two numerators stay fixed by Proposition 2. Only additional non-A observations enter. At 263 seven new comparison A starts appear, three through 4427 and four through 13283. Thus no single conditioned difference summarizes the full suffix. All visit conditions use future information. These comparisons were selected after inspection and do not identify a causal effect.

The [forward scan](results/scale.csv) counts each integer once in $3\le n\le N$. Its totals concern finite intervals only.

| N | Passes | A starts | Distinct A edges | A starts on the two edges | Share of A |
|---:|---:|---:|---:|---:|---:|
| 4,614 | 1,582 | 1,168 | 8 | 1,154 | 98.80% |
| 100,000 | 53,715 | 27,424 | 181 | 25,833 | 94.20% |
| 1,000,000 | 708,845 | 286,030 | 1,509 | 261,575 | 91.45% |
| 10,000,000 | 8,516,284 | 2,902,197 | 9,593 | 2,606,383 | 89.81% |

The last row also has 3,051,439 passes through 103. Dividing 2,606,383 by that denominator gives 85.41%. This answers a different question from the 89.81% concentration. Neither value is asserted to be a limiting constant.

### 7. Cross-check against other event tables

In the 275 selected trajectories of [5], the A pass occurs on 55 trajectories. Relative to the selected shape event it occurs earlier in 4 cases, at the same step in zero and later in 51. All 40 A passes among 47 controls occur later. The 228 miss trajectories include 110 without a pass. The contrast 40/47 versus 15/228 mixes stages and eligibility. A miss in the 64-127 band at the crossing has a jump of at least four and so cannot be A at that step.

The pair table in [6] contains a useful example. Start 4551 passes through $47\to71\to107\to161$ with lengths 1, 1, 1. Start 412366 uses $757\to71\to107\to161$ with lengths 5, 1, 1. Even the same ending edge need not imply the same class. A separate comparison of the 198 change flags in [7] with [6] retains five mismatches on four rows. See the [context table](results/shape_pass_275.csv) and [flag review](results/state_review.csv).

### References and data

1. O. Rozier and C. Terracol, [Paradoxical behavior in Collatz sequences](https://arxiv.org/pdf/2502.00948v5), §5 and Appendix C.
2. I. Krasikov and J. C. Lagarias, [Bounds for the 3x+1 Problem using Difference Inequalities](https://arxiv.org/pdf/math/0205002), Theorem 6.1, p. 16 of the preprint.
3. Riku Tono, [Coordinate audit for the paradoxical sequence benchmark](https://github.com/Riku-Tono/reproduction_paradoxical-sequence/tree/00212bef0169e0a0fae42e355950f3ba25034013).
4. Riku Tono, [First-pass faces](https://github.com/Riku-Tono/paradoxical-sequence/tree/7d68e723cb4f843a8262a27e399d5dede26ab535).
5. Riku Tono, [Boundary-front geometry](https://github.com/Riku-Tono/collatz-boundary-front-geometry/tree/ba66b0f92ad896bebd1f84c00a3291b200bace0d).
6. Riku Tono, [Conditioned state audit](https://github.com/Riku-Tono/collatz-conditioned-state-audit/tree/a2f75abc99ea655ac74ff2b9f5e46456b0636465).
7. Riku Tono, [Co-change bundles](https://github.com/Riku-Tono/collatz-co-change-bundles/tree/1f4d8e460b9e48318f48baddeb59b537e0d10324).

The preceding unpublished draft, *A three-block pattern in the Rozier–Terracol Collatz catalogue*, supplied the initial RT550 comparison and the 103-specific inverse criterion. The manuscript above is a follow-up. All claims of exact enumeration refer to the stated finite layers or ranges. No conclusion is drawn about the convergence of arbitrary Collatz trajectories.
