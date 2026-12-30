# Boundary crossings and coalescence in Collatz trajectories

[Zenodo · v1.2.0 · DOI 10.5281/zenodo.25778987](https://doi.org/10.5281/zenodo.25778987) · [All versions on Zenodo](https://doi.org/10.5281/zenodo.25774842)

[日本語](ja/README.md) · [Download the v1.2.0 reproduction ZIP](https://github.com/Riku-Tono/collatz-conjecture/releases/download/v1.2.0/collatz-conjecture-v1.2.0-reproduction.zip) · [Reproduction guide](REPRODUCE.md) · [Citation](CITATION.cff) · [Licenses](LICENSE.md)

**How much of a recurring pattern comes from different starts sharing the same path?** In a catalogue of 550 starts, 538 cross a specified boundary. Of these, 469 crossings end with at least three consecutive blocks of length one. All 469 use just two integer edges.

Both edges lead to 103. We counted starts through **100 billion** that visit 103 and cross the same boundary. The pattern occurs in **25,988,128,361 of 30,447,224,495 crossings (85.354671%)**. The agreement with a modulo 9 model changes when we move the endpoints of the counting interval.

**What survives a change of viewpoint?** Shifting the target in a related family preserves every inverse path with at most 16 odd steps. At 103, however, the fraction of crossings coming from complete paths with any fixed bound on odd steps tends to zero. Neither result determines the limiting pattern share or resolves the Collatz conjecture.

## Frequency 53 and cancellation in the inverse tree

**Why 53?** In logarithmic coordinates an odd inverse step shifts the leading phase by an almost whole number of turns at this frequency, since $53\log_2 3\approx84.003013$. What follows depends on the sum being measured.

| Question | Result and evidence |
|---|---|
| [Which frequency dominates at a fixed depth?](studies/inverse53/README.md) | Among 1–305, 53 uniquely maximizes the modulus of the specified target average for every depth $J\ge32$. At 103 alone, the [amplitudes from all 18,230 depth-32 preimages](studies/inverse53/amplitudes.csv) put 5 first and 53 **44th**. |
| [How large is the one-step error?](studies/residual103/README.md) | On one fixed grid the frequency-53 amplitude of the mod 3 discrepancy is below 1/28,000 of that of the visit rate. The [proof draft](studies/residual103/proof.md) gives a logarithmic bound and a [density argument](studies/residual103/density.md). |
| [What persists at 103?](studies/projection53/README.md) | A complex coefficient at **53.007126…** cycles per doubling stays nonzero and within 3% of its initial value for every real $2^{23}\le X\le2^{29}$. |
| [What cancels on a chain of doubles?](studies/pairing53/README.md) | Pairing the congruence term with the $+1$ correction leaves exactly one boundary weight. The largest individual correction at 103 comes from **41**. [Integer bounds](studies/pairing53/interior.csv) cover 332 targets. |
| [What happens when two paths merge?](studies/merge263/README.md) | At $X=2^{23}$ the two coefficients entering 263 add exactly. Their sum is shorter than the contribution from 175 and longer than that from 526. |

The depth sum, discrete amplitude and complex coefficient are different quantities. The last two chapters concern cancellation of complex weights. The earlier [branch analysis](studies/cancellation103/README.md) concerns errors in a modulo 9 estimate. The limit of the complex coefficient remains open.

## Reading guide

| Question | Study | Additional material |
|---|---|---|
| How does agreement change across intervals? | [Ten windows through 100 billion](studies/windows103/README.md) | [Integer counts](studies/windows103/direct-100000000000.csv) |
| What survives a shift by 2,187? | [Path congruence and the 17th odd step](studies/shift2187/README.md) | [Why a fixed bound accounts for a vanishing share](studies/fixed-depth/README.md) |
| Which events recur across the eight studies? | [Cross-study report](studies/connections/README.md) | [Illustrated overview](studies/connections/Collatz-connections-en.pdf) · [State audit](studies/state-audit/README.md) |
| Why do 469 crossings use two edges? | [RT550 benchmark](studies/rt550/RT550-Note.md) · [Unit runs](studies/unit-runs/README.md) | [Illustrated summary](studies/unit-runs/Unit-runs-en.pdf) · [Proofs](studies/unit-runs/Research-note.md) |
| How close is the model at 103? | [Counting identities](studies/boundary103/README.md) · [Branch errors](studies/cancellation103/README.md) | [Measured counts and estimates](studies/cancellation103/summary.csv) |
| Does cancellation persist under controls? | [Comparison of 2,188 families](studies/family/README.md) | [Sample-size controls](studies/family/robustness.csv) |

## What counts as a crossing?

Use $T(x)=x/2$ on even inputs and $T(x)=(3x+1)/2$ on odd inputs. Stop at the first 1. One block from an odd state $x$ ends at the next odd state and has length $k=\nu_2(3x+1)$. An even start contributes its initial halvings as one block. This convention is called `original_n_strict`.

At a block boundary let $R$ be the remaining number of shortcut steps to 1. Count a start once if a block goes from $64\le R\le95$ to $32\le R-k\le63$. **Pattern A** requires the last three lengths, including the crossing, to be $(1,1,1)$. For instance, 47 and 757 both reach 71 and continue through 107 to 161. The lengths are $(1,1,1)$ from 47 and $(5,1,1)$ from 757. The crossing edge alone cannot identify the pattern.

## What the eight studies share

The [pinned source list](studies/connections/repositories.csv) and [input hashes](studies/connections/inputs/provenance.csv) let readers identify the exact records used in the [cross-study report](studies/connections/README.md). A worked example follows **2289 → 1717 → 161** as the remaining time drops from 70 to 68 and then to 63.

| Studies | Reproducible connection |
|---|---|
| 01 block diagnostics and 05 coordinate audit | The [conditional rate difference](studies/connections/results/rates.csv) agrees under the upper-bound escape convention. This convention has a different endpoint from first arrival at 1. |
| 05 and 08 first passes | [Nine files](studies/connections/inputs/identical_files.csv) are byte-identical. The catalogue contains 593 segments from 550 distinct starts. |
| 08 and 07 waiting hall | All [538 crossings](studies/connections/results/pass_to_hall.csv) match by start and event position. |
| 07 and 06 boundary geometry | Replaying 2,750 starts recovers 76,530 events, including [228 skips and 47 matched controls](studies/unit-runs/results/shape_pass_275.csv). |
| 07 and 02 prefix descriptors | 74,116 event keys match. The [prefix comparison](studies/connections/results/prefix_groups.csv) uses 532 events from 22 starts. |
| 06 and 03 conditioned states | All [50 selected pairs](studies/connections/inputs/03_pairs.csv) occur among 210 candidates. Only four controls recur across the pairs. |
| 03 and 04 co-change bundles | Frequencies agree on all 22 transition keys. [Five of 198 feature flags](studies/state-audit/flag-review.csv) differ across four keys representing 45 observations. [Both classifications](studies/connections/results/bundle_comparison.csv) are retained. |

Shared trajectories limit independence. Some state labels use future information. The later observations leave the mechanism behind the original block discrepancy unresolved.

## From the catalogue to two edges

The [RT550 note](studies/rt550/RT550-Note.md) re-enumerates the finite benchmark of [Rozier and Terracol](https://arxiv.org/abs/2502.00948v5). Among crossings, the catalogue has 469 A cases out of 538, versus 699 out of 1,044 for the other starts from 3 to 4,614. Requiring a visit to 103 changes the latter fraction to 685/799. The gap drops from +20.221 to +1.443 percentage points. It becomes −2.690 when conditioning on 91. These are [retrospective comparisons](studies/unit-runs/results/gates.csv).

**Integer argument.** A unit crossing must go from 64 to 63. An odd unit step into $y$ satisfies $y+1=3(x+1)/2$. The maximum run ending at an odd landing with 63 steps left is $1+\nu_3(y+1)$, including the possible initial even block. Hence A is possible exactly when $9\mid y+1$. The odd states seven steps before 103 are 161, 485 and 1461. Only the first two qualify.

| Route | Exceptional initial block | Catalogue A count |
|---|---|---:|
| 47 → 71 → **107 → 161** | 142 → 71 | 358 |
| 143 → 215 → **323 → 485** | 430 → 215 | 111 |

The two edges still suffice for a visit to 175. A visit to 263 permits four. Through 103, five or more units occur exactly for $63\cdot2^a$ with integer $a\ge0$, and for 62 and 190. Only 126 attains six. See the [proof](studies/unit-runs/Research-note.md) and [local inverse lists](studies/unit-runs/results/local_inverse.csv).

**Finite computer-assisted result.** With no visit condition, two [inverse enumerations](studies/unit-runs/results/census.csv) give 12,474,275 odd landings at remaining time 63 and 1,386,952 possible A edges. The maximum run at this boundary is 16, attained only by [710,491,111,422](studies/unit-runs/results/witnesses.csv). A separate [forward scan](studies/unit-runs/results/scale.csv) through ten million finds 9,593 A edges, with 89.81% of A starts using the two above.

## What cancels at 103?

Write $B_N(r)$ for the number of starts in $[3,N]$ visiting $r$. The tree of 103 splits into 15 intermediate points and 12 disjoint branches. For the strict crossing count, add the two exceptional starts to the numerator when in range. Remove starts too close to 1 and any paths skipping the whole band from the denominator. See the [finite identities](studies/boundary103/README.md).

| Upper cutoff | Crossings through 103 | A cases | A share | Observed minus mod 9 estimate, pp |
|---:|---:|---:|---:|---:|
| 10⁶ | 305,695 | 261,575 | 85.567314% | +0.195748 |
| 10⁷ | 3,051,439 | 2,606,383 | 85.414881% | +0.043315 |
| 10⁸ | 30,466,308 | 26,013,397 | 85.384146% | +0.012580 |
| 10⁹ | 304,516,032 | 259,947,327 | 85.364086% | −0.007480 |
| 10¹⁰ | 3,045,402,097 | 2,599,644,586 | 85.362934% | −0.008632 |
| 10¹¹ | 30,447,224,495 | 25,988,128,361 | **85.354671%** | **−0.016895** |

An odd predecessor $(2^e r-1)/3$ is integral and can branch to another odd predecessor exactly when $2^e r\equiv4,7\pmod 9$. Summing $3/(2^e r)$ over those positive exponents and allowing for the skip correction gives **85.371566%**. Treating these weights as proxies for visit counts is a modeling assumption.

![At ten billion, branch 47 contributes minus 5.425282 points, branch 143 plus 5.416650, leaving minus 0.008632.](studies/figures/cancellation.svg)

At **ten billion**, the subtree of 6101 contributes **+5.588747 points** within branch 143. Of 178,418,338 starts reaching 6101, 169,028,608 also visit 10844. Removing the 6101 subtree from both numerators and denominators widens the gap to −0.879943 points. Raising the inverse path cutoff from 10,843 to 10,844 exposes 74 more interior nodes and changes the estimated 6101 share from 1.149% to 5.840%. The observed total stays fixed. The cutoff was identified after inspecting the data.

[Branch counts](studies/cancellation103/parts.csv) · [Totals](studies/cancellation103/summary.csv) · [Cutoff sensitivity](studies/cancellation103/heights.csv) · [Detailed derivation](studies/cancellation103/README.md)

## How much does the observation window matter?

Divide the starts into ten successive intervals of ten billion. In every interval the 47 branch falls below the model and the 143 branch exceeds it. The combined error changes sign. In the intervals **(60, 70]** and **(70, 80]** billion it is **−0.112400** and **+0.109967** percentage points. Pool the counts and it falls to **−0.001209** points. Each interval's weight is its number of qualifying crossings. We selected the pair after examining all ten intervals.

![Ten disjoint intervals show errors on both sides of the modulo 9 estimate. Two adjacent errors almost cancel when pooled.](studies/figures/windows.svg)

The [window analysis](studies/windows103/README.md) retains all ten intervals. These results concern 103. The family rankings below still use cutoffs through ten billion.

## Does the same local structure force cancellation?

For $t=0,\ldots,2187$, the two roots $47+18432t$ and $143+55296t$ merge after ten steps at $103+39366t$. The family comparison uses the raw sum of the twelve branch counts. At $t=0$ and $N=10^{10}$ the raw fraction is **2,599,644,584 / 3,045,402,118**. The strict fraction above adds two starts to the numerator and adjusts the denominator by $15-36$ at this cutoff.

Let $u,v$ be the two observed shares minus their model shares, both normalized over the twelve roots. Rank by increasing $E=|u+v|/(|u|+|v|)$. At $t=2$ both differences are negative and $E=1$ at ten billion. The common affine relation and shallow branching structure alone do not force cancellation.

- At cutoffs of 1, 2, 5 and 10 billion, 103 ranks [4th, 1st, 4th and 4th](studies/family/comparison.csv) out of 2,188.
- Its [maximum E across the four cutoffs](studies/family/persistence.csv) is 0.001188, the smallest in the family. The next is 0.008666 at $t=945$. It also ranks first for [four disjoint intervals](studies/family/interval-worst.csv).
- At equal visit counts of 100, 300 and 1,000, the same worst-case comparison ranks 103 [866th of 2,188](studies/family/robustness.csv). The fixed-cutoff ranking depends on sample sizes and gives no probability of chance cancellation.

## Which paths survive a change of target?

Put $c_t=103+39366t$ for integers $t\ge0$. Moving from $t$ to $t+2187$ adds $2\cdot3^{16}$ to the target. For any prescribed sequence of $L$ inverse steps with $m\le16$ odd predecessors, the sequence is valid at both targets or at neither. When valid, its starting integer increases by $2^{L+1}3^{16-m}$.

- **Admissibility.** Given a valid prefix through the 16th odd step, a specified extension through the 17th works at exactly one of $t,t+2187,t+4374$. With the visit cutoff $30c_t$ and $t=0$ as the base, the three counts at exactly 17 odd steps are **33, 37 and 27**. [The congruence](studies/shift2187/README.md) accounts for all 97 paths and explains how the cutoff can exclude the partner of 3,088. This example counts visits without the crossing condition.
- **Contribution to crossings.** At 103, fix any $K$. Among qualifying crossings, the fraction of starts taking at most $K$ odd steps before reaching 103 tends to zero as the starting bound grows. The result also holds within A. At $K=16$ and $N=10^{11}$ these paths account for **13,803,657 crossings (0.045336%)**. [The proof](studies/fixed-depth/README.md) bounds complete paths. Longer paths can share the same initial inverse steps.

## Reproduce

Extract the [English reproduction ZIP](https://github.com/Riku-Tono/collatz-conjecture/releases/download/v1.2.0/collatz-conjecture-v1.2.0-reproduction.zip) or the [v1.2.0 source archive with Japanese notes](https://github.com/Riku-Tono/collatz-conjecture/archive/refs/tags/v1.2.0.zip). Run from the extracted root with CPython 3.13. The offline checks use only the standard library.

```console
python -X utf8 -B reproduce.py
python -X utf8 -B reproduce.py --full
```

For just the five frequency-53 chapters run `python -X utf8 -B reproduce.py --frequency53`. Add `--full` to regenerate the weighted sums for all 332 targets. The full Python check across the repository includes the inverse census and forward scans through ten million. It also regenerates the restricted counts through 100 billion for at most 16 odd steps. Unrestricted totals at the largest cutoffs come from archived scans. [Reproduction instructions](REPRODUCE.md) also cover the separate raw rescans. The limiting identities in the earlier note depend on external density results. The finite checks give no certified numerical error bound for the limit.

## Licenses

Riku Tono licenses the **original source code** under the [MIT License](LICENSE-MIT.txt) and the **original research notes, documentation, figures and derived datasets** under [CC BY 4.0](LICENSE-CC-BY-4.0.txt). Source records and third-party materials retain their own terms. See [Licenses and attribution](LICENSE.md) for the scope of each license, the benchmark sources and a suggested credit.
