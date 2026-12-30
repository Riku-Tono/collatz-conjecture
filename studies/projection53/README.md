# A nonzero complex coefficient for visits to 103

[日本語](../../ja/projection53.md) · [Inverse paths and frequency 53](../inverse53/README.md) · [Cancellation on each doubling chain](../pairing53/README.md)

**Finite result.** Let $U=2^{23}$ and $V=2^{29}$. For every **real** $X$ with $U\le X\le V$, the coefficient defined below satisfies

$$
0.02927\lt |C(U)|\lt 0.02928,\qquad
|C(X)-C(U)|\lt 0.000828.
$$

In particular, $C(X)$ stays nonzero and its displacement from $C(U)$ is less than 3% of $|C(U)|$. The calculation bounds the complex difference, including phase. It leaves open the existence and value of a limit at infinity.

## What the coefficient measures

Use the shortcut map $T(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$. Stop at the first 1. Let $f(n)$ indicate that the orbit visits $r=103$, including the initial state. Use the root

$$
2^{-z}+(3/2)^z/3=1,\qquad
z\approx 0.9930258933822917782+480.4947731457478065\,i.
$$

Writing $s=(z-1)\ln 2$ gives $2e^s=1+e^{s\log_2 3}$, the [characteristic equation](../inverse53/README.md). Its frequency $\Im s/(2\pi)$ is about 53.007126 cycles per doubling. Put

$$
\rho=\Re z,\quad w(t)=t^{-z},\quad a=2^{-z},\quad b=(3/2)^z/3,\quad
d=a\ln 2-b\ln(3/2).
$$

The identity $a+b=1$ gives two equivalent ways to compute $C$ from $W(X)=\sum_{1\le n\le X} f(n)w(n)$.

$$
\begin{aligned}
dC(X)&=W(X)-aW(X/2)-bW(3X/2)\\
&=a\sum_{X/2\lt n\le X} f(n)w(n)
-b\sum_{X\lt n\le 3X/2} f(n)w(n).
\end{aligned}
$$

The normalization can be checked on a continuous density. Replace the counting measure in the second line by $t^{v-1}\,dt$. For $v\ne z$ the result is

$$
\frac{X^{v-z}}{v-z}\left[1-2^{-v}-(3/2)^v/3\right].
$$

It vanishes at $v=1$ and every other characteristic root distinct from $z$. At $v=z$ its limit is $d$, so the normalized response is 1. The theorem uses the integer visits themselves. It gives no ordering of discrete Fourier amplitudes.

## The three terms at an even cutoff

The orbit of 103 reaches 1 without returning to 103. Thus $f(n)-f(Tn)=\mathbf 1_{n=r}$, with $f(1)=f(2)=0$. The even inputs in $W(X)$ account for $aW(X/2)$. The odd inputs map to $m=(3n+1)/2\equiv 2\pmod 3$, with $w(n)=3b\,w(m-1/2)$. For even $X\ge r$, the last such $m$ is $3X/2-1$. With $g(m)=(3\mathbf 1_{m\equiv 2\pmod 3}-1)f(m)$ we obtain

$$
\begin{aligned}
C(X)&=R+D(X)+H(X),\\
dR&=w(r),\\
dD(X)&=b\sum_{m\le 3X/2}g(m)w(m),\\
dH(X)&=3b\sum_{\substack{m\le 3X/2\\m\equiv 2\pmod 3}}
f(m)\left[w(m-1/2)-w(m)\right].
\end{aligned}
$$

Here $D$ accumulates the residue imbalance and $H$ records the shift due to the $+1$ in $3n+1$. The same decomposition applies to other targets $r\ge3$ whose orbits reach 1 without returning to $r$.

| Term at $U$ | Real part | Imaginary part | Modulus |
|---|---:|---:|---:|
| $R$ | −0.056145 | −0.037905 | 0.067743 |
| $D$ | −0.099819 | −0.194023 | 0.218194 |
| $H$ | +0.137695 | +0.209057 | 0.250329 |
| $C$ | −0.018269 | −0.022871 | 0.029272 |

[The check](check.py) evaluates $R,D,C$ directly, recovers $H=C-R-D$, and verifies each displayed complex value and modulus to within $10^{-6}$. The [doubling-chain proof](../pairing53/README.md) explains why portions of $D$ and $H$ cancel exactly.

## A bound between any two cutoffs

Let $X\ge U$, where $U$ is even and exceeds 103. Write $M=3U/2$, $N=3X/2$. Subtraction gives

$$
\begin{aligned}
d[C(X)-C(U)]&=bS(M,N)+E,\\
S(M,N)&=\sum_{M\lt m\le N}g(m)w(m),\\
|E|&\le
\frac{(3/2)^\rho |z|}{6\rho}(M-5/2)^{-\rho}+(U-1)^{-\rho}.
\end{aligned}
$$

Indeed, the odd inputs give $M+1/2\lt m\le N+1/2$ with $m\equiv 2\pmod 3$. The lower shift crosses no integer. The upper shift can add one term, with original input greater than $U-1$. For the remaining terms the change from $w(m-1/2)$ to $w(m)$ costs at most $|z|(m-1/2)^{-\rho-1}/2$ each. Integrating this decreasing bound over the preceding three units and dividing by three bounds the sum on the progression. The resulting integral can start at $M-5/2$.

**Convergence criterion.** The shift series defining $H$ converges absolutely and the extra upper term tends to zero. Hence convergence of $C(X)$ is equivalent to convergence of $S(M,\infty)$. For example, if $|\sum_{m\le t}g(m)|\le Kt^\theta$ with $\theta\lt\rho$, partial summation would give

$$
|S(M,\infty)|\le K\left(1+\frac{|z|}{\rho-\theta}\right)M^{\theta-\rho}.
$$

This power bound remains an assumption. At the real root $z=1$, $a=b=1/2$ and the two harmonic sums defining $dC$ are bounded. The same difference identity then gives $\sum_{M\lt m\le N}g(m)/m=O(1)$ uniformly for $N\ge M\ge160$, since moving $M$ to the previous multiple of three has bounded cost.

## Checking all real cutoffs

The proof uses integer counts and outward error bounds. Floating-point output serves only as a display.

1. **Root.** [The arithmetic module](certify.py) uses complex disks with coordinates and radii in units of $1/Q$, $Q=2^{176}$. It evaluates logarithms by 60 terms of the inverse hyperbolic tangent series with argument at most $1/3$. For the exponential, it divides the argument by 1,024, takes the degree-48 Taylor polynomial and squares ten times. Each truncation tail before squaring costs less than one unit. On the circle of radius $\lceil Q10^{-28}\rceil/Q$ around the specified dyadic center, the linear term of the characteristic equation dominates the constant term and remainder. The second derivative has modulus below 2 for $0\lt\Re z\lt1$. Rouché's theorem isolates one root. The disks verify $0.993\lt\rho\lt1$, $|z|\lt481$ and $|d|\gt0.148$.
2. **Integer input.** [The table](moments.csv) covers $2^{15}\lt n\le 3V/2$. Divide $(2^k,2^{k+1}]$ into 4,096 equal cells, stopping halfway through the last such interval. Each cell $(l,l+h]$ with midpoint $c=l+h/2$ stores $F_j=\sum f(n)(n-c)^j$ for $0\le j\le4$ and $G_j$ restricted to $n\equiv2\pmod3$. The Python check also computes visits through $2^{15}$ directly. In total 3,836,694 starts through $3U/2$ visit 103.
3. **Weights.** Expand $w$ about $c$ through degree four. The error per integer is bounded by
   $$
   \frac{6}{5l}\frac{485^5}{120(2\cdot4096)^5},
   $$
   since $|n-c|/l\le1/(2\cdot4096)$, $|z+j|\lt485$ for $0\le j\le4$, and $x^{-\rho}\le6/(5x)$ for $1\le x\le2^{30}$. The signed moments are $3G_j-F_j$ and the sum of absolute integer weights is $F_0+G_0$.
4. **Partial cells.** Starting at $M=3U/2$, the modulus of every signed prefix sum at a cell endpoint is below $0.000091135$. Any cut inside a cell differs from at least one endpoint by at most half the total absolute weight of the cell, bounded by $3(F_0+G_0)/(5l)\lt0.000131121$. This covers all real $X$ up to $V$.
5. **Conclusion.** The check verifies $|bS/d|\lt0.000748609$ and $|E/d|\lt0.000078985$. Their sum is below $0.000828$. The two sums defining $dC(U)$ use whole cells, so the same Taylor bounds also verify the asserted bounds on $|C(U)|$.

## Reproduction

From this directory, run [check.py](check.py) with Python 3.10+ and assertions enabled.

~~~console
python -B check.py
~~~

To rescan the integer input, run [moments.ps1](moments.ps1) with PowerShell 7.4+ from the same directory. It compares all 59,392 rows in memory and leaves the table unchanged.

~~~powershell
./moments.ps1
~~~

The scan fills a visit table below $2^{24}$ by following each start down to a smaller integer or to 103. From $2^{24}\le n\lt2^{55}$, the low 13 bits specify 13 steps. Each intermediate state is at least $2^{24-13}=2048$. Larger values take single steps. The scan fails on arithmetic overflow or an exceeded step limit. This is a computer-assisted proof with reproducible inputs and code.
