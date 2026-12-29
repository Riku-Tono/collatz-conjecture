# How eight Collatz studies connect

**Shared events, stopping rules and state labels in finite trajectories**  
Riku Tono · v1.0.0 · Research report with verification data and code

[English report](Collatz-connections-en.pdf) · [日本語版](Collatz-connections-ja.pdf) · [日本語の案内](README.ja.md) · [Pinned sources](repositories.csv)

The same step can be a first crossing, a skip over an exit layer and part of a paired state sequence. For example, the path from **2289** begins 2289 → 1717 → 161. The second move has five divisions by two. Its remaining sum drops from 68 to 63. This one event is identifiable in studies 08, 07 and 06. The start appears in the benchmark in 05 and the pair TW0048 in 03. Its state transition also contributes to the B001 tally in 04.

The eight repositories describe a connected set of observations. They reuse data at several levels. The right unit of comparison changes along the way. Neither these links nor the resulting counts establish convergence for arbitrary integers, a causal mechanism or out-of-sample prediction.

## Reading order and evidence

Study numbers are stable identifiers. Arrows in the report indicate a reading order. They carry no implication of logical dependence or chronology.

| Studies | What can be checked | Evidence in this release |
|---|---|---|
| 01 to 05, experiment 2-A | The conditional passage-rate difference agrees to better than 1e-10. | [Rates](results/rates.csv) |
| 05 and 08 | Nine shared CSVs, including two benchmark inputs and seven escape tables, are byte-identical. The interval multiset agrees separately. | [Shared files](inputs/identical_files.csv) |
| 08 to 07 | All 538 first passes match events in sample A. Three are misses. | [One row per pass](results/pass_to_hall.csv) |
| 07 to 06 | The shape selector recovers exactly the 275 detail records in 06, including 47 controls. | [Counts by sample](results/samples.csv) |
| 07 to 02 | Both releases use the same hall CSV. The prefix comparison covers 532 events from 22 starts. | [Groups](results/prefix_groups.csv) and [contrasts](results/prefix_contrasts.csv) |
| 06 to 03 | All 50 pairs belong to the 210 candidates. Four controls recur. | [Pairs](inputs/03_pairs.csv) and [conditioning](results/conditioning.csv) |
| 03 and 04 | The same 22 arrow counts yield four conflicting labels. | [Side-by-side comparison](results/bundle_comparison.csv) |

The first two links describe a baseline and its reuse. The remaining links are joins or recounts for specified finite tables. In particular, evidence that motivated a boundary study does not show that its observations explain the discrepancy in 01.

## Reproduce the cross-checks

Extract the entire ZIP. From the directory containing this file run the following with CPython 3.13, the tested interpreter series. Only the standard library is needed.

```console
python verify.py
```

The default check is offline. It verifies SHA-256 for the listed package files, recomputes the seven result tables in a temporary directory and compares them byte for byte. A successful run ends with a summary including **4 known label discrepancies retained**. A mismatch raises an error. The check neither overwrites the references nor executes any upstream code.

An optional second check requires network access to GitHub.

```console
python sources.py
```

It reads the eight public snapshots at the commits in [repositories.csv](repositories.csv), checks ten identical file pairs and reconstructs the field projections in a temporary directory. It compares them with `inputs/`, including the 38 source-file SHA-256 values in [provenance.csv](inputs/provenance.csv). For paths containing `!`, the digest covers the named archive member. The public snapshots and the selected fields are sufficient for these checks. They do not include a rerun of the large original model fits, every upstream sampling experiment, the original parsing of the benchmark paper or the process by which the candidate pairs were discovered.

## Coordinate and counting conventions

