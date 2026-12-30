# How much of the count at 103 comes from a fixed number of odd steps?

The [shift by 2,187](../shift2187/README.md) preserves every complete inverse path from 103 with at most 16 odd inverse steps, before imposing a size cutoff at the shifted target. **The share of crossings accounted for by those complete paths tends to zero.** A longer path may still begin with one of the preserved segments.

## Statement

Use the [strict crossing convention](../boundary103/README.md). The shortcut map halves an even input and sends an odd input $x$ to $(3x+1)/2$. Stop at the first 1. An odd state starts a block ending at the next odd state. An even start contributes its initial halvings as one block.

Among starts $3\le n\le N$ visiting 103, let $D_N$ count those with a block taking the remaining shortcut time from $[64,95]$ to $[32,63]$. Let $A_N$ count those whose last three block lengths ending at that crossing are $(1,1,1)$.

Write $m(n)$ for the number of steps with odd input **before first reaching 103**. In particular $m(103)=0$. For a fixed integer $K\ge0$, let $d_N$ and $a_N$ be the respective counts restricted to $m(n)\le K$. Then

$$
\frac{d_N}{D_N}\longrightarrow0,\qquad
\frac{a_N}{A_N}\longrightarrow0.
$$

## Proof

**Upper bound.** In reverse, $E(x)=2x$ and $O(x)=(2x-1)/3$, the latter available when $x\equiv2\pmod3$. Every state on the path to 103 exceeds 2, so $O(x)\ge x/2$. For a reverse path of length $h$ containing $m$ odd inverse steps,

$$
N\ge n\ge 103\cdot2^{h-2m}.
$$

Thus $m\le K$ implies $h\le H=\lfloor\log_2(N/103)+2K\rfloor$. A length and the positions of the odd inverse steps specify at most one start. Counting even the inadmissible words gives, for $N\ge103$,

$$
a_N\le d_N\le
\sum_{h=0}^{H}\sum_{m=0}^{\min(K,h)}\binom{h}{m}
=O_K\big((1+\log N)^{K+1}\big).
$$

**Lower bound.** All starts visiting 47 count toward $A_N$. The path $47\to71\to107\to161$ has three unit blocks. It takes seven more steps to 103, then 56 to 1. The crossing is therefore from 64 to 63.

Apply the [branching argument from Section 4 of the unit-run note](../unit-runs/Research-note.md). For any odd $u\gt 1$ coprime to 3, the six values $2^e u$ for $1\le e\le6$ run through all units modulo 9. Choose the two exponents with residue 4 or 7. Each gives an odd predecessor $(2^e u-1)/3$ greater than 1, coprime to 3 and smaller than $(64/3)u$. Its next odd state is $u$. Forward uniqueness makes all starts at a common generation distinct. Beginning at 47 gives, for $N\ge47$,

$$
D_N\ge A_N\ge2^{\lfloor\log_{64/3}(N/47)\rfloor}.
$$

This grows at least as a positive constant times $N^{\log 2/\log(64/3)}$, faster than any fixed power of $\log N$. Both limits follow without assuming natural densities or the Collatz conjecture.

**Consequence for the A share.** For sufficiently large $N$, splitting the crossings at $K$ gives

$$
\left|\frac{A_N}{D_N}-\frac{A_N-a_N}{D_N-d_N}\right|
\le\frac{d_N}{D_N}.
$$

Indeed, the full share is a weighted average of the two groups' shares, with weight $d_N/D_N$ on the removed group. If that group is empty the difference is zero. The two sequences have the same liminf and the same limsup. This argument leaves convergence of the A share and its numerical limit open. It requires $K$ to stay fixed.

## Finite check for $K=16$

| $N$ | Restricted crossings $d_N$ | Restricted A $a_N$ | $100d_N/D_N$ | A share, all | A share, $m\gt 16$ |
|---:|---:|---:|---:|---:|---:|
| $10^5$ | 7,125 | 4,459 | 23.598185% | 85.559567% | 92.656494% |
| $10^7$ | 116,414 | 44,677 | 3.815053% | 85.414881% | 87.280551% |
| $10^9$ | 1,409,037 | 328,355 | 0.462714% | 85.364086% | 85.652584% |
| $10^{10}$ | 4,347,039 | 727,035 | 0.142741% | 85.362934% | 85.461049% |
| $10^{11}$ | 13,803,657 | 1,729,819 | 0.045336% | 85.354671% | 85.387702% |

At $10^{11}$, excluding the restricted group still raises the A share by about 0.033 percentage points.

Run [the checker](check.py) from the repository root.

~~~console
python -X utf8 -B studies/fixed-depth/check.py
python -X utf8 -B studies/fixed-depth/check.py --full
~~~

The default check compares direct block counting with odd predecessor enumeration through $10^5$. The full check recomputes $d_N$ and $a_N$ at all five cutoffs. Both read the [saved unrestricted totals](../windows103/direct-100000000000.csv). The inverse count includes the two exceptional A starts 142 and 430. Intermediate states may exceed $N$. With $r$ odd inverse steps left, pruning is safe when $(x+1)(2/3)^r\gt N+1$, since $O$ multiplies $x+1$ by $2/3$ and $E$ increases it.
