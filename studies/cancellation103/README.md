# Why the branch errors nearly cancel on Collatz paths through 103

**Which paths make up the shortfall on the 47 branch?** We use the original-start convention (`original_n_strict`) and scan starting integers through $10^{10}$.

At a cutoff of one billion, the share from branch 47 falls **5.43215 percentage points** below the mod 9 estimate. Within branch 143, the subtree of 6101 contributes **+5.59144 points** and the rest contributes **−0.16677 points**. The net discrepancy is **−0.00748 points**. About 94.74% of the starts reaching 6101 also pass through 10844.

The inverse tree reveals where the discrepancy arises. Local congruences alone do not force cancellation to this precision. The agreement persists at ten billion, but we have no equality in the limit, bound on the limiting error or probability of a chance match.

## 1. Counting the crossings

Let $T(x)=x/2$ for even inputs and $T(x)=(3x+1)/2$ for odd inputs. Count each start $3\le n\le N$ once and stop at the first 1. A block from an odd state $x$ has length $k=\nu_2(3x+1)$, where $\nu_2$ counts the factors of two. For an even start, first take a block of length $\nu_2(n)$. At each block boundary, $R$ is the sum of the remaining block lengths, including the next block.

- $D$ counts starts that visit 103 and cross directly from $64\le R\le95$ to $32\le R-k\le63$.
- $A$ counts those among $D$ for which the last three blocks, ending with the crossing, all have length one.
- $B_N(r)$ counts starts visiting $r$, including a start at $r$ itself.

At 103 there are 56 steps left. A unit crossing lands with 63 steps left. The odd states seven steps before 103 are 161, 485 and 1461. The final two blocks of an A crossing must start at odd integers. Applying $y+1=3(x+1)/2$ twice gives the necessary condition $9\mid y+1$, leaving 161 and 485. Going back one more block gives two possibilities.

| Odd route | Alternative first block, possible only at the start |
|---|---|
| 47 → 71 → 107 → 161 | 142 → 71 |
| 143 → 215 → 323 → 485 | 430 → 215 |

At the cutoffs used here, $A_{47}=B_N(47)+1$, $A_{143}=B_N(143)+1$ and $A=A_{47}+A_{143}$.

Define the sets of branch roots and the upper exclusion set by

$$
\begin{aligned}
P&=\{47,143\},\\
Q_7&=\{142,214,322,412,430,484,646,970,1456\},\\
Q&=Q_7\cup\{274\},\\
U&=T^{-7}(\{103\}),\qquad J=\{2^{32}u:u\in U\}.
\end{aligned}
$$

Every $x$ has the predecessor $2x$. It also has the predecessor $(2x-1)/3$ exactly when $x\equiv2\pmod3$. Tracing the two routes back from 103 gives the set $S$ of 15 intermediate points, including 103, listed in [the analysis code](analyze.py). Direct substitution gives

$$
T^{-1}(S)=(S\setminus\{103\})\sqcup P\sqcup Q.
$$

Each point has a unique forward orbit, and 103 never returns to itself. Thus the starts reaching 103 split into the intermediate points and twelve disjoint trees.

The 36 points at inverse depths 0 through 7 have at most 63 steps left. A start with at least 96 steps left can skip the entire upper band in one block if every state at remaining times 95 through 64 is even. Equivalently, the state at remaining time 95 lies in $J$ and the start differs from that state. A start at the state itself begins a block in the upper band.

All 36 low points lie within the cutoffs $N\ge10^5$ used here. The scan found no visits to $J$ for any start through $10^{10}$, including visits during excursions above the starting cutoff. Consequently, over this range,

$$
D=B_N(103)-36,\qquad D-A=\sum_{r\in Q}B_N(r)-23.
$$

For arbitrary $N$, subtract from $B_N(103)$ the number of low points in range and the sum $\sum_{j\in J}(B_N(j)-[j\le N])$, where brackets denote an indicator. The [earlier boundary note](../boundary103/README.md) gives the full argument.

| $N$ | $D$ | $A$ | A share | $g_A/g_B$ | Observed minus mod 9 estimate (pp) |
|---:|---:|---:|---:|---:|---:|
| $10^6$ | 305,695 | 261,575 | 85.567314% | 1.0158868 | +0.195748 |
| $10^7$ | 3,051,439 | 2,606,383 | 85.414881% | 1.0034787 | +0.043315 |
| $10^8$ | 30,466,308 | 26,013,397 | 85.384146% | 1.0010082 | +0.012580 |
| $10^9$ | 304,516,032 | 259,947,327 | 85.364086% | 0.9994013 | −0.007480 |
| $10^{10}$ | 3,045,402,097 | 2,599,644,586 | 85.362934% | 0.9993092 | −0.008632 |

