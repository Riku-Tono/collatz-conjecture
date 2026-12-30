# How unusual is cancellation at 103?

[Cutoff comparisons](comparison.csv) · [Four-cutoff rankings](persistence.csv) · [Disjoint intervals](interval-worst.csv) · [Sample-size controls](robustness.csv) · [Modulo 27 analysis](residues.csv)

At a cutoff of ten billion, the two main branches of the inverse tree of 103 have errors of about −5.43 and +5.42 percentage points under a modulo 9 model. How often do errors cancel as closely, relative to their size, in trees with the same local branching structure?

We compare 103 with 2,187 related targets. **Three controls show stronger cancellation at ten billion alone.** Across four cumulative cutoffs, 103 has the smallest worst-case residual fraction. Its rank falls to 866th of 2,188 when each tree is compared at the same three small visit counts. The choice of denominator and the number of observed visits both matter.

## Trees, counts and weights

Use the shortcut map $T(x)=x/2$ for even inputs and $T(x)=(3x+1)/2$ for odd inputs. For each integer $t$ from 0 through 2,187, define

$$
a_t=47+18432t,\qquad b_t=143+55296t,\qquad c_t=103+39366t.
$$

Both $a_t$ and $b_t$ reach $c_t$ in ten steps. They satisfy $b_t=3a_t+2$. Removing the 15 points along the two paths after their starting roots, including $c_t$, leaves twelve disjoint inverse branches. Their roots have the form $r_t=r_0+mt$. The columns below give the intercept and slope used in [the independent implementation](../validation/check_family.py).

| Root at 0 | Slope | Root at 0 | Slope | Root at 0 | Slope |
|---:|---:|---:|---:|---:|---:|
| 47 | 18,432 | 322 | 124,416 | 970 | 373,248 |
| 143 | 55,296 | 484 | 186,624 | 1,456 | 559,872 |
| 142 | 55,296 | 430 | 165,888 | 274 | 104,976 |
| 214 | 82,944 | 646 | 248,832 | 412 | 157,464 |

For starts $3\le n\le N$, let $B_N(r)$ count starts visiting $r$, including the root itself when in range. Let $S$ be the sum of these counts over the twelve roots for the given $t$. Each start contributes at most once to $S$. A start may contribute to several different trees as its path continues downstream.

The observed share of a root is $B_N(r)/S$. Its estimated share is its weight divided by the sum of all twelve weights. The [modulo 9 model](../boundary103/README.md) uses

$$
w(r)=\frac{C_{r\bmod 9}}{21r},\qquad C=(0,20,40,0,17,10,0,5,34).
$$

Let $u$ and $v$ be the observed shares of $a_t$ and $b_t$ minus their respective model shares. We measure the fraction of the two absolute errors that remains after adding their signed contributions.

$$
E=\frac{|u+v|}{|u|+|v|}.
$$

Complete cancellation gives $E=0$, and no cancellation gives $E=1$. The denominator is positive in every record analyzed. A smaller value ranks higher. The rank is one plus the number of strictly smaller values, calculated from exact fractions before rounding. We also tabulate the absolute combined error $100|u+v|$ in percentage points. Opposite signs alone carry limited information because the observed shares have a common denominator.

### Two ways to count the tree of 103

At $t=0$ and $N=10^{10}$, the two counting conventions give slightly different fractions.

| Population | Numerator | Denominator | Share |
|---|---:|---:|---:|
| Two branches among twelve, used for the main comparison | 2,599,644,584 | 3,045,402,118 | 85.362933% |
| Pattern A among direct crossings through 103 | 2,599,644,586 | 3,045,402,097 | 85.362934% |

The [strict crossing definition](../cancellation103/README.md) counts starts that visit 103 and cross from 64–95 remaining steps to 32–63 in one block. Pattern A requires the last three blocks through the crossing to have length one. This includes the exceptional starts 142 and 430 in the numerator. At this cutoff, the denominator adds the 15 path points and removes 36 starts with at most 63 steps left. The separate exclusion check found no visits that skip the whole upper band.

