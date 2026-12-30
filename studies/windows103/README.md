# How the choice of starting interval changes cancellation at 103

[Saved counts](direct-100000000000.csv) · [Check the figures](check.py) · [Rescan](direct.ps1) · [Counting identities](../boundary103/README.md)

Among starts from 3 to 100 billion that visit 103 and cross the boundary, **25,988,128,361 of 30,447,224,495** have pattern A, a share of **85.354671212%**. The earlier mod 9 model gives 85.371566158%. The difference is −0.016895 percentage points (pp).

The cumulative figure conceals a second source of cancellation. In two adjacent intervals the differences are −0.112400 and +0.109967 pp. Combining their counts gives **−0.001209 pp**. We chose this pair after inspecting the data. The table shows all ten intervals.

## Ten disjoint intervals

Use the [original starting integer convention](../boundary103/README.md). Take $T(x)=x/2$ for even $x$ and $T(x)=(3x+1)/2$ for odd $x$. Stop at the first 1. A block runs from an odd state to the next odd state, with any initial halvings forming one extra block. A crossing takes the remaining number of steps from 64–95 to 32–63 in one block. Count only starts visiting 103. Pattern A means that the crossing block and the two blocks immediately before it each have length one.

Write $D$ for the crossing count and $A=A_{47}+A_{143}$ for the pattern A count. Each branch share uses the same denominator $D$. The last three columns give observed share minus model share in pp. The entries are rounded separately.

In the first column, $(a,b]$ means $a\cdot10^{10}\lt n\le b\cdot10^{10}$ with $n\ge3$.

| Interval | $A$ | $D$ | A share | 47 (pp) | 143 (pp) | Net (pp) |
|---|---:|---:|---:|---:|---:|---:|
| (0,1] | 2,599,644,586 | 3,045,402,097 | 85.362934% | −5.425282 | +5.416650 | −0.008632 |
| (1,2] | 2,599,457,961 | 3,044,911,342 | 85.370563% | −5.426890 | +5.425887 | −0.001003 |
| (2,3] | 2,599,323,876 | 3,044,514,168 | 85.377296% | −5.427263 | +5.432992 | +0.005730 |
| (3,4] | 2,599,378,914 | 3,044,902,326 | 85.368220% | −5.430778 | +5.427432 | −0.003346 |
| (4,5] | 2,596,278,099 | 3,044,289,223 | 85.283556% | −5.511605 | +5.423595 | −0.088010 |
| (5,6] | 2,602,062,023 | 3,044,267,130 | 85.474169% | −5.349323 | +5.451926 | +0.102603 |
| (6,7] | 2,595,738,382 | 3,044,527,060 | 85.259166% | −5.656716 | +5.544316 | −0.112400 |
| (7,8] | 2,602,861,724 | 3,044,940,374 | 85.481533% | −5.206326 | +5.316293 | +0.109967 |
| (8,9] | 2,598,448,964 | 3,042,653,925 | 85.400740% | −5.437454 | +5.466627 | +0.029174 |
| (9,10] | 2,594,933,832 | 3,046,816,850 | 85.168685% | −5.562447 | +5.359565 | −0.202882 |

All ten intervals show a shortfall on branch 47 and an excess on branch 143. The combined error is within 0.01 pp of zero in four intervals. These statements describe the ten specified intervals. They imply no sign rule for other intervals and give no bound on the limiting share.

For disjoint intervals $I,K$ with positive crossing counts, let $s_I=100(A_I/D_I-q)$, where $q$ is the same model share throughout. Adding counts gives

$$
s_{I\cup K}=\frac{D_I s_I+D_K s_K}{D_I+D_K}.
$$

For $(6,7]$ and $(7,8]$, the combined fraction is $5{,}198{,}600{,}106/6{,}089{,}467{,}434$. At this scale the two interval errors nearly cancel. This identity explains how aggregation changes the error. It does not determine either error in advance.

## Which counts and weights enter the comparison?

For starts $3\le n\le N$, let $B_N(r)$ count visits to $r$, once per start. At every saved cutoff the [finite identities](../boundary103/README.md) give

$$
\begin{aligned}
A_{47}&=B_N(47)+1,\qquad A_{143}=B_N(143)+1,\\
D&=B_N(103)-36-\sum_{j\in J} B_N(j),\qquad J=2^{32}T^{-7}(\{103\}).
\end{aligned}
$$

The extra starts are 142 and 430. The 36 excluded starts have at most 63 steps left. All members of $J$ exceed the largest cutoff, but trajectories could still reach them. The scan found zero such visits. We subtract cumulative **counts** at the two endpoints of each interval, using zero counts below 3. This includes the two extra starts only in the first interval.

For comparison, the [twelve-root convention](../family/README.md) uses the raw fraction $(A-2)/(B_N(103)-15)$. At $10^{11}$ this is $25{,}988{,}128{,}359/30{,}447{,}224{,}516$. Only the tree of 103 was extended to this cutoff. The family rankings remain those of the earlier study.

Let $R=\{47,143,274,142,214,322,412,430,484,646,970,1456\}$. The [mod 9 model](../cancellation103/README.md) assigns weight $w(r)$ by summing $3/(2^e r)$ over $e\ge1$ with $2^e r\equiv4,7\pmod9$. Denote sums of these weights by $w(R)$ and $w(J)$. The reference shares are

$$
q_r=\frac{w(r)}{w(R)-w(J)}\quad(r=47,143),\qquad q=q_{47}+q_{143}.
$$

The geometric sums are exact. Using them to estimate visit shares is an assumption.

## Reproduction

Run from this directory with Python 3.10 or later, using the standard library.

~~~console
python -X utf8 -B check.py
~~~

The check traces starts through 100,000 one step at a time, compares 26 targets at five shared cutoffs against the [earlier scan](../cancellation103/README.md), and verifies the identities at all 16 saved cutoffs. It recomputes the ten intervals using rational arithmetic. The CSV columns `B` and `J` with suffix $r$ count visits to $r$ and $2^{32}r$, respectively. The `high` column sums the latter.

For a full rescan use PowerShell 7.4 or later. This is a much larger computation. The script defaults to four workers and creates a new CSV beside the script. The second command compares all rows and columns.

~~~powershell
./direct.ps1
python -X utf8 -B check.py rerun-100000000000.csv
~~~

**How the scan works.** For $n=2^{23}k+b$ with $0\le b\lt2^{23}$, the first 23 parities depend only on $b$. If $h_b$ of them are odd, then $T^{23}(n)=3^{h_b}k+T^{23}(b)$. Grouping equal pairs $(h_b,T^{23}(b))$ preserves multiplicities. A separate inverse enumeration counts target visits at times 0 through 22, pruning only above $10^{15}$ since $(10^{11}+1)(3/2)^{22}\lt10^{15}$. From time 23 on, the first target reached determines every downstream target. No target can be visited twice.

For $2^{24}\le x\lt2^{57}$ the scanner advances 11 steps at once. Through step 10, the state is at least $2^{14}$, above the largest low target. The endpoint is below $2^{64}$ since $(x+1)(3/2)^{11}\lt2^{64}$. Any visit to $J$ inside the jump leaves at least 21 low zero bits at its end. The scanner replays these candidates one step at a time. At or above $2^{57}$ it uses checked 128-bit arithmetic. The results above ten billion rely on this one scanning method.