The next section defines the multipliers $g_A$ and $g_B$. Throughout, pp means percentage points.

## 2. Splitting at the first odd predecessor

The first odd point encountered when tracing a path back from $r$ has the form $p_e(r)=(2^e r-1)/3$ for some positive $e$. It is integral and coprime to 3 exactly when $2^e r\equiv4$ or $7\pmod9$. If $3\mid p_e(r)$, only doubling remains possible. For the odd predecessors that can branch again, use the weights

$$
\begin{aligned}
v_{r,e}&=\frac{3}{2^e r},\\
w(r)&=\sum_{\substack{e\ge1\\2^e r\equiv4,7\pmod9}}v_{r,e}
=\frac{C_{r\bmod9}}{21r},\\
C&=(0,20,40,0,17,10,0,5,34).
\end{aligned}
$$

The coefficients follow from geometric series since $2^6\equiv1\pmod9$. For a set, sum its point weights. Put $W_A=w(P)$ and $W_B=w(Q)-w(J)$. The subtraction of $w(J)$ is a model correction. Define

$$
q_0=\frac{W_A}{W_A+W_B}=0.8537156615846\ldots,\qquad
g_A=\frac{A}{NW_A},\qquad g_B=\frac{D-A}{NW_B}.
$$

**One-generation estimate.** The weight assigned to an individual child is $v_{r,e}=1/(p_e(r)+1/3)$. Substituting $w(p_e(r))$ expands another generation and changes the estimate.

| Root | First odd predecessor | Starts through $10^9$ | Mod 9 share | Observed share | Difference (pp) |
|---|---|---:|---:|---:|---:|
| 47 | 31 | 92,509,429 | 52.54936% | 30.37917% | −22.17020 |
| | 125 | 92,275,262 | 13.13734% | 30.30227% | +17.16493 |
| | All others | 1,875,105 | 1.04265% | 0.61577% | −0.42688 |
| **47 total** | | **186,659,796** | **66.72935%** | **61.29720%** | **−5.43215** |
| 143 | 95 | 52,886,121 | 17.27147% | 17.36727% | +0.09580 |
| | 1525 | 2,529,547 | 1.07947% | 0.83068% | −0.24879 |
| | 6101 | 17,848,622 | 0.26987% | 5.86131% | **+5.59144** |
| | All others | 23,241 | 0.02142% | 0.00763% | −0.01379 |
| **143 total** | | **73,287,531** | **18.64222%** | **24.06689%** | **+5.42467** |

Each remainder comes from subtraction and includes doubling chains, larger odd predecessors omitted here and the exceptional initial values. Rows are rounded independently.

**Branch 47.** The model gives the $e=1,3$ branches weights in a 4:1 ratio. Their counts are nearly equal. Since $31\equiv1\pmod3$, the first odd predecessor is $p_2(31)=41>31$. In contrast, $9\mid126$ allows two successive decreases on the inverse path $125\leftarrow83\leftarrow55$. The count $B_{10^9}(55)=54,494,896$ alone exceeds the estimate of about 40.03 million for all of 125 under the non-A scaling below. The branch of 31 also receives 33,187,327 starts via $p_6(31)=661$. Two levels of branching cannot determine the exact balance.

**Branch 143.** The count at $p_1(143)=95$ is close to the estimate. The model gives $p_7(143)=6101$ only $1/64$ of the weight of 95 because the exponents differ by six. Its observed count reaches about 34% of the count at 95.

### Comparing counts before normalizing by the common denominator

Use only the non-A count to set $K=(D-A)/W_B$. Then

$$
\frac{A}{D}-q_0=\frac{1-q_0}{D}
\left[(A_{47}-Kw(47))+(A_{143}-Kw(143))\right].
$$

At one billion, the two count differences in brackets are **−16,645,670.31** and **+16,489,954.92**, for a net **−155,715.38** after rounding. The shortfall and excess nearly balance before division by $D$. Converting the residual to a share introduces the additional factor $1-q_0\simeq0.1463$. This identity quantifies the compression without explaining why the two count differences are so close.

