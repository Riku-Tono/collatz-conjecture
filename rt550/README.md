# A three-block pattern in the Rozier–Terracol Collatz catalogue

This is the companion to RT550-Note.pdf. The editable paper is RT550-Note.md. The finite audit starts from the definition in Rozier and Terracol and computes all its tables with integer arithmetic, except for the final display of percentages. No file from the original experiments is required. The paper distinguishes published facts, reproduced classifications and further comparisons. It makes no claim about historical priority or universal convergence.

## Reproduce

Use Python 3.10 or later. Both scripts use only the standard library. Keep audit.py and ranges.py together. To preserve the archived results, run the scripts in a clean directory containing copies of just these two files.

~~~sh
python audit.py
python ranges.py
~~~

The first command writes six files in results/ and prints a summary. An optional --out DIRECTORY argument redirects those six files. The second command always writes results/ranges.csv and may take longer. Both scripts raise an error on a failed numerical check. The guard in word() aborts a trajectory at 10,000 blocks. No trajectory here reached that guard.

## How to read the results

One shortcut step maps even n to n/2 and odd n to (3n+1)/2. Each compressed block starting at odd x removes all powers of two from 3x+1. Its length is the number of shortcut steps. The original-start convention includes the initial run of halvings of an even n as a single block. The odd-core convention discards it. The two conventions can give different three-block histories. R is the number of shortcut steps to the first visit to 1 at a block boundary. It is known only in retrospect.

- **rt_occurrences.csv** contains 593 segment records (n, j, q). Search bounds are n = 3 through 4614 and j = 1 through 92, inclusive. q counts odd inputs in the first j steps. end is the value after j steps. gap is end minus n. hit11 and hit103 refer only to states from time 0 through time j. strict_face and pass_end_T come from the entire original-start trajectory. j_minus_pass_end measures how many shortcut steps remain in that particular segment after the crossing ends.
- **strict_all.csv** contains one original-start row per n in 3 through 4614. rt is 1 for the 550 integers found at least once in the segment table. **odd_core_rt.csv** contains a second scan of only those 550 starts with the odd-core convention. n remains the original identifier.
- **strict_rt_edges.csv** counts original-start crossings in RT550 by source, target and face. Including a crossing on the same edge does not imply the same three-block history.
- **shares.csv** gives the exact numerator A and denominator passes for each comparison. require_103 = 1 restricts the denominator to crossings on trajectories visiting 103. The two rows with the same rt flag overlap. Percentages are rounded to six decimal places.
- **ranges.csv** gives counts by disjoint inclusive starting ranges. pass and A are unrestricted counts of crossings and A crossings. The suffix _103 restricts both counts to trajectories visiting 103. These two ranges are not used to enumerate additional catalogue entries.
- **summary.json** includes counts for both conventions, segment checks, comparison shares and the inverse lists used to check the proposition. odd_at_R65 lists the odd nine-step preimages of 103. inverse_depth10 lists every ten-step preimage of 103.

## Trajectory columns

Indices are zero-based. Boolean columns use 0 and 1. Blanks mean that the relevant block or statistic is absent.

| Columns | Meaning |
|---|---|
| mode, total | Starting convention and shortcut length to 1 from its starting point. |
| hit103, hit47, hit143 | Visit to that integer in the compressed trajectory, including the start. |
| focus | Number of blocks whose initial R lies between 32 and 127 inclusive. |
| entry_index, pass_index | First block starting at R in 64–95 and block crossing directly into 32–63. |
| entry_is_pass, pass_end_T | Whether both indices coincide and elapsed shortcut steps at the end of the crossing, measured from the selected starting point. |
| from_R, to_R, source, target, k | Remaining times, compressed states and length of the crossing block. |
| pre3 | Up to three consecutive block lengths ending with the crossing, separated by dots. Read as text. |
| face, A | Pattern A requires pre3 = 1.1.1. The suffix start means the scan began in the upper band. Inflow means it entered from above. The label none means no crossing. A equals 0 also for these non-crossers, which are excluded from share denominators. |
| continuous | Among A crossings, whether the three-unit pattern holds at every block from its first occurrence in the upper band through the crossing. |
| lower_source, lower_target, lower_R | Compressed edge crossing from 32–63 to 16–31 and the remaining time at its source, if present. |

## Sources and scope

1. [Rozier and Terracol, Discrete Mathematics 349, 115167 (2026)](https://doi.org/10.1016/j.disc.2026.115167). The comparison uses [arXiv v5](https://arxiv.org/pdf/2502.00948v5), Definition 1.1, Table 1 and Appendix C. The scripts enumerate the stated rectangle without downloading the paper. The archived results allow a separate row comparison against the appendix.
2. [Riku-Tono, coordinate audit](https://github.com/Riku-Tono/reproduction_paradoxical-sequence). Only the original benchmark and the projection to the first visit to 1 are used here.
3. [Riku-Tono, first-pass faces](https://github.com/Riku-Tono/paradoxical-sequence). The relevant boundary is 64–95 to 32–63 in the original-start convention.

The comparison by a visit to 103 is retrospective. Different starting integers can share an entire tail and several intervals can share one starting integer. Counts are not independent trials. See section 3 of the paper for the precise scope of the inverse-tree proof.
