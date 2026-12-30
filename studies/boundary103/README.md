# Boundary crossings on Collatz trajectories through 103

**Twelve inverse branches, a modulo 9 model and a conditional density formula**

[Integer counts](counts.csv) · [Extrema by cutoff](ranges.csv) · [Reproduction](#6-reproduction) · [Follow-up on cancellation](../cancellation103/README.md)

Among starts from 3 through one billion that visit 103 and cross the specified boundary, **259,947,327 out of 304,516,032** end the crossing with three consecutive blocks of length one. We call this pattern A. Its observed share is **85.364086%**.

Two of the twelve branches in the inverse tree account for pattern A, with two exceptional starting values. The three smallest odd predecessors capable of further branching, 31, 95 and 125, all lie on the A side. In nine of the remaining ten branches, the first odd predecessor is a multiple of 3 and admits only successive doublings in reverse.

Weighting eligible predecessors by their approximate reciprocal size gives **85.371566%**. Using their exact integer sizes gives **85.462376%**. The first estimate comes close to the observed total because large errors on the two branches nearly cancel. The calculation supplies no error bound for a limiting percentage.

Sections 1–3 separate finite identities from model assumptions. Sections 4–5 derive limiting expressions conditional on external results about natural density, positivity and equidistribution modulo 9.

## 1. Counting convention and observations

Use the shortcut map $T(n)=n/2$ for even $n$ and $T(n)=(3n+1)/2$ for odd $n$. Count each integer $3\le n\le N$ once. A block from an odd state $x$ ends at the next odd state and has length $\nu_2(3x+1)$, where $\nu_2$ is the exponent of 2 in the factorization. An even start contributes an initial block of length $\nu_2(n)$ under the `original_n_strict` convention. Stop at the first visit to 1.

Let $R$ be the sum of the remaining block lengths immediately before a block. It equals the number of remaining shortcut steps to 1. Define the two counts as follows.

- $D_N$ counts starts whose trajectories visit 103 and have a block taking $R$ directly from $[64,95]$ to $[32,63]$.
- $A_N$ counts members of $D_N$ whose last three block lengths ending with the crossing are $(1,1,1)$.

Every trajectory reaching 103 subsequently reaches 1. The definitions require no assumption about the fate of trajectories that never reach 103.

| Cutoff $N$ | $D_N$ | $A_N$ | A via 107 → 161 | A via 323 → 485 | A share |
|---:|---:|---:|---:|---:|---:|
| 4,614 | 1,337 | 1,154 | 851 | 303 | 86.312640% |
| 100,000 | 30,193 | 25,833 | 18,482 | 7,351 | 85.559567% |
| 1,000,000 | 305,695 | 261,575 | 187,848 | 73,727 | 85.567314% |
| 10,000,000 | 3,051,439 | 2,606,383 | 1,873,356 | 733,027 | 85.414881% |
| 100,000,000 | 30,466,308 | 26,013,397 | 18,686,476 | 7,326,921 | 85.384146% |
| 1,000,000,000 | 304,516,032 | 259,947,327 | 186,659,796 | 73,287,531 | 85.364086% |

The [range scan](ranges.csv) checks every integer cutoff from 100 million through one billion. The cumulative share reaches its minimum of 161,097,577 / 188,848,216 (85.305321%) at $N=620{,}651{,}347$ and its maximum of 26,394,243 / 30,895,682 (85.430200%) at $N=101{,}549{,}391$. All cutoffs in this interval give a share below 85.5%. This finite check places no constraint on larger cutoffs.

## 2. Exact identities for finite cutoffs

Write $H_r=\{n\ge1:\exists j\ge0,\ T^j(n)=r\}$ and $B_N(r)=|H_r\cap[3,N]|$. Each root considered here is nonperiodic. The immediate predecessors of $x$ are $2x$ and, precisely when $x\equiv2\pmod3$, the odd integer $(2x-1)/3$.

### 2.1. The numerator and the twelve branches

A pattern A crossing necessarily goes from 64 to 63. At 103 the remaining time is 56. The odd states seven shortcut steps before 103 are 161, 485 and 1461.

A unit block with odd source $x$ and odd target $y$ satisfies $y+1=3(x+1)/2$. The last two of the three unit blocks must have odd sources, so $9\mid y+1$. This leaves 161 and 485. Tracing all three blocks backward gives the following possibilities.

| Odd route | Alternative when the first block starts even |
|---|---|
| 47 → 71 → 107 → 161 | 142 → 71 → 107 → 161 |
| 143 → 215 → 323 → 485 | 430 → 215 → 323 → 485 |

A visit to 142 or 430 in the middle of a trajectory occurs within an existing block of halvings. Only a trajectory starting at one of these values supplies the exceptional unit block. With square brackets denoting indicators, the exact count is

$$
A_N=B_N(47)+B_N(143)+[N\ge142]+[N\ge430].
$$

Follow the two inverse paths from 103 to 47 and 143, marking each place where another branch leaves the paths. Let $S$ contain the intermediate points and 103 itself. Let $P$ contain the two A roots and $Q$ the other roots.

$$
\begin{aligned}
S&=\{71,91,103,107,121,137,161,182,206,215,242,323,364,485,728\},\\
P&=\{47,143\},\\
Q_7&=\{142,214,322,412,430,484,646,970,1456\},\\
Q&=Q_7\cup\{274\}.
\end{aligned}
$$

Checking the predecessors of the 15 points gives $T^{-1}(S)=(S\setminus\{103\})\sqcup P\sqcup Q$. The forward path is unique and never returns to 103, giving a disjoint union

$$
H_{103}=S\ \sqcup\ \bigsqcup_{r\in P\cup Q}H_r.
$$

The sets $H_{142}$ and $H_{430}$ include the two exceptional starts themselves. Treating all of $Q$ as non-A would miscount these starts.

### 2.2. Two exclusions from the denominator

Put $U=T^{-7}(\{103\})$ and $L=\bigcup_{i=0}^7 T^{-i}(\{103\})$. The eight layers have sizes 1, 1, 2, 3, 4, 6, 8 and 11, totaling 36. The outermost layer is

$$
U=\{161,484,485,486,1456,1460,1461,4384,4392,4394,13184\}.
$$

Since 103 is odd, it lies at a block boundary. A trajectory through 103 entering the range $R\le63$ from above must do so with at least 56 steps left. It therefore cannot overshoot the lower endpoint 32. There are two ways for a start visiting 103 to miss the specified crossing.

1. **Start too close to 1.** If the initial remaining time is at most 63, then $n\in L$. There are 34 such starts through 4,614 and all 36 from 13,184 onward.
2. **Skip the entire upper band.** If the initial remaining time is at least 96 and the 32 states with remaining times 95 through 64 are all even, no block begins in that band. Equivalently, the state with 95 steps left is $b=2^{32}u$ for some $u\in U$, and the start differs from $b$. Starting at $b$ itself creates an initial even block beginning at 95, so the start still qualifies.

Define $J=\{2^{32}u:u\in U\}$. Each member has 95 steps left, so their predecessor sets are disjoint. Thus

$$
\boxed{D_N=B_N(103)-|L\cap[3,N]|-\sum_{b\in J}\big(B_N(b)-[b\le N]\big).}
$$

For example, the first block from $2^{32}\cdot161$ goes from 95 to 63 and qualifies. Starting at $2^{33}\cdot161$ or at 460,993,156,437 instead gives a first block from 96 to 63. Both starts are excluded. The latter has $T(n)=2^{32}\cdot161$.

No start through one billion visited $J$. The scan checked intermediate excursions above the starting cutoff. The inequality $b>N$ alone cannot establish this result.

## 3. Why the two branches carry so much weight

### 3.1. The next odd predecessor

From a root $r$, reverse $e-1$ halvings and then take an odd predecessor. The first odd integer encountered on that inverse path is

$$
p_e(r)=\frac{2^e r-1}{3},\qquad e\ge1.
$$

It is integral exactly when $2^e r\equiv1\pmod3$. If $3\mid p_e(r)$, only the chain $p_e,2p_e,4p_e,\ldots$ remains. Further odd branching is possible exactly when

$$
2^e r\equiv4\ \text{or}\ 7\pmod9.
$$

Since $2^6\equiv1\pmod9$, each row repeats with period six in $e$. A residue of zero denotes a positive multiple of six.

| Root $r$ | $r\bmod9$ | Eligible $e\bmod6$ | Smallest eligible $p_e$ | $21r\,w(r)$ |
|---|---:|---|---:|---:|
| 47 | 2 | 1, 3 | 31 | 40 |
| 143 | 8 | 1, 5 | 95 | 34 |
| 274 | 4 | 2, 0 | 365 | 17 |
| Nine roots in $Q_7$ | 7 | 4, 0 | 757 at $r=142$ | 5 |

For example, $p_2(142)=189$ is divisible by 3. The next candidate, $p_4(142)=757$, can branch again. By comparison, 47 has eligible predecessors 31 and 125.

For $C_N(t)=|\{j\ge0:2^jt\le N\}|$, each of the twelve roots satisfies the exact identity

$$
B_N(r)=C_N(r)+
\sum_{\substack{e\ge1\\2^er\equiv1\ (9)}} C_N(p_e(r))+
\sum_{\substack{e\ge1\\2^er\equiv4,7\ (9)}} B_N(p_e(r)).
$$

The first two terms together are $O_r((1+\log N)^2)$. The last sum groups starts by the last odd integer before reaching $r$. A small start can visit an odd state above $N$, so truncating the sum at $p_e\le N$ can discard valid starts.

### 3.2. A reciprocal-size model

Approximate $B_N(p)/N$ by a common constant times $1/(p+1/3)$. Since $p+1/3=2^er/3$, the weight is the reciprocal of the linear expansion factor times $1/r$. A smaller root leaves more room under a given cutoff for the same sequence of expansion factors. Congruence conditions farther up the tree can change, so proportionality remains a hypothesis.

$$
w(r)=\sum_{\substack{e\ge1\\2^e r\equiv4,7\ (9)}}\frac3{2^e r}.
$$

For example, $21\cdot47\,w(47)=63(2^{-1}+2^{-3})/(1-2^{-6})=40$. Writing $w(E)=\sum_{r\in E}w(r)$ gives

$$
\begin{aligned}
q_0&=\frac{w(P)}{w(P)+w(Q)-w(J)}\\
&=\frac{40/47+34/143}{40/47+34/143+17/274+5\sum_{r\in Q_7}1/r-21w(J)}\\
&=0.8537156615846\ldots
\end{aligned}
$$

The model correction $w(J)\simeq1.9231\times10^{-12}$ provides no upper bound on the true density of skipped crossings.

| Weighting rule | Estimated A share |
|---|---:|
| Equal weights on all twelve roots | 16.6667% |
| Weight $1/r$ on each root | 49.7489% |
| Weight $1/(p+1/3)$ on odd predecessors selected modulo 9 | 85.3716% |
| Weight $1/p$ on the same predecessors | 85.4624% |
| Two odd generations with terminal weight $1/p$ | 89.0948% |
| Three odd generations with terminal weight $1/p$ | 89.9899% |

The last three rows use $e\le48$ at every generation. At each root $r$ the sum of child weights $1/p$ is at most $6/r$, with at most $6\cdot2^{-48}/r$ coming from $e>48$. At depth $d$, the omitted weight per root is therefore bounded by $d\,6^d2^{-48}/r$. This bound concerns numerical truncation only. Going deeper by a fixed number of generations need not improve model accuracy.

### 3.3. Cancellation in the aggregate

At one billion, the two branches contribute **61.2972% and 24.0669%** of the denominator. Their model shares are **66.7293% and 18.6422%**. The discrepancies have opposite signs and magnitudes of about 5.4 percentage points. Agreement in the sum therefore gives little support for proportionality on each branch.

Set $W_A=w(P)$ and $W_B=w(Q)-w(J)$. Define

$$
g_A(N)=\frac{A_N}{NW_A},\qquad
g_B(N)=\frac{D_N-A_N}{NW_B},\qquad
\lambda_N=\frac{g_A(N)}{g_B(N)}.
$$

Whenever $0\lt A_N\lt D_N$, the following identity holds.

$$
\frac{A_N}{D_N}=\frac{q_0\lambda_N}{1-q_0+q_0\lambda_N}.
$$

At $N=10^9$, $g_A=5.013559$, $g_B=5.016562$ and $\lambda_N=0.9994013$. The two aggregate multipliers are close here. The algebraic identity gives no forecast of their difference at larger cutoffs.

## 4. Conditional limit under natural-density assumptions

**The limiting conclusions in Sections 4 and 5 depend on external results.** The proofs of those results have not been independently checked in full here. The finite counts and identities in Sections 1–3 are independent of these assumptions.

1. **Existence.** Assume the natural-density result attributed to Leen, Theorem 2, in Petojević and Tamura [1, Remark 12.31]. A set whose membership is invariant under the Collatz map above some threshold has a natural density. For $n>r$, we have $n\in H_r\iff T(n)\in H_r$. Hence $d_r=\lim_{N\to\infty} B_N(r)/N$ exists under this assumption.
2. **Positivity.** Assume Mazur [2, Theorem 1.1], which gives positive lower natural density for the set of starts visiting a fixed positive target indivisible by 3 under the ordinary Collatz map. If an ordinary trajectory visits $2r$, its next state $r$ is retained by the shortcut map. Thus $d_r>0$ for $3\nmid r$. If $3\mid r$, only successive doublings occur in reverse and $d_r=0$.

Write $d(E)=\sum_{r\in E}d_r$. The finitely many exceptional values disappear upon division by $N$, giving

$$
\boxed{
q_\infty=\lim_{N\to\infty}\frac{A_N}{D_N}
=\frac{d_{47}+d_{143}}{d_{103}-d(J)}
=\frac{d(P)}{d(P)+d(Q)-d(J)}.
}
$$

The denominator density is at least $d_{47}>0$. The shortcut path

$$
757\to1136\to568\to284\to142\to71\to107\to161
$$

has final block lengths **$(5,1,1)$**, since $3\cdot757+1=2^5\cdot71$. Every member of $H_{757}$ therefore contributes a non-A crossing, and $d_{757}>0$. It follows that $0\lt q_\infty\lt1$.

Only 486, 1461 and 4392 in $U$ are divisible by 3. The other eight imply $d(J)>0$. Under these assumptions, requiring the specified crossing gives a **strictly larger limiting A share** than using all visits to 103 as the denominator. Subtracting only the 36 low points would miss this difference. Its magnitude remains undetermined.

## 5. Correcting the weights at individual branch points

Use a cutoff $M$ on the integer values of the nodes receiving corrections. This differs from a fixed generation depth. Define

$$
\begin{aligned}
\Delta(x)&=\sum_{T(y)=x}w(y)-w(x),\\
F_M(r)&=w(r)+\sum_{\substack{x\in H_r\\x\le M}}\Delta(x),\\
q_M^*&=\frac{F_M(P)}{F_M(P)+F_M(Q)-F_M(J)}.
\end{aligned}
$$

Here $F_M(E)$ sums over the roots in $E$, and the ratio requires a nonzero denominator. At $M=0$ the ratio equals $q_0$ from Section 3. The difference $\Delta(x)$ measures the total child weight minus the parent weight. The term $w(2x)$ accounts for all exponents $e\ge2$ in $w(x)$. Consequently, if $p=(2x-1)/3$ is integral and $3\nmid p$,

$$
\Delta(x)=w(p)-\frac{3}{2x}.
$$

In every other case $\Delta(x)=0$. The calculation needs just nine coefficients.

$$
w(x)=\frac{c_{x\bmod9}}{x},\qquad
(c_0,\ldots,c_8)=\frac1{21}(0,20,40,0,17,10,0,5,34).
$$

### A finite boundary identity

Take **$M\ge\max\{r,T(r)\}$**. This condition keeps the root itself out of the second sum below. Every point of $H_r$ except $r$ maps into $H_r$. Cancel the weights of edges with both endpoints at most $M$. The initial $w(r)$ cancels the negative term at the root, leaving

$$
F_M(r)=
\sum_{\substack{x\in H_r\\M/2\lt x\le M}} w(2x) -
\sum_{\substack{x\in H_r,\ x\ \mathrm{odd}\\(2M-1)/3\lt x\le M}} w(x).
$$

The first sum describes even inputs above $M$ entering the range. The second describes odd inputs in the range leaving it. This identity includes paths that briefly exceed $M$ and return. The [follow-up study](../cancellation103/README.md) uses a different cutoff that stops each inverse path on its first excursion above $M$.

### Conditional convergence

Assume also the equidistribution property in [1, Proposition 12.16]. In each residue class modulo 9, the count of members of $H_r$ up to $X$ is $d_r X/9+o(X)$. Since $2m\in H_r\iff m\in H_r$ except possibly at $2m=r$, and doubling permutes the classes modulo 9, the odd members in each class number $d_r X/18+o(X)$.

The coefficients $c$ have mean $2/3$. For a set with counting function $\alpha X+o(X)$, partial summation gives a reciprocal sum of $\alpha\log(1/a)+o(1)$ over $aM\lt n\le M$ for fixed $0\lt a\lt1$. Applying this to the two boundary sums gives limits $d_r\log(2)/3$ and $d_r\log(3/2)/3$, respectively. Subtraction gives

$$
\boxed{F_M(r)\longrightarrow \frac{\log(4/3)}3\,d_r,\qquad q_M^*\longrightarrow q_\infty.}
$$

The argument requires no random choice of predecessors. Many initial weights admit a correction with a similar limit. Consequently the convergence argument gives no accuracy guarantee for the initial approximation.

| Cutoff $M$ | Corrected estimate $100q_M^*$ | Observed $100A_M/D_M$ |
|---:|---:|---:|
| 0 | 85.371566% | — |
| 4,614 | 83.370330% | 86.312640% |
| 100,000 | 84.377530% | 85.559567% |
| 1,000,000 | 85.900424% | 85.567314% |
| 10,000,000 | 85.318622% | 85.414881% |
| 100,000,000 | 85.398182% | 85.384146% |
| 1,000,000,000 | 85.355527% | 85.364086% |

At $M=10^9$, the correction factors are $F_M(P)/W_A=0.480532$ and $(F_M(Q)-F_M(J))/W_B=0.481149$. Both groups retain about half their initial weights. The corrected and observed columns use the same predecessor sets, so their comparison is not an independent prediction test.

### An open quantitative problem

For $h(t)=t(1-q_0)/((1-t)q_0)$, the proposed bounds $0.853\le q_\infty\le0.855$ are equivalent, under Section 4's assumptions, to

$$
h(0.853)\le
\frac{d(P)/W_A}{(d(Q)-d(J))/W_B}
\le h(0.855).
$$

The endpoints are approximately 0.994297 and 1.010375. Bounding this ratio of two aggregate factors would suffice without a common formula for every branch density. The finite computations leave these limiting bounds open.

## 6. Reproduction

Run the following commands from the directory containing this document.

### Direct block checks

[verify.py](verify.py) uses Python 3.10 or later and only the standard library. Leave assertions enabled. The first command checks through 100,000 and the second through one million.

```console
python -B verify.py
python -B verify.py 1000000
```

For every start, the program compares the directly generated block sequence with the inverse classification. It also checks the two forms of the corrected sum in Section 5. Separate tests use arbitrary-precision integers for all 11 high exclusion points and their immediate predecessors. The functions `classify` and `split` handle paths through those points. The direct check has been run through one million.

### Fast integer scan

[run.ps1](run.ps1) uses PowerShell 7 and `Add-Type` to compile [Collatz103.cs](Collatz103.cs). Choose the default cutoff of ten million or the full cutoff of one billion. The scan uses one thread.

```powershell
./run.ps1
./run.ps1 -Limit 1000000000
```

Lines beginning with `#` give the initial weight ratio and the range extrema. The other lines use the column order of [counts.csv](counts.csv). The billion-start run reports all intervals. An excessive step count, an overflow or a high exclusion hit stops the scan with an exception.

The program caches results at small shared states. For $2^{25}\le x\lt10^{10}$ it uses the low ten bits to advance ten shortcut steps together. During the jump, the state is at least $x/2^{10}\ge32768$ and below $(3/2)^{10}(x+1)\lt161\cdot2^{32}$. The jump therefore cannot miss a small root or a high exclusion point. Outside this range, the program checks each step. The full scan completed through one billion.

### Reading the data

- [counts.csv](counts.csv) records `N`, the cutoff, `D`, the crossing count, and `A`, the pattern A count. The `A161` and `A485` columns include the respective exceptional starts 142 and 430 when in range. The `percent` column is the cumulative A share multiplied by 100.
- `low` and `leaps` count the two exclusions from Section 2. The `B` columns give the predecessor counts of the indicated roots, including the roots themselves when in range. The `stem` column counts the members of $S$ at most $N$.
- `flux_A` and `flux_rest` give the corrected sums in Section 5, computed in double precision. The `flux_ratio_pct` column reports the resulting model estimate as a percentage.
- [ranges.csv](ranges.csv) records the minimum and maximum cumulative shares over each inclusive interval of cutoffs. Integer cross-products compare the fractions, and ties retain the earliest cutoff.
- The [cross-study checker](../check_links.py) compares numerators, denominators and all shared branch counts at matching cutoffs across studies.

## References

1. A. Petojević and S. Tamura (2026), [Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps](https://arxiv.org/pdf/2611.39424), Proposition 12.16, Remark 12.31 and reference 23. The density-existence assumption follows the account of D. Leen, [Brownian motion in Collatz orbits](https://doi.org/10.5281/zenodo.23269488), Theorem 2, in that remark. The original Leen manuscript was not consulted directly.
2. L. Mazur (2026), [Positive Lower Density of Collatz Predecessors](https://www.proofatlas.ai/papers/positive-lower-density-collatz-predecessors/paper-v1.pdf), Theorem 1.1. This supplies the lower-density input. Existence of a natural density is a separate assumption in Section 4.