Write $u_{6101}=3/(128\cdot143)$. At one billion, $Ku_{6101}=822,207.56$ and the observed count is 21.71 times as large. Separating this subtree gives the following rounded differences.

| Contribution to $A-KW_A$ | $N=10^9$ | $N=10^{10}$ |
|---|---:|---:|
| $A-B_N(6101)-K(W_A-u_{6101})$ | −17,182,129.83 | −171,992,010.92 |
| $B_N(6101)-Ku_{6101}$ | +17,026,414.44 | +170,194,962.55 |
| Total | −155,715.38 | −1,797,048.37 |

Removing 6101 from **both numerator and denominator** of the observation and the model at ten billion gives

$$
\begin{aligned}
100\frac{A-B_N(6101)}{D-B_N(6101)}&\simeq84.452039,\\
100\frac{W_A-u_{6101}}{W_A+W_B-u_{6101}}&\simeq85.331982.
\end{aligned}
$$

The gap widens to −0.879943 pp. This sensitivity check leaves the Collatz map unchanged.

## 3. The role of 10844 in an inverse-tree calculation

Let $M$ bound the values allowed along an inverse path, separately from the starting cutoff $N$. From each root, set aside any multiple of three as the start of a doubling chain. Stop each remaining path at its first point above $M$. Write $I_M(r)$ for the expanded interior points, $F_M(r)$ for these first exits and $Z_M(r)$ for the roots of the separated doubling chains. If $M\lt r$, the frontier consists of the root alone. The earlier boundary note used a correction sum that also included paths returning below the cutoff after an excursion. Here $F_M$ denotes the first-exit set.

**Finite identity.** Put $C_N(t)=\lvert\{j\ge0:2^jt\le N\}\rvert$. Then

$$
B_N(r)=\lvert I_M(r)\cap[3,N]\rvert+
\sum_{t\in Z_M(r)}C_N(t)+\sum_{y\in F_M(r)}B_N(y).
$$

Iterate $B_N(x)=[x\le N]+\sum_{T(y)=x}B_N(y)$ on these trees. Their roots are nonperiodic and different frontier points have disjoint predecessor sets. The terms $B_N(y)$ already include all continuations beyond the frontier.

**Estimate based on the inverse tree.** For fixed $M$, the first two terms together are $O_M(1+\log N)$. Drop these terms and approximate the frontier counts by a common constant times $w(y)$. The error of this proportionality assumption is unknown. Write

$$
G_M(r)=\sum_{y\in F_M(r)}w(y),\qquad
\widehat q_M=\frac{G_M(47)+G_M(143)}{\sum_{r\in P\cup Q}G_M(r)}.
$$

The denominator here uses the twelve roots alone, omitting the exceptional starts and $J$. At $M=0$ the difference from $q_0$ is below $3\times10^{-9}$ pp. For $M\ge9152$ the tree of 143 contains 6101 in its interior, so divide $G_M(6101)$ by this same denominator to obtain its contribution.

### Raising the cutoff by one

Follow $6101\leftarrow4067\leftarrow2711\leftarrow5422\leftarrow10844$. At $M=10843$ the frontier is $\{10844,12202,14456,16268\}$. Raising the cutoff by one replaces the term for 10844 by the weights of 31 frontier points beyond it.

| $M$ | Interior of 6101 | Frontier | $G_M(6101)$ | Estimated share of 6101 among 12 roots |
|---:|---:|---:|---:|---:|
| 10,843 | 8 | 4 | 0.00032985067425 | 1.148599% |
| 10,844 | 82 | 34 | 0.00176060059656 | 5.839779% |

The frontier weight of the subtree at 10844 rises to 10.583 times $w(10844)$. Including the path from 6101, the factor is 5.338. Of the twelve roots only 143 changes. Replacing that one frontier point gives the exact equality

$$
\begin{aligned}
G_{10844}(143)-G_{10843}(143)
&=G_{10844}(6101)-G_{10843}(6101)\\
&=G_{10844}(10844)-w(10844).
\end{aligned}
$$

Rational arithmetic places this change strictly between 0.0014307499 and 0.0014307500. **The measured total is identical at the two cuts.** At $N=10^{10}$,

$$
\begin{aligned}
B_N(6101)&=8+22+178{,}418{,}308\\
&=82+220+178{,}418{,}036\\
&=178{,}418{,}338.
\end{aligned}
$$