- **01, 05 experiment 2-A.** The accelerated step on an odd integer x records k = v2(3x+1), then moves to (3x+1)/2^k. Escape words end when the upper bound is exceeded. Their actual and iid distributions differ. In 01 the reported logistic AUC with the score rises from 0.5363 to 0.5643 across lengths 3 to 6. The lowest reported projection RMSE is 0.000493147 versus 0.000440978 for reweighting. The extracted tables support these summaries without refitting. At 64-95 to 32-63 the actual and iid conditional rates are about 0.116249 and 0.108388. The transition mass difference is negative even as the conditional difference is positive because the starting mass differs.
- **05 experiment 1.** For each of 593 intervals taken from the repository transcription of the Rozier and Terracol benchmark, the program recomputes the odd count q and endpoint after j applications of T. On odd inputs T divides 3n+1 by two once. On even inputs T halves n. The two conditions are 3^q < 2^j and T^j(n) ≥ n. There are 550 distinct starts. The finite benchmark is credited below.
- **05 experiment 3 and 08.** Here R is the sum of remaining divisions up to 1. The original_n_strict version prepends v2(n) when positive. The odd_core version discards those initial divisions. In the first version, 538 starts pass from 64-95 to 32-63. Of these, 469 have the last three k values equal to one, including the crossing step. This combines 365 starts already in the band and 104 arriving from above. The narrower full A signature counts only the 365. The corresponding odd_core count is 377. Asking if the first event in the band already crosses gives 5 in strict mode and 7 in odd_core mode, with no A requirement.
- **07 and 06.** Sample A in the route table is exactly the set of 550 benchmark starts. The other four groups add 2,200 starts. To reconstruct the hall, use the three bands in the report and keep sample-band cells with at least ten passes. This removes twelve events from sample B in 128-255. The 76,530 retained events agree in sample, trajectory, zero-based index, band, both R values, k, distance and miss flag. The 64-127 interval in 07 is wider than 64-95 in 08. The matched events have the same lower edge.
- **07 and 02.** In 02 the source manifest's 104,272 bridge rows refer to distinct three-field event keys. There are 140,623 raw rows. Duplicate keys agree in the fields compared here. Of the 74,116 keys also in 07, the seed-1 prefix comparison retains 532 events. The split draws 5,000 odd starts each from the lower and upper halves of 1 through 1,000,000 with Python seeds 10001 and 20001. The 14 eligible horizons are coded in `verify.py`. Multiple horizons for the same event yield 3,382 rows. Within a group the means weight these expanded rows. The reported contrast weights the three other group means equally. Pooling their rows changes the magnitude. Starts may occur in more than one group. The classification is retrospective and drawdown does not follow the expected direction.
- **06 and 03.** Match pairs by the four sample and trajectory identifiers. In 06 all 210 candidate rows have index -4, yet the eight numeric fields in those rows match index -3 in the terminal-zero paired table. At -4 they never match as complete tuples, with some missing values. The paired table and state words use terminal position 0 in this report. Of the 50 selected pairs, 36 differ at -4 and 14 already agree there.
- **03 and 04.** The four suffix group names are recovered from the conditioned table of 03. Both sides share the states at -3 through 0. Transitions touching S000 are omitted. The 56 fully conditioned groups each have one successor, including ten single observations. The source classification uses a dominant share threshold of 0.95. The program checks actual out-degree separately. Suffix labels include future information. At -4 to -3 all 100 observations agree in frequency across 22 keys including basin, source and target. In B001, 04 marks unchanged fields as changes on four keys representing 45 observations. Direct field comparison agrees with 03 on all 22 labels. The two versions give 12 versus 9 all-feature rows and 6 versus 9 all-except-chain-status rows. B001 and B004 share two exact patterns in the direct comparison versus one in 04. Both versions retain the three R-related changes on all 22 keys. The original classifications remain visible.

## What the selector establishes

In these records R after the step equals R before minus k. With lower band edge b and distance d = R before minus b, crossing the edge means k > d. Skipping the layer at distances 0, 1 and 2 therefore corresponds to d ≥ 3 and k > d. This agrees with every observed miss flag. The observed misses have d from 3 through 8. All three lower edges are multiples of 32. The residue pair gives d modulo 32 and k modulo 32. Since k is at most 13 here, it recovers k exactly in this sample. Extra matches at d = 35, 36 and 37 illustrate loss of position under this reduction. Restricting d to the observed miss range recovers the 228 misses. The miss labels themselves supplied the allowed shapes and range.

A useful next test would fix the selector before evaluating a disjoint set of starting values, report shared suffixes and keep repeated controls together. A predictive test would also need to replace all quantities defined using the completed trajectory.

## Attribution and scope

Riku Tono, eight GitHub studies linked in [repositories.csv](repositories.csv). Source tables are projected to the fields needed here. The report, verification code and derived comparisons form the present synthesis. Original records remain separate. No new blanket license is asserted for upstream materials. Study 01 describes its code as MIT and reports, figures and text as CC BY 4.0. Refer to the respective sources for terms.

Olivier Rozier and Claude Terracol, [Paradoxical behavior in Collatz sequences](https://arxiv.org/abs/2502.00948), arXiv:2502.00948. The benchmark refers to their Appendix C as transcribed in studies 05 and 08. The subsequent coordinates, group labels and cross-study comparisons belong to the present research series.
