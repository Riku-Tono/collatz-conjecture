# Which inverse paths survive a shift by 2,187?

[Related families](../family/README.md) · [Exact checks](check.py)

Consider the targets $c_t=103+39366t$ for integers $t\ge 0$. Put $P=2187=3^7$.
**Shifting from $t$ to $t+P$ preserves every inverse path with at most 16 odd steps**, regardless of its total length. An upper bound on the starting integer can still exclude the corresponding start. In the example below this happens to 3,088.

## An exact test for a path

Reverse the shortcut map one step at a time. Write $E(x)=2x$ and $O(x)=(2x-1)/3$. The latter gives an odd predecessor exactly when $x\equiv 2\pmod 3$. A word $w$ lists these operations in order from the target. Let $L$ be its length and $j_1\lt \cdots\lt j_m$ the positions of its $O$ steps, starting at 1. Allow trailing $E$ steps and the empty word.

Composition gives the endpoint

$$
n_w(t)=\frac{2^L c_t-B_w}{3^m},\qquad B_w=\sum_{i=1}^{m}3^{i-1}2^{L-j_i}.
$$

The word is valid exactly when $2^L c_t\equiv B_w\pmod{3^m}$. Indeed, reduce this congruence modulo $3^i$ and cancel the invertible factor $2^{L-j_i}$. This gives integrality at the $i$th odd step for every $i$. Each valid step preserves positivity.

Since $c_{t+P}-c_t=2\cdot3^{16}$, the test gives the same answer at both targets for $m\le16$. Each valid word satisfies

$$
n_w(t+P)-n_w(t)=2^{L+1}3^{16-m}.
$$

For a general positive shift $u$, the corresponding bound on $m$ is $9+\nu_3(u)$ because $39366=2\cdot3^9$.

**Beyond 16 odd steps.** Fix a word with $m=16+d$, where $d\ge1$. Its prefix through the 16th odd step must be valid at $c_t$. If this fails, no target $c_{t+qP}$ with $q\ge0$ admits the word. Otherwise the numerator on the right below is divisible by $3^{16}$. The whole word is valid exactly when

$$
2^{L+1}q\equiv\frac{B_w-2^Lc_t}{3^{16}}\pmod{3^d}.
$$

The coefficient of $q$ is invertible, so precisely one residue class of $q$ works. For example, a 27-step path with 16 odd steps from 103 ends at 313. The corresponding endpoint from $c_P$ is $313+2^{28}=268435769$. Only the latter admits an immediate $O$ step, to 178957179.

## Counting starts in a moving window

Count $3\le n\le30c_t$ that reach $c_t$, including $c_t$ itself. Here $m$ counts odd inputs before the first visit. These are visit counts. The boundary crossing restrictions used for the A share are absent.

| $t$ | $c_t$ | $m\le16$ | $m=17$ |
|---:|---:|---:|---:|
| 0 | 103 | 604 | 33 |
| 2,187 | 86,093,545 | 603 | 37 |
| 4,374 | 172,186,987 | 603 | 27 |

**Why one start drops out.** For $m\le17$, set $\ell_m=\lfloor\log_2(30\cdot3^m)\rfloor$. For $t\ge1$, membership in the window for a valid word is equivalent to $L\le\ell_m$. To see this, write $\beta=B_w/2^L$. Since $j_i\ge i$,

$$
0\le\beta\le(3/2)^m-1\lt c_t/40.
$$

For $L\le\ell_m$, we have $n_w(t)\le30c_t$. The endpoints 1 and 2 are impossible since their forward orbit stays in $\{1,2\}$. For $L\gt \ell_m$, the following small integer check implies $n_w(t)\gt 30c_t$.

$$
39\cdot2^{\ell_m+1}\gt 40\cdot30\cdot3^m\qquad(0\le m\le17).
$$

Two words reaching the same start would imply a nonempty return to $c_t$ by determinism of the forward map. A return with only $E$ steps is impossible. For $1\le m\le17$ a return requires $3^m\lt 2^L\lt (40/39)3^m$, and none of these 17 intervals contains a power of two. The script checks both inequalities with integers.

For $t=0$, direct forward enumeration from 3 through 3,090 gives exactly one exception to the length test through $m=17$. The start 3,088 has $L=24$ and $m=12$. Its partner $3088+2^{25}3^4=2717912080$ exceeds $30c_P=2582806350$. The target 103 itself reaches 1 without returning.

For all $t\ge0$, every word passing the length test has a margin of at least

$$
c_t\min_{0\le m\le17}\left(30-\frac{2^{\ell_m}}{3^m}\right)=c_t\frac{74}{2187}\gt 3.
$$

Thus lowering the cutoff to $30c_t-3$ makes the words through $m=16$ match for every pair $t,t+P$. Subtracting only 2 retains 3,088. The table uses the original cutoff.

**Why the last column sums to 97.** We have $\ell_{17}=31$. From 103 the 16th odd step occurs at lengths $h=27,28,29,30$ on respectively 1, 6, 11 and 18 prefixes of length at most 30, each stopped immediately at that step. For each prefix choose the last odd position $j$ and final length $L$ with $h\lt j\le L\le31$. The congruence assigns each choice to exactly one of the three targets. There are $(31-h)(32-h)/2$ choices per prefix. Hence

$$
1\cdot10+6\cdot6+11\cdot3+18\cdot1=97=33+37+27.
$$

This counts words across the three targets. It gives no limiting A share or degree of cancellation between branch errors.

## Reproduce

From the repository root, run the standard-library check with assertions enabled.

~~~console
python -X utf8 -B studies/shift2187/check.py
~~~

The script enumerates inverse words at the three targets, compares the first window against a forward scan, and reconstructs the entire last column by assigning words with the congruence. It allows intermediate values above the cutoff.