Of these starts, 169,028,608 (94.7372%) visit 10844 and 167,643,426 (93.9609%) visit 7229. The latter set lies within the former. Adding their counts would double-count starts. We identified 10844 after inspecting the data, so the close fit at that cutoff has no independent predictive interpretation.

### How smaller predecessors become reachable

The odd predecessor of 10844 is 7229. The following path lists only odd states. Read from left to right to trace inverse steps. Arrows point in the forward direction.

$$
\begin{aligned}
6101 &\leftarrow4067\leftarrow2711\leftarrow7229\leftarrow4819\leftarrow6425,\\
6425 &\leftarrow4283\leftarrow2855\leftarrow1903\leftarrow2537,\\
2537 &\leftarrow1691\leftarrow1127\leftarrow751\leftarrow1001\leftarrow667.
\end{aligned}
$$

The maximum including intervening even states is 10844. The exponent sequence $(1,1,1,2)$ occurs twice in succession. Since $p_1^3(x)=(8x-19)/27$,

$$
\Phi(x)=p_2(p_1^3(x))=\frac{32x-103}{81},\qquad
\Phi(6425)=2537,\quad\Phi(2537)=1001.
$$

The congruences allow two iterations of a map with slope $32/81\lt1$. At one billion, 6,567,475 starts reach 6101 via 667 alone, roughly eight times the one-generation estimate for all of 6101. The branches through 1903 and 7613 supply 10,861,158 and 4,856,003 starts to 2855. These two sets are disjoint, and the 667 branch lies within the 1903 branch.

### Larger path cutoffs

| Inverse cutoff $M$ | 31 | 125 | 6101 | 47 total | 143 total | Combined |
|---:|---:|---:|---:|---:|---:|---:|
| 10,844 | 30.847% | 32.616% | 5.840% | 64.303% | 21.631% | 85.934% |
| $10^5$ | 31.923% | 28.073% | 5.361% | 60.676% | 22.825% | 83.501% |
| $10^6$ | 31.414% | 29.336% | 5.720% | 61.326% | 23.771% | 85.097% |
| $10^7$ | 30.604% | 30.144% | 5.647% | 61.376% | 23.962% | 85.338% |
| $10^8$ | 30.346% | 30.315% | 5.842% | 61.278% | 24.134% | 85.413% |
| **Observed at $N=10^{10}$, strict denominator** | **30.353%** | **30.334%** | **5.859%** | **61.304%** | **24.059%** | **85.363%** |

At $M=10^8$ the inverse tree reproduces the near equality of 31 and 125 and the large contribution from 6101 without fitting coefficients to the ten-billion scan. The estimates vary nonmonotonically with $M$ and carry no asymptotic error guarantee.

## 4. How similar are the two groups of branches?

### Pairing by congruence

For $r\in Q_7$, the only odd predecessor occurring in the first three inverse steps along the doubling chain is $p_2(r)$, a multiple of three. Therefore $w(r)=w(8r)$ and $8r\equiv47\pmod9$. Root 274 has no odd predecessor at $e=1$, so $w(274)=w(548)$. Moreover,

$$
548-143=405=5\cdot3^4.
$$

Each application of the same $p_e$ to two points multiplies their difference by $2^e/3$. Hence two roots congruent modulo $3^{h+1}$ allow exactly the same exponent sequences through $h$ generations when every step must give an integer coprime to three. This pairs 47 with $8r$ for one generation and 143 with 548 for three. The products of reciprocal expansion factors agree along paired paths. The integer reciprocals and visit counts need not agree.

For example, the fraction of weight leading to a first odd point congruent to 2 modulo 3 is $1/5$ for 47 and the roots in $Q_7$, and $16/17$ for 143 and 274. After aligning the doubling steps, the respective weight ratios are 4:1 for $e=1,3$ and 16:1 for $e=1,5$. Both groups mix these two types.

The counterpart of $p_7(143)=6101$ is $p_8(274)=23381$. Taking two further $p_1$ steps gives

$$
6101\leftarrow4067\leftarrow2711,\qquad
23381\leftarrow15587\leftarrow10391.
$$

Now 2711 and 10391 have residues 2 and 5 modulo 9. Applying $p_3$ gives 7229 and 27709, with residues 2 and 7. From 7229 a $p_1$ step reaches 4819. The smallest further odd predecessor of 27709 that can branch is $p_4(27709)=147781$. At one billion, $B_N(7229)=16{,}772{,}493$ and $B_N(27709)=68{,}630$. The shallow correspondence allows a large discrepancy deeper in the tree.

### Decomposing the difference in multipliers