For the auxiliary comparison at other $t$, shift both remaining-time bands by $\tau(c_t)-56$, where $\tau$ is the number of shortcut steps to the first 1. Shift the two exceptional starts to the corresponding roots as well. The primary twelve-root comparison uses no remaining-time band.

## Results at fixed cutoffs

For each cutoff, all 2,188 trees use the same range of starting integers. The final two columns count only the 2,187 controls.

| Upper cutoff | Visits to the twelve roots at t = 0 | E at t = 0 | Rank of 103 | Controls with opposite signs | Controls with E ≤ 0.001 |
|---:|---:|---:|---:|---:|---:|
| 1 billion | 304,516,053 | 0.000690 | 4 | 1,787 | 3 |
| 2 billion | 609,002,345 | 0.000261 | 1 | 1,788 | 2 |
| 5 billion | 1,522,829,654 | 0.001188 | 4 | 1,796 | 2 |
| 10 billion | 3,045,402,118 | 0.000796 | 4 | 1,808 | 3 |

At ten billion, $t=148$ gives $E=0.000184$ on 41,713 visits. At $t=2$ both errors are negative, yielding $E=1$. Thus the common local shape, root residues modulo 9 and affine relation between the two roots do not force cancellation. See the [individual measurements](metrics.csv).

**Across cutoffs.** For each tree take the maximum $E$ over the four cumulative cutoffs. The [smallest maximum](persistence.csv) is 0.001188 for 103, followed by 0.008666 for $t=945$. The cutoffs share earlier observations. Subtracting successive count vectors gives [four disjoint ranges of starts](intervals.csv). In that comparison 103 again ranks [first](interval-worst.csv), with maximum $E=0.001809$ and maximum absolute combined error 0.019580 percentage points. Disjoint starting ranges can still share downstream paths.

### Controlling for the number of visits

At ten billion the controls have between 1,542 and 18,014,976 visits each, compared with over three billion at 103. For a given quota, let each tree stop at the first $N$ for which $S$ reaches the quota. The following [robustness checks](robustness.csv) rank each tree by its largest $E$ across all three quotas in the row. Only trees reaching every quota participate.

| Visit quotas | Eligible trees including 103 | Maximum E for 103 | Rank of 103 |
|---|---:|---:|---:|
| 100, 300, 1,000 | 2,188 | 0.301100 | 866 |
| 3,000, 10,000, 30,000 | 350 | 0.079317 | 24 |
| 10,000, 30,000, 100,000 | 108 | 0.056151 | 8 |
| 30,000, 100,000, 300,000 | 36 | 0.011499 | 1 |
| 100,000, 300,000, 1,000,000 | 12 | 0.011499 | 1 |

At the smallest quotas, 103 ranks first by maximum absolute combined error (0.628934 percentage points) despite ranking 866th by $E$. A small combined error can still be a large fraction of two small branch errors. Scaling each cutoff in proportion to the target gives another comparison. At $N=10c_t,30c_t,100c_t$, 103 ranks 61st of 2,188 by maximum $E$.

Small quotas weaken the apparent distinction of 103 by $E$. Large quotas reduce the number of eligible trees. These comparisons are exploratory, and the trees can overlap. None of the ranks supplies a probability of chance cancellation or an estimate of a limiting rank.

## What changes modulo 27?

Group the controls by $t\bmod 3$, with 729 trees per group. At ten billion, the [median combined share](residues.csv) differs by group. Each tree contributes one value, regardless of its number of visits.

| Residue of t modulo 3 | Modulo 9 estimate | Two-generation estimate | Observed |
|---:|---:|---:|---:|
| 0 | 85.196% | 88.832% | 90.106% |
| 1 | 85.196% | 83.779% | 81.687% |
| 2 | 85.196% | 87.792% | 85.354% |

For a root $r$, sum over positive exponents $e$ for which $p_e=(2^e r-1)/3$ is integral. The second-generation weight is

$$
W_2(r)=\frac{1}{21r}\sum_{e}\frac{3}{2^e}C_{p_e\bmod 9}.
$$

Normalize these weights over the twelve roots. Since 2 has order 18 modulo 27, sum the admissible terms among the first 18 exponents and divide by $1-2^{-18}$. The implementation in [controls.py](controls.py) drops the common factor $1/21$ before normalization.

