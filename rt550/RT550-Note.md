# A three-block pattern in the Rozier–Terracol Collatz catalogue

*Research note · Draft for review*

## Abstract

Rozier and Terracol list 593 paradoxical Collatz segments with 550 distinct starting integers. We revisit these starts using the number of shortcut steps remaining until the first visit to 1. Of the 538 starts that cross from the band 64–95 to 32–63 in the compressed trajectory, 469 cross at the end of three consecutive unit blocks. These 469 crossings use just two edges. We characterize the pattern exactly on trajectories visiting 103. In a finite comparison with starts outside the catalogue, the difference in pattern frequency falls from 20.22 to 1.44 percentage points when both groups are restricted to trajectories visiting 103. This comparison illustrates how shared trajectory segments affect counts indexed by starting integer.

## 1. Reconstructing the catalogue

Use the shortcut Collatz map

$$
T(n)=
\begin{cases}
n/2 & \text{if } n \text{ is even},\\
(3n+1)/2 & \text{if } n \text{ is odd}.
\end{cases}
$$

For $n>2$ and $j\geq 1$, let $q$ count the odd inputs among $n,T(n),\ldots,T^{j-1}(n)$. Rozier and Terracol [1, Definition 1.1] call the segment through $T^j(n)$ paradoxical when

$$
3^q<2^j \qquad\text{and}\qquad T^j(n)\geq n.
$$

Testing both inequalities with integer arithmetic for $3\leq n\leq4614$ and $1\leq j\leq92$ recovers the triples in [1, Appendix C]. The counts below reproduce their Table 1. Every recovered endpoint strictly exceeds its start.

| Shortcut length $j$ | 8 | 27 | 46 | 54 | 65 | 73 | 92 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Odd inputs $q$ | 5 | 17 | 29 | 34 | 41 | 46 | 58 | |
| Segments | 5 | 50 | 231 | 2 | 244 | 56 | 5 | 593 |

Let $D$ (RT550) be the set of 550 distinct starts of these 593 segments. For example, 859 occurs at lengths 46, 65 and 73. Rozier and Terracol already observed that five segments contain 11 and the other 588 contain 103 [1, §5]. We investigate how that overlap affects a specific local pattern in the trajectory to 1. All subsequent counts use one row per distinct start unless explicitly labeled as segment counts.

## 2. Locating the crossing in shortcut time

For any start reaching 1, compress the trajectory into states $x_0=n,\ldots,x_m=1$ and positive block lengths $w_i$. If $n$ is even, the first block removes all initial factors of two, with $w_0=\nu_2(n)$ and $x_1=n/2^{w_0}$. At each odd state $x_i>1$, set

$$
w_i=\nu_2(3x_i+1),\qquad x_{i+1}=(3x_i+1)/2^{w_i}.
$$

Here $\nu_2$ is the exponent of 2 in a positive integer. This is the **original-start convention** (`original_n_strict` in [2, 3]). Each block takes exactly $w_i$ shortcut steps, including the first halving in an odd step. Thus

```math
S_i=\sum_{h<i}w_h,\qquad x_i=T^{S_i}(n),\qquad
R_i=S_m-S_i=\sum_{h=i}^{m-1}w_h .
```

The coordinate $R_i$ (`remaining_K`) counts shortcut steps left until 1. It depends on the chosen endpoint. The separate escape-window experiment in [2] uses a different endpoint and is outside this note.

A **crossing** at $t$ requires $64\leq R_t\leq95$ and $32\leq R_{t+1}\leq63$. There is at most one such crossing since $R_i$ strictly decreases. A crossing has **pattern A** when $t\geq2$ and $(w_{t-2},w_{t-1},w_t)=(1,1,1)$. The crossing block is included. The route is *start* if $64\leq R_0\leq95$ and *inflow* if $R_0>95$.

| Route in RT550 | Pattern A | Other crossing | Total |
|---|---:|---:|---:|
| Start | 365 | 66 | 431 |
| Inflow | 104 | 3 | 107 |
| Both | 469 | 69 | 538 |

Twelve starts never enter the upper band. Of the other 538, five cross on their first block in that band. All five lie outside A. The count 365 in the start-only statistic of [2] and the total 469 in the two-route classification of [3] answer different questions.

Returning to the **593 segments**, 581 have a start with a crossing. For all 581, the end of the crossing satisfies $S_{t+1}\leq j$. Hence the crossing occurs inside the published segment even though its position is defined using the later arrival at 1. In these 581 cases $j-S_{t+1}$ ranges from 9 to 55. This is a finite check on the catalogue.

## 3. Why two edges suffice on the branch through 103

**Proposition.** For a positive integer whose trajectory visits 103, pattern A occurs if and only if the compressed trajectory visits 47 or 143, or the original integer is 142 or 430.

