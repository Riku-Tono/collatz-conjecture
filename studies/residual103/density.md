# From congruence error to natural density

[One-step error](README.md) · [Proposition D](proof.md) · [日本語](../../ja/density.md)

This unrefereed argument uses [Proposition D](proof.md). For each fixed target $r$ let $f=V_r$ indicate a visit, including time zero, with the shortcut orbit stopped at the first 1. No assumption of universal arrival at 1 is needed. We obtain a number $d_r\in[0,1]$ with

$$
\frac1X\sum_{1\le x\le X}f(x)=d_r+O_r(1/\log\log X).\tag{N}
$$

Positivity for the ratios in `5 uses a separate result. The bound here gives no useful numerical value for $d_{103}$.

## 1. An equation in logarithmic coordinates

Set $\alpha=\log_2 3$ and $\beta=\alpha-1\in(0,1)$. Define

$$
F(t)=2^{-t}\sum_{1\le x\le 2^t}f(x),\qquad
R(t)=F(t)-\tfrac12 F(t-1)-\tfrac12 F(t+\beta).
$$

With $X=2^t$, splitting into even and odd starts expresses $R(t)$ as $1/X$ times the discrepancy for residue 2 up to $3X/2$, plus $O_r(1/X)$ for the exceptional starts and endpoint. Bound the part up to $\sqrt X$ trivially and apply (D1) above $\sqrt X$ with $\eta=1$. Thus

$$
R(t)=O_{r,A}(t^{-A})\qquad(t\to+\infty,\ A\gt0).\tag{1}
$$

Also $0\le F\le1$ and for $|u|\le1$,

$$
|F(t+u)-F(t)|\le2(\log 2)|u|+2^{1-t}.\tag{2}
$$

For cutoffs $a\le b$, changing the denominator costs at most $(b-a)/b$ and the extra terms contribute at most $(b-a+1)/b$.

## 2. Fixing the constant component

Define the locally absolutely continuous function

$$
J(t)=\tfrac12\left(\int_{t-1}^{t} F(v)\,dv-\int_t^{t+\beta}F(v)\,dv\right).
$$

Then $J'=R$ almost everywhere and $J$ vanishes sufficiently far to the left. Integrating (1) with exponent $A+2$ gives

$$
J(t)=J_\infty+O_{r,A}(t^{-A}),\qquad J_\infty=\int_{\mathbb R}R(v)\,dv.\tag{3}
$$

To recover $F(t)$ from these integrals we still need control of local variation.

## 3. Two approximate periods

Iterate the equation for $F$ with $m=\lfloor t/2\rfloor$ steps. All intermediate arguments are at least $t/2$, so

$$
F(t)=\sum_{j=0}^m p_j F(t-m+j\alpha)+O_{r,A}(t^{1-A}),\qquad
p_j=2^{-m}\binom mj .
$$

Expand $F(t+\alpha)$ with the **same** $m$. The sample points shift by one index. Extend $p$ by zero. Unimodality and the central binomial coefficient estimate give $\sum_{j\in\mathbb Z}|p_j-p_{j-1}|=2\max p_j=O(m^{-1/2})$. Apply (1) also at $t+1$, where the two terms are $F(t)$ and $F(t+\alpha)$. Hence

$$
F(t+\alpha)-F(t)=O_r(t^{-1/2}),\qquad F(t+1)-F(t)=O_r(t^{-1/2}).\tag{4}
$$

## 4. Filling a unit interval

Take $N=\lfloor t^{1/4}\rfloor$. By the pigeonhole principle applied to the fractional parts of $j\alpha$ for $0\le j\le N$, choose coprime $p,q$ with $1\le q\le N$ and $|q\alpha-p|\le1/N$. Distinct integer powers give

$$
1\le|3^q-2^p|\le2(\log2)3^q/N,
$$

so $q\gg\log N$. The fractional parts of $jp/q$ for $0\le j\lt q$ cover the grid of step $1/q$, and $|j\alpha-jp/q|\le1/N$. For any $|u|\le1$ choose such a $j$ and $|\ell|\le2N+2$ with $|u-(j\alpha-\ell)|\le 1/q+1/N$. Use (4) forwards or backwards $O(N)$ times at arguments $t+O(N)$, then (2) for the remaining displacement. This gives

$$
\sup_{|u|\le1}|F(t+u)-F(t)|\ll_r N/\sqrt t+1/q+1/N+2^{-t}\ll_r 1/\log t.
$$

Consequently $J(t)=(1-\beta)F(t)/2+O_r(1/\log t)$. Equation (3) and $1-\beta\gt0$ give (N), with

$$
d_r=\frac2{2-\log_2 3}\int_{\mathbb R}R(v)\,dv.
$$

## 5. A conditional share at 103

For each fixed $\lambda\gt1$, the visit rate in $(2^t,\lambda2^t]$ is

$$
g_r(t)=\frac{\lambda F_r(t+\log_2\lambda)-F_r(t)}{\lambda-1}.
$$

It converges to $d_r$ and satisfies both estimates (4). Here we invoke [Lech Mazur's positive lower density theorem](https://www.proofatlas.ai/proofs/artifact.collatz.predecessors_positive_lower_density.v001.html) for ordinary Collatz predecessors. Shortcuts omit only even values. After reaching 1 the ordinary orbit stays in $\{1,4,2\}$. Thus visits to odd targets above 1 agree under both conventions. For the odd targets $31,47,95,103,125,143$, all coprime to 3, the densities in (N) are positive. We did not rebuild the external formal proof.

Consider the odd landing seven shortcut steps before 103. Count consecutive unit blocks ending at that landing as in the [unit-run study](../unit-runs/Research-note.md). The odd landings are 161, 485 and 1461. Inverting a unit odd step requires $y\equiv2\pmod 3$ and then gives $(2y-1)/3$.

* Three such steps give $47\to71\to107\to161$ or $143\to215\to323\to485$.
* A fourth gives 31 or 95. A fifth gives only 63, whose predecessors are $63\cdot 2^j$.
* An initial even block of length one contributes exceptions 142 and 430 at three steps, 94 and 286 at four, and 62 and 190 at five. None exceeds 430. Branches at equal depth are disjoint because 103 reaches 1 without revisiting itself.

For $2^t\gt430$ and $g_{47}(t)+g_{143}(t)\gt0$, both true for sufficiently large $t$, the fraction with exactly three unit blocks among those with at least three satisfies

$$
p_3(t)=1-\frac{g_{31}(t)+g_{95}(t)}{g_{47}(t)+g_{143}(t)}
\longrightarrow 1-\frac{d_{31}+d_{95}}{d_{47}+d_{143}}\in(0,1).\tag{5}
$$

Indeed $125\to188\to94\to47$ supplies a positive-density subset of the 47 branch disjoint from the one through 31. The number with at least five is $O_\lambda(1)$ in this interval. The limiting share with exactly four is therefore the complement of (5). Which share is larger remains open. The denominator here differs from that of the [overall A share among crossings](../../README.md).

## 6. Consequence for frequency 53

Let $g$ be $F_r$, $g_r$ or $p_3$. For the last choice the eventual positive lower bound on the denominator transfers (4) to the ratio. For nonzero integer $k$ put

$$
c_k(t)=\int_0^1g(t+u)e^{-2\pi i ku}\,du.
$$

By (4), $c_k(t+\alpha)=c_k(t)+O(t^{-1/2})$. Alternatively, substituting $v=u+\alpha$ gives a factor $e^{2\pi i k\alpha}$ and integrates over $[\alpha,\alpha+1]$. Reduce $v$ modulo 1 using (4) at most twice. Thus

$$
|c_k(t)|\ll_{r,\lambda}\frac1{\sqrt t\,|\sin(\pi k\log_2 3)|}.\tag{6}
$$

The implied constant is independent of $k$. At 53 the sine has magnitude about 0.00946, making this **upper** bound weaker. It supplies no lower bound. For a fixed number of geometric subdivisions the nonconstant discrete coefficients tend to zero at $O_m(1/\log t)$ by (N), even with bounded endpoint rounding. Equation (6) concerns an integral. Neither estimate applies to the [single-depth inverse sum](../inverse53/README.md) or to the normalization of the [complex projection](../projection53/README.md).

## 7. Related work

No priority claim is intended. The [CLT formalization](https://github.com/Stargazer07817/CLT) lists `density_pos`, states its analytic inputs and credits Allikvere for retaining the division sum via pair sums. See also [*Same Shadows, Different Forests*, Corollary 4 and the discussion of predecessor sets](https://www.preprints.org/manuscript/202610.2552/v2). Neither work is a premise in the derivation of (N) here.
