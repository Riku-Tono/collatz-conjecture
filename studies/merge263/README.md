# How two inverse branches add at 263

[日本語](../../ja/merge263.md) · [Complex coefficient](../projection53/README.md) · [Doubling chains](../pairing53/README.md) · [Verification](check.py)

The two predecessors of 263 are 175 and 526. At $X=2^{23}$ their complex coefficients make an angle of about $146^\circ$. Adding them gives a vector **shorter than the 175 contribution and longer than the 526 contribution**. The sum turns by about $12^\circ$ from the longer vector and by nearly $134^\circ$ from the shorter one.

## Why the coefficients add

Let $T$ halve even inputs and send odd $n$ to $(3n+1)/2$. Let $V_r(n)$ indicate a visit to $r$ from $n$, including the start and stopping at the first 1. Use the [root](../projection53/README.md) $z\approx0.99302589338+480.49477314575\,i$ with $a=2^{-z}$, $b=(3/2)^z/3$, $a+b=1$ and $d=a\ln2-b\ln(3/2)$. Write

$$
dC_r=a\sum_{X/2\lt n\le X}V_r(n)n^{-z}
-b\sum_{X\lt n\le3X/2}V_r(n)n^{-z}.
$$

Both ranges exclude 263 itself. Every visit arrives through exactly one of the two predecessors, because the orbit from 263 reaches 1 without returning. Thus $V_{263}=V_{175}+V_{526}$ on these ranges. The integer counts and the complex sums both add.

| Target | Visits from $(X/2,X]$ | Visits from $(X,3X/2]$ |
|---|---:|---:|
| 175 | 1,329,790 | 1,328,705 |
| 526 | 41,447 | 41,560 |
| 263 | 1,371,237 | 1,370,265 |

## What the angle implies

Put $A=C_{175}$, $B=C_{526}$, $S=C_{263}=A+B$ and $p=\Re(A\overline B)$. For $\lvert A\rvert\gt\lvert B\rvert\gt0$, the longer vector has positive inner product with $S$ since $\lvert A\rvert^2+p\gt0$. Three separate tests follow from expanding $\lvert S\rvert^2$ and taking the inner product with $B$.

* $S$ is shorter than $A$ exactly when $p\lt-\lvert B\rvert^2/2$.
* $S$ is shorter than **both** exactly when $p\lt-\lvert A\rvert^2/2$.
* The angle from $B$ to $S$ exceeds $90^\circ$ in magnitude exactly when $p\lt-\lvert B\rvert^2$, or equivalently $\lvert S\rvert^2+\lvert B\rvert^2\lt\lvert A\rvert^2$.

Here $0.289165433220\lt\lvert B/A\rvert\lt0.289165433221$. The reverse triangle inequality already gives $\lvert S\rvert\gt\lvert B\rvert$. The check also proves the squared-length inequality in the third test. Directed principal angles, positive counterclockwise, have the following bounds in degrees.

| Ratio | Lower | Upper |
|---|---:|---:|
| $B/A$ | 145.91548942 | 145.91548943 |
| $S/A$ | 12.02892631 | 12.02892632 |
| $S/B$ | −133.88656312 | −133.88656311 |
| $S/C_{103}$ | −0.44465656 | −0.44465652 |

## The small residual angle from 103

Along $103\to155\to233\to350\to175$, the other predecessors at the first three steps are 310, 466 and 700. Only 350 feeds 175. Repeating the disjoint partition gives

$$
S=C_{103}+C_{310}+C_{466}+C_{700}+C_{526}.
$$

Subtracting the angle of $S/A$ from that of $S/C_{103}$ gives $\arg(A/C_{103})\approx-12.474^\circ$. The subsequent turn of $+12.029^\circ$ leaves about $-0.445^\circ$. The component of the four added terms perpendicular to $C_{103}$, in units of $\lvert C_{103}\rvert$, is $\Im(S/C_{103})$. The last angle in the table makes it strictly negative. This single cutoff rules out an identity forcing exact cancellation of that component. It says nothing about its limit.

## Reproduction

Run from the repository root with Python 3.10+ and assertions enabled.

~~~console
python -B studies/merge263/check.py
~~~

The [check](check.py) classifies starts by the first of seven targets visited and replays each target's orbit. It sums $dC_r$ using [integer disk arithmetic](../projection53/certify.py). The common nonzero factor $d$ cancels in ratios. On each cell $(l,h]$ of width at most $l/4096$, the degree-11 expansion about $h$ has error per term at most $6(492/4096)^{12}/(5l\cdot12!)$, since $\lvert z+j\rvert\lt492$ for $0\le j\le11$ and $t^{-\Re z}\le6/(5t)$ here. The code encloses each ratio $v$ and bisects the appropriate half-circle using the sign of $\Im(v e^{-i\theta})$.
