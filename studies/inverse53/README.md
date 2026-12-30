# Inverse paths and the frequency maximum at depth 32

[Overview](../../README.md) · [日本語](../../ja/inverse53.md) · [Amplitude bounds](amplitudes.csv) · [Verification](check.py)

Consider all positive integers that reach a target $r$ in exactly $j$ shortcut steps. Give each start $n$ weight $r/n$ and measure its position by $\log_2(n/r)$. We compare integer frequencies $1\le k\le305$, in cycles per doubling.

* **Theorem.** At every depth $J\ge32$, frequency 53 uniquely maximizes the modulus of the complex coefficient averaged over the odd targets in $[3^J,3^{J+1})$.
* **Finite counterexample to a fixed-target extension.** At $r=103$ and $J=32$, frequency 5 uniquely maximizes the modulus. Frequency 53 ranks 44th. The calculation includes all 18,230 preimages.

The target set in the theorem grows with depth. The average is taken **before** the modulus. In particular, 103 lies outside the target set at depth 32. The counterexample rules out extending the conclusion to every fixed target.

## The phase of one path

Use $T(x)=x/2$ for an even input and $T(x)=(3x+1)/2$ for an odd input. Stop at the first 1. Set $\alpha=\log_2 3$ and define

$$
G_{r,j}(s)=\sum_{\substack{n\ge1\\T^j(n)=r}}
\frac{r}{n}\exp\left(-s\log_2\frac{n}{r}\right).
$$

Here $j$ counts all shortcut steps. In the [bounded odd-step study](../fixed-depth/README.md) the bound applies only to steps with an odd input.

For a path with $h$ odd inputs, multiplying the step ratios gives

$$
\log_2(n/r)=j-h\alpha-E,\qquad
E=\sum_{\substack{0\le t\lt j\\x=T^t(n)\ \mathrm{odd}}}
\log_2\left(1+\frac{1}{3x}\right).
$$

At $s=2\pi i k$ the phase factor becomes $\exp(2\pi i (h(k\alpha-m)+kE))$ for any integer $m$. The difference $53\alpha-84$ is about $0.00301$ cycles per odd step. A single small input can contribute far more through $E$. For instance, $41\to62$ contributes $53\log_2(124/123)$, about $0.619$ cycles.

## Proof for the target average

Write $\mathcal R_J$ for the odd integers in $[3^J,3^{J+1})$. For $0\le j\le J$ put

$$
F_{J,j}(s)=3^{-J}\sum_{r\in\mathcal R_J}G_{r,j}(s),\qquad
Q(s)=\frac{e^{-s}+e^{(\alpha-1)s}}{2}.
$$

**Weight of one parity word.** A word of length $j$ with $h$ odd inputs gives $2^j r=3^h n+d$, where $0\le d\le3^j-2^j$. The offset starts at zero. Extending a word of length $t$ leaves $d$ unchanged for an even step and replaces it by $3d+2^t$ for an odd step. Taking every step odd gives the upper bound.

The integrality of $(2^jr-d)/3^h$ selects one residue class of $r$ modulo $3^h$. It also enforces every intermediate step. A final odd step forces $2r\equiv1\pmod3$ and gives the odd predecessor $(2r-1)/3$. A final even step gives $2r$. In either case the remaining congruence is precisely that for the shorter word. Each predecessor is positive. No path through 1 can reach these targets. A return to $r$ in $1\le j\le J$ would force $(2^j-3^h)r=d$ with $0\le d\lt r$, which is impossible.

The $3^J$ targets, spaced two apart, form a complete residue system modulo $3^J$. Exactly $3^{J-h}$ targets admit each word. Write

$$
\frac{n}{r}=\frac{2^j}{3^h}(1-u),\qquad
0\le u=\frac{d}{2^jr}\le\frac{(3/2)^j-1}{3^J}\lt2^{-J}.
$$

At $u=0$ the fraction of compatible targets times the weight is $3^{-h}3^h2^{-j}=2^{-j}$. Summing over words by the binomial theorem gives $Q(s)^j$. The exact summand includes a factor $(1-u)^{-1-s/\ln2}$. Bounding its derivative for $s=2\pi i k$, $1\le k\le305$, and $J\ge2$ gives

$$
\lvert F_{J,j}(s)-Q(s)^j\rvert
\le(1+2\pi k/\ln2)(1-2^{-J})^{-2}2^{-J}\lt6000\cdot2^{-J}.
$$

**Gap at frequency 53.** We have $\lvert Q(2\pi i k)\rvert=\lvert\cos(\pi k\alpha)\rvert$. Integer powers of 2 and 3 give

$$
\frac1{350}\lt53\alpha-84\lt\frac1{300},\qquad
\frac1{800}\lt485-306\alpha\lt\frac1{600}.
$$

Since $53\cdot485-306\cdot84=1$, every integer pair $(m,k)$ has the form $a(84,53)+b(485,306)$ with integers $a,b$. When $1\le k\lt306$ and $b\ne0$, the signs of $a$ and $b$ are opposite. The approximation errors add in magnitude, giving $\lvert k\alpha-m\rvert\gt1/350+1/800\gt1/250$. For $b=0$ and $k\ne53$ the distance exceeds $2/350$.