Here compare the twelve roots directly, omitting the exceptional starts, low exclusions and $J$. Set $g(E)=\sum_{r\in E}B_N(r)/(Nw(E))$, writing $g(r)$ for a singleton. Let

$$
\begin{aligned}
u&=g(47),\quad v=g(143),\quad \ell=g(Q_7),\quad h=g(274),\\
\alpha&=\frac{w(143)}{W_A}\simeq0.218366,\quad
\beta=\frac{w(274)}{w(Q)}\simeq0.332549,\quad p=\frac{\alpha+\beta}{2}.
\end{aligned}
$$

A symmetric decomposition about the mean mixing weight $p$ gives

$$
g(P)-g(Q)=
(\alpha-\beta)\frac{(v-u)+(h-\ell)}{2}+(1-p)(u-\ell)+p(v-h).
$$

Expanding the right-hand side proves the identity. At one billion, $(u,v,\ell,h)\simeq(4.60583,6.47301,4.78100,5.48936)$.

| Component | Contribution to multiplier gap | Contribution to two-root share gap (pp) |
|---|---:|---:|
| Different mixture weights | −0.147042 | −0.366241 |
| Within type, 47 vs. $Q_7$ | −0.126918 | −0.316120 |
| Within type, 143 vs. 274 | +0.270954 | +0.674874 |
| Total | −0.003006 | −0.007487 |

To convert the multiplier difference to percentage points, multiply by

$$
\frac{100Nw(P)w(Q)}{(w(P)+w(Q))(B_N(103)-15)}.
$$

Restoring the strict crossing definition gives −0.007480 pp. In $v-h$, the contributions are −0.213618 from 95 versus 365, −0.174817 from 1525 versus 5845, **+1.377906 from 6101 versus 23381**, and −0.005819 from the remainder. The branch multipliers differ substantially. The decomposition identifies which terms offset one another without determining their signs or magnitudes in advance.

## 5. Preserving the local shape while changing deeper paths

For $x\in S\cup P\cup Q$, let $d$ count steps to 103 and $k$ count odd inputs along those steps. For $s=0,1,2,\ldots$, define

$$
\begin{aligned}
x_s&=x+2^{d+1}3^{9-k}s,\\
a_s&=47+18432s,\qquad b_s=143+55296s,\\
t_s&=103+39366s.
\end{aligned}
$$

Since $k\le7$, each point retains its parity and residue modulo 9. Each edge leading to 103 satisfies $T(x_s)=(T(x))_s$. This preserves the twelve-root branching structure and $b_s=3a_s+2$. The affine map $F(x)=3x+2$ commutes with $T$ on odd inputs. On even inputs, $T(F(x))=F(T(x))-1$, so the relation does not establish a correspondence of entire inverse trees.

### Exactly when does the path to 667 recur?

The odd inverse path from 143 to 667 has the exponent sequence

$$
(7,1,1,3,1,2,\ \ 1,1,1,2,\ \ 1,1,1,2,\ \ 1).
$$

Its length is 15 and its sum is 26. Write $E_j$ for the sum of its first $j$ exponents and $x_j(s)$ for the point reached from $b_s$ at that stage. Because $b_s-143=2^{11}3^3s$ and each step scales the difference by $2^e/3$,

$$
x_j(s)=x_j(0)+\frac{2^{11+E_j}}{3^{j-3}}s.
$$

The endpoint is

$$
667+\frac{2^{37}}{3^{12}}s.
$$

It is integral exactly when $3^{12}=531441$ divides $s$. This guarantees integrality at every preceding stage. Each intermediate point has a further odd predecessor and is therefore coprime to three. Requiring the endpoint itself to branch further adds the condition $3\nmid(667+2^{37}s/3^{12})$.

| Segment of the original inverse path | Odd inverse steps | Condition on $s$ for integrality |
|---|---:|---|
| 143 to 7229 | 4 | $3\mid s$ |
| 143 to 6425 | 6 | $27\mid s$ |
| 143 to 2855 | 8 | $243\mid s$ |
| 143 to 667 | 15 | $531441\mid s$ |
| 47 to 125 to 83 to 55 | 3 | $3\mid s$ |

**The paths to 55 and 7229 recur in the same residue class.** Both can increase mass on the A side. This does not imply a conservation law matching deficits and excesses, and the recurrence frequency of a particular path gives no cancellation probability.

### A finite control