The first root satisfies $a_t\equiv20+18t\pmod{27}$. The other eleven slopes are divisible by 27, so their second-generation coefficients remain fixed as $t$ varies, while the factor $1/r$ still changes. The refinement captures the ordering of the three observed medians. The remaining differences leave the accuracy for individual trees unresolved.

## Reproduction

Keep this folder and its sibling [validation directory](../validation/) together. Python 3.10 or later with the standard library suffices to regenerate derived tables from the saved counts. Run in a copy of the two directories to preserve the packaged CSV files. From the `family` directory run

```console
python -B analyze.py
python -B controls.py
```

To regenerate the raw counts as well, use PowerShell 7 and the following sequence from the same directory. The first two commands compile the bundled C# programs. Leave Python assertions enabled.

```powershell
./run.ps1 -Top 2187 -End 10000000000 -Workers 5
./check-gap.ps1
python -B ../validation/check_family.py 10000000 729 | Set-Content -Encoding utf8NoBOM ../validation/roots-1e7.csv
python -B analyze.py
python -B controls.py
```

Use the shifted-window results only after `check-gap.ps1` completes successfully for the chosen range. A different range requires a new exclusion check. The primary twelve-root metric is independent of that check.

### Counting and independent checks

- [FamilyCount.cs](FamilyCount.cs) indexes inverse paths up to ten steps from each root and records the nearest root. A state missing from the index cannot encounter a root in the next ten steps, so the program advances eleven steps. The low eleven bits fix the parity pattern, giving $T^{11}(2048q+v)=3^k q+T^{11}(v)$ for $0\le v<2048$, with $k$ odd inputs in those steps. The code reuses single-step results for small starts, follows excursions above $N$ and counts any downstream roots belonging to other trees.
- [NoGap.cs](NoGap.cs) separately checks for visits to $2^{32}u$ for every seventh preimage $u$ of each target. The upper bound $(3/2)^{10}(10^{10}+1)-1$ for the first ten steps lies below the smallest exclusion point $161\cdot2^{32}$. A later visit would yield an eleven-step checkpoint after at most ten halvings. For candidates the program replays the preceding eleven steps directly. It also checks the last checkpoint before using descent below the start to invoke previously checked trajectories.
- [check_family.py](../validation/check_family.py) independently advances one shortcut step at a time. At $N=10^7$, the [reference counts](../validation/roots-1e7.csv) agree for every branch and shifted window for $t=0,\ldots,729$. This independent check covers 730 trees at the smaller cutoff. It does not rerun all 2,188 trees at ten billion.

### Data files

| File | Contents |
|---|---|
| [family.csv](family.csv) | Raw integer counts. A column such as `B47` names a branch by its root at $t=0$. The mode `fixed` uses a common $N$, `scale` uses `argument` times $c_t$, and `equal` uses the first $N$ reaching the requested $S$. Unreached thresholds have no row. |
| [metrics.csv](metrics.csv) | `size` is $S$. `obs`, `expected`, `a_pct`, `b_pct` and `rel_pct` are percentages. `da`, `db` and `absolute_pp` are in percentage points. `opposite` indicates opposite signs. `D`, `A`, `rel_pct` and `rel_E` use the shifted crossing condition. Fixed-cutoff rows start at 100 million. |
| [comparison.csv](comparison.csv) | Rank by $E$, absolute combined error or the shifted-window metric. `controls` excludes 103. `below_01` and `below_001` count controls at or below 0.01 and 0.001. |
| [persistence.csv](persistence.csv) | Four cumulative cutoffs per tree, sorted by increasing maximum $E$. |
| [intervals.csv](intervals.csv) and [interval-worst.csv](interval-worst.csv) | Four disjoint ranges per tree and the ranking by the largest interval residual fraction. |
| [robustness.csv](robustness.csv) | Worst-case comparisons across sets of cutoffs, scale factors or visit quotas. `families` includes 103. |
| [residues.csv](residues.csv) | Control-tree means, medians and counts grouped by $t\bmod 3$. |

The analyses use integer counts and exact rational comparisons. The derived CSV files display ratios to 13 significant digits.