It follows that $\lvert Q(2\pi i\,53)\rvert\gt A=1-1/18000$, using $\cos x\ge1-x^2/2$ and $\pi^2\lt10$. Every competitor has modulus below $B=1-1/15000$, since $\cos(\pi/250)\lt\cos(3/250)\le1-(3/250)^2/2+(3/250)^4/24$. Thus at depth $j=J$,

$$
A^J-B^J\ge A^{J-1}(A-B)=A^{J-1}/90000\gt12000\cdot2^{-J}.
$$

The last inequality holds at 32 and persists because $A\gt1/2$. This exceeds the sum of the two error bounds, proving the claim. At $k=306$ the distance to the nearest integer is even smaller than at 53, so the frequency range matters.

## The characteristic equation

For $0\lt\sigma=\Re s\lt\ln2$, strict convexity and $Q(0)=Q(\ln2)=1$ give $Q(\sigma)\lt1$. The same derivative argument bounds the error at depth $j$ by $O_s(2^{-J})Q(\sigma)^j$. Summing the geometric series yields

$$
\lim_{J\to\infty}\sum_{j=0}^J F_{J,j}(s)
=\frac1{1-Q(s)}=\frac{2e^s}{2e^s-1-e^{\alpha s}}.
$$

With $z=1+s/\ln2$, the pole equation is $2^{-z}+(3/2)^z/3=1$. On the imaginary $s$ axis a pole requires $e^s=e^{\alpha s}=1$, hence $s=0$ by irrationality of $\alpha$. A maximum at an integer frequency does not establish an exact period. The [complex coefficient for visits to 103](../projection53/README.md) uses a root near 53.007126 cycles per doubling.

## Direct check at 103

Starting from $\{103\}$, replace each $y$ by $2y$ and, when $y\equiv2\pmod3$, also by $(2y-1)/3$. These exhaust the possible predecessors. As $T$ is a function, distinct parents have disjoint preimages. After 32 rounds the code evaluates $G_{103,32}(2\pi i k)$ independently of the target-average approximation. There is no height cutoff.

| Frequency | Lower bound on modulus | Upper bound on modulus |
|---:|---:|---:|
| 5 | 3.484611542516 | 3.484611542517 |
| 53 | 0.661071998628 | 0.661071998629 |

All other upper bounds are below the lower bound for 5. Exactly 43 lower bounds exceed the upper bound for 53, and the remaining 261 competitors lie strictly below 53. These statements concern one target and one depth.

### Error bounds for the computation

All calculations use integers or rational numbers. Let $L=2^{72}$ and $\epsilon=1/L$.

1. Scale $103/n$ by a power of 2 to $a/b\in[1,2)$. Integer frequencies remove the whole turns. With $t=(a-b)/(a+b)\le1/3$, approximate $\ln(a/b)$ by $2\sum_{\ell=0}^{23}t^{2\ell+1}/(2\ell+1)$. The tail is at most $2(9/8)3^{-49}/49\lt\epsilon$. Rounding down $t$ costs at most $\epsilon$. Successive powers have error at most $3\epsilon$ by the recurrence $e_{j+1}\le e_j/3+2\epsilon$. Each division adds at most $\epsilon$, giving a total bound of $193\epsilon$. The same bound holds for $\ln2$.
2. The computed denominator is at least $1/2$, and the exact log ratio is at most 1. The ratio error is at most $772\epsilon$. Reduce the computed angle by quadrants. Machin's formula and alternating arctangent series enclose $\lfloor L\pi\rfloor$. Angle error including rounding is at most $(2\pi\cdot772+2)\epsilon$. On $[0,\pi/2]$ the exponential series through degree 32 has remainder at most $(8/5)^{33}/33!\lt\epsilon$. The error per term is at most $4\epsilon$ by $e_j\le(8/5)e_{j-1}/j+\epsilon$ with $e_0=0$. Thus the unit complex factor has error below $8192\epsilon$.
3. Start each term at its weight $w=103/n$ rounded down. Each of at most $K=305$ complex multiplications costs at most $2\epsilon$ in rounding and $8192w\epsilon$ from the unit factor. Prior error grows by at most $1+8192\epsilon$ per step, with $(1+8192\epsilon)^K\lt2$. The code verifies $\sum w\lt10$ by rounding each weight upward. Summation is exact. Including the final integer square root, the absolute error of each modulus is at most

$$
\epsilon\left[2\left((1+2K)\cdot18230+8192K\cdot10\right)+1\right]\lt10^{-12}.
$$

Run from the repository root using Python 3.10+ with assertions enabled.

~~~sh
python -B studies/inverse53/check.py
~~~

The check verifies the power inequalities and replays every parity word through length 7. It regenerates all 305 intervals, rounds their endpoints outward in units of $10^{-12}$ and checks the [saved table](amplitudes.csv). Add `--csv` to print the regenerated table to standard output.