At $s=1$, the counterpart of 2711 is $2711+2^{20}=1051287$, a multiple of three. The odd branch corresponding to 7229 disappears. At $N=10^{10}$ the two trees give the following results.

| Target $t_s$ | Two roots | Other ten roots | Mod 9 share | Observed share | Multiplier ratio |
|---:|---:|---:|---:|---:|---:|
| 103 | 2,599,644,584 | 445,757,534 | 85.371566% | 85.362933% | 0.999309 |
| 39,469 | 7,344,771 | 1,104,709 | 85.196320% | 86.925716% | 1.155259 |

Here the denominator is the number of starts visiting $t_s$ minus the 15 intermediate points, with no absolute remaining-time condition. The multiplier ratio compares $g(P)$ with $g(Q)$ for the corresponding shifted roots. Local shape, mod 9 residues and the affine relation together do not imply equally precise agreement in every case. One control cannot establish how unusual 103 is.

## 6. What remains to be explained

With $K$ determined by the non-A count and $u_{6101}=3/(128\cdot143)$, the exact count residual is

$$
\left[B_N(6101)-Ku_{6101}\right]-
\left[K(W_A-u_{6101})-(A-B_N(6101))\right].
$$

A bound on how closely the two terms agree as $N$ grows would require estimates beyond the frontier as well as near 10844. Holding all other counts fixed at ten billion, exact agreement would require the equivalent of 180,215,386.37 starts at 6101. The observed count of 178,418,338 falls short by about 1%. A net share gap of 0.0086 pp can therefore coexist with a much larger relative discrepancy at branch level.

## Reproduction and checks

Use Python 3.10 or later with the standard library and assertions enabled. In this directory, run `python -B analyze.py` to regenerate all tables from the saved data. The option `--inverse-only` recomputes frontier weights and exponent sequences without reading start counts. The option `--counts-only` limits the analysis to the count-based checks and tables. Use a working copy to preserve the reference outputs.

For a fresh scan, run `./scan.ps1` in PowerShell 7 first. The default is three workers. Each `visits-N.bin` file stores the visit counts for $0\le x\lt65536$ as little-endian signed 64-bit integers. The first 1 is excluded.

- For starts whose odd part is below 65,536, group them by the first state below that threshold. For all other starts, count the admissible powers of two multiplying each odd part. The initial doubling chains lie below $\min J$ throughout the scan.
- Before reaching the threshold, the code advances ten steps at a time only when $2^{25}\le x\lt2^{57}$. Through step nine the state is at least $x/2^9\ge65536$. Through step ten it is below $(3/2)^{10}(x+1)\lt2^{63}$. The low ten bits determine the parity sequence. Any visit to $J$ inside a jump would leave at least 22 low zero bits at the end of the jump. The code rechecks each such candidate one step at a time. After entering the small-state range it traces the entire tail to the first 1.
- A direct scan through 100,000 agrees on all 65,536 entries. For $N=10^5$ through $10^9$ in powers of ten, the numerator, denominator and twelve branch counts also agree with the earlier calculation. The one-step count identity and finite decompositions at both frontier cuts are checked at all six cutoffs. The complete visit vector at ten billion comes from one accelerated scanning method.
- The frontier weights use exact rational arithmetic for $M\le11420$ and double precision with `math.fsum` above that cutoff. Start counts are integers. Numerical agreement with the frontier model gives no proof of a density theorem or limiting value.

| File | Contents |
|---|---|
| [summary.csv](summary.csv) | Strict totals and sensitivity to removing 6101 |
| [parts.csv](parts.csv) | Contributions of individual odd predecessors |
| [nodes.csv](nodes.csv) | Visits to selected nodes |
| [matched.csv](matched.csv) and [mixing.csv](mixing.csv) | Pairwise and mixture comparisons |
| [control.csv](control.csv) | The shifted-tree control |
| [words.csv](words.csv) | Exponent sequences and shift periods |
| [tree6101.csv](tree6101.csv) | Interior points, frontier and separated chains |
| [heights.csv](heights.csv) | Model shares by inverse path cutoff |

### Related work

[Relative growth of Collatz predecessor densities, §§3–4](https://rstation.ai/problems/collatz/papers/200/v1) discusses odd predecessor exponents and 3-adic congruences. [Same Shadows, Different Forests](https://www.preprints.org/manuscript/202610.2552/v4) discusses density predictions using harmonic weights on inverse trees. The finite identities and checks above are self-contained and assume no limiting result from either preprint.
