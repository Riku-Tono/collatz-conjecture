# A one-step congruence error at a fixed target

[日本語](../../ja/residual103.md) · [Inverse paths](../inverse53/README.md) · [Proof of the estimate](proof.md) · [Natural density](density.md) · [Complex coefficient](../projection53/README.md) · [Check](check.py)

How much of the frequency-53 component at 103 comes from the error made in **one** shortcut step? On the fixed grid below the visit rate has amplitude **4.614092 percentage points** at 53. The one-step error contributes an amplitude below **1/28,000** of that. The two rescaled visit rates in the equation still contain their own oscillations.

## An exact discrepancy

Stop at the first 1. Write $V_r(n)$ for the indicator of visiting $r$, including at time zero, and $B_r(I)$ for its sum over the integers of $I$. Let $P_r(I)=B_r(I)/|I|$ with real interval length $|I|$, and restrict $B_{r,2}$ to starts congruent to 2 modulo 3. For integers $a \lt b$ with $2a \gt \max(1,r)$ put $I=(2a,2b]$. One step sends even starts to every integer of $(a,b]$ and odd starts to $3a+2,3a+5,\ldots,3b-1$. Thus

$$
\begin{aligned}
 B_r(I)-B_r(I/2)&=B_{r,2}(3I/2),\\
 D_r(I)&=P_r(I)-\tfrac12 P_r(I/2)-\tfrac12 P_r(3I/2)\\
 &=\frac{3B_{r,2}(3I/2)-B_r(3I/2)}{3|I|}.
\end{aligned}
$$

For $r=103$ and $I=(83\,484\,677\,140,83\,685\,846\,796]$ the counts are $B_r(I)=69\,531\,101$, $B_r(I/2)=34\,680\,990$ and $B_r(3I/2)=104\,566\,484$. The difference of the first two counts gives 34,850,111 visits in class 2. Hence $D_r=-16\,151/603\,508\,968$.

## One fixed numerical test

Take $L=5\cdot10^{10}$ and $m=288$. Round $L2^{j/m}$ to the nearest even integer for each endpoint $j=0,\ldots,m$. Use left-open, right-closed intervals. The example above is interval 214, counting from 1, and has largest absolute discrepancy. For each of $x=P_{103}$ and $x=D_{103}$ compute

$$
 A_k(x)=\frac2m\left|\sum_{j=0}^{m-1} x_{j+1} e^{-2\pi i kj/m}\right|,\qquad 1\le k\le143.
$$

| Quantity | Amplitude in percentage points |
|---|---:|
| Visit rate, largest component, $k=53$ | 4.614092 |
| Visit rate, second largest, $k=106$ | 2.498003 |
| One-step discrepancy, $k=53$ | 0.000164 |

Amplitudes are rounded to six decimals. The last row measures the amplitude of a **difference of sequences**. Taking absolute values before subtraction would discard phase. The larger input interval $3I/2$ extends up to 150 billion. These counts do not give a forecast from smaller starts.

The [checker](check.py) reconstructs the integer counts from the [first-entry histograms](raw-50000000000.bin), proves each rounding decision by raising the neighboring bounds to power 288, and compares two totals with the [earlier scan](../windows103/direct-100000000000.csv). It bounds $\pi$ by Machin's formula and alternating series. With $Q=10^{24}$, the real and imaginary parts of each unit vector have errors below $70/Q$ from the angle ($2/Q$), term rounding ($65/Q$) and Taylor remainder ($7^{65}/65!\lt1/Q$). Inputs have modulus at most one and are rounded within $1/Q$. Allowing for both components, the factor two, integer square root and division, the checker encloses each amplitude within $400/Q$.

## What follows as the starting bound grows?

The [unrefereed argument](proof.md) uses [Tao's Proposition 7.3](https://arxiv.org/pdf/1909.03562#page=35). It keeps the total number of divisions by two and tracks one extra ternary digit. For a fixed target and intervals above $X$ of length at least $X^\theta$ with fixed $\theta\gt0$, it gives $D_r(I)=O_{A,\theta}((\log X)^{-A})$ for every fixed $A\gt0$. The [density argument](density.md) derives convergence of the visit rate. It uses a separate positivity result for the ratio of exact three-block runs to all runs of at least three.

The estimate permits slow decay on a power scale. It does not imply convergence of the [weighted complex sum](../projection53/README.md). That sum accumulates the congruence error from the base of the tree and includes a separate correction from the $+1$ in $3n+1$.

## Reproduction

Run `python -X utf8 -B studies/residual103/check.py` in the repository root. It also checks the exact identities in the proof at depths 1 to 5. To regenerate the histograms, copy [scan.ps1](scan.ps1) to an empty folder and run that copy with PowerShell 7.4 or later. See the [raw scan instructions](../../REPRODUCE.md).

The scan covers $(25,150]$ billion. Cut at the union of the endpoints needed for all three terms. Within each piece it counts the first entry below 256, always in 128–255. Aligned blocks share maps $T^k(2^kq+u)=3^h q+c$ with multiplicities for identical pairs $(h,c)$. The scan uses up to 23 steps while entry before the last step is impossible. Subsequent 14-step jumps start at or above $2^{23}$, so no earlier entry is missed. The binary stores little-endian integers in the order read in `read_scan`. Each consecutive pair of cuts contributes 128 signed 64-bit counts.