**Proof.** Direct iteration from 103 first reaches 1 after 56 shortcut steps. At an A crossing, $w_t=1$ forces $R_t=64$ and $R_{t+1}=63$. Thus $u=x_{t-1}$ is odd, has 65 shortcut steps left and satisfies $T^9(u)=103$. Both $T(u)$ and $T^2(u)$ are odd because the two successive blocks have length one. For odd $u$, these two parity conditions are equivalent to $u\equiv7\pmod 8$, using $T(u)=(3u+1)/2$ and then $T^2(u)=(9u+5)/4$.

For a direct enumeration, start with $P_0=\{103\}$ and iterate

$$
P_{r+1}=\{2y:y\in P_r\}
\cup\{(2y-1)/3:y\in P_r,\ y\equiv2\pmod3\}.
$$

These are all shortcut preimages, separated by parity. The odd members of $P_9$ are $\{71,\,215,\,645,\,1941,\,5845,\,5859\}$. Only 71 and 215 are 7 modulo 8. The preceding unit block must start at $(2u-1)/3$, giving 47 or 143, or it must be the initial removal of one factor of two, giving 142 or 430.

Conversely, each of the four possibilities gives one of the following chains of three unit blocks. The even alternatives are allowed only at the start.

$$
\begin{aligned}
47\ \text{or}\ 142 &\longrightarrow 71\longrightarrow107\longrightarrow161,\\
143\ \text{or}\ 430 &\longrightarrow215\longrightarrow323\longrightarrow485.
\end{aligned}
$$

Both 161 and 485 reach 103 in seven shortcut steps, leaving 63 steps to 1 at the end of each chain. The last edge therefore crosses the required boundary. $\square$

All 538 crossing starts in RT550 visit 103. Among the A starts, 358 visit 47, 110 visit 143, one starts at 430 and none starts at 142. The two crossing edges alone do not identify A. The preceding blocks matter.

| Compressed edge | Pattern A | Other crossing |
|---|---:|---:|
| $107\to161$ | 358 | 33 |
| $323\to485$ | 111 | 14 |
| All other edges | 0 | 22 |

The downstream overlap is exact. All 545 distinct catalogue starts visiting 103 subsequently share the edge $2429\to911$ at $R=32\to29$. They contribute 545 observations of one deterministic transition. Kontorovich and Lagarias [4, §4.4] discuss this dependence after trajectories merge.

## 4. Comparing starts with a common downstream state

Take the comparison set $\{3,\ldots,4614\}\setminus D$. Apply the same original-start convention to both groups and restrict the denominator in each row to starts with a crossing. The last comparison additionally requires a visit to 103, a state highlighted in [1].

| Starting set | A crossings | Crossings | A share |
|---|---:|---:|---:|
| RT550, also unchanged after requiring 103 | 469 | 538 | 87.17% |
| Outside RT550 | 699 | 1,044 | 66.95% |
| Outside RT550, visiting 103 | 685 | 799 | 85.73% |

The gap is 20.22 percentage points before conditioning and 1.44 points afterward, using unrounded fractions. Of the 245 crossing starts outside RT550 that avoid 103, only 14 show A. Their inclusion lowers the comparison share by 18.78 points. We chose 103 after observing the catalogue. These descriptive counts establish neither causality nor independence of the trajectories. No inference about convergence for arbitrary starts follows.

As a sensitivity check, we also counted crossings in two disjoint ranges. The A shares were 26,256/52,133 for 4,615–100,000 and 258,606/655,130 for 100,001–1,000,000. Requiring 103 gave 24,679/28,856 and 235,742/275,502, respectively. These ranges share downstream paths with the catalogue.

## Reproducibility

Run `python audit.py` and then `python ranges.py` from the companion directory with Python 3.10 or later. The script uses only the standard library. The finite search bounds in §1 determine the starting list directly. To check containment, keep each segment length $j$ attached to its starting integer and compare it with the cumulative shortcut time $S_{t+1}$. Deduplicate by initial integer for the crossing and comparison tables. All computations here stop at the first visit to 1 when constructing the compressed trajectory.

## References

1. O. Rozier and C. Terracol. [Paradoxical behavior in Collatz sequences](https://doi.org/10.1016/j.disc.2026.115167). *Discrete Mathematics* **349** (2026), 115167. Numbering and data follow [arXiv:2502.00948v5](https://arxiv.org/pdf/2502.00948v5), §5 and Appendix C.
2. Riku-Tono. [Coordinate Audit for the Paradoxical Sequence Benchmark](https://github.com/Riku-Tono/reproduction_paradoxical-sequence). Public repository, README §§3 and 5.
3. Riku-Tono. [First-Pass Faces at the 64–95 to 32–63 Boundary](https://github.com/Riku-Tono/paradoxical-sequence). Public repository, README, definitions D1–D8 and Table 2.
4. A. V. Kontorovich and J. C. Lagarias. [Stochastic Models for the 3x+1 and 5x+1 Problems](https://arxiv.org/pdf/0910.1944). In *The Ultimate Challenge: The 3x+1 Problem*, American Mathematical Society, 2010, pp. 131–188, §4.4.
