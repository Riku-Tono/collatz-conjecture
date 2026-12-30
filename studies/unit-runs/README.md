# Unit runs at a fixed Collatz boundary

[Illustrated summary](Unit-runs-en.pdf) · [Proofs and methods](Research-note.md) · [Source revisions](inputs/repositories.csv)

A unit block is a block with exactly one halving. Count consecutive unit blocks ending at the crossing from 64 remaining steps to 63, including an initial even block if present. For an odd landing $y$, the maximum run length is $1+\nu_3(y+1)$. See [the local inverse table](results/local_inverse.csv) for the effect of the chosen downstream condition.

- With a visit to 103, exactly two crossing edges allow a run of at least three. Runs of length at least five occur only for 62, 190 and the doubling family of 63.
- Without that visit condition, the [finite census](results/census.csv) gives a maximum of 16 at this boundary. The unique [witness](results/witnesses.csv) is 710,491,111,422. This bound applies only to the specified boundary.
- The [comparison by visited integer](results/gates.csv) shows how conditioning can reverse the observed gap between the catalogue and other starts. The separate [forward scan](results/scale.csv) counts observations through ten million.
- Of 55 selected records on trajectories with pattern A, the A crossing occurs before the selected event in 4 cases and after it in 51. [Event matches](results/shape_pass_275.csv) and [state differences](results/state_review.csv) connect this chapter to the other studies.

## Reproduction

In the extracted package, run these commands from the studies/unit-runs directory. Python 3.13.17 on Windows was used for the checks. Only the standard library is required. All checks run offline.

```console
python verify.py
python verify.py --full
```

The first command checks SHA-256 for the listed files, the 593 benchmark intervals, the 538 pass records, the local inverse lists, the witness trajectories, the conditioning comparison and the supporting 03/04/06 cross-checks. It recomputes eight result tables and uses the stored full census to pick the extremal witness. It does not certify maximality independently of that census.

The second command adds both exhaustive inverse enumerations at depth 63 and the forward scan from 3 through 10,000,000. It compares all 11 reference CSVs byte for byte. The two inverse algorithms track each valuation's count, minimum and sum together with residue counts. A full check takes longer than the first command. Each uses a temporary output directory. No existing reference data are overwritten.


### Data and algorithms

- [verify.py](verify.py) builds each small trajectory one shortcut step at a time. It compares the original-start classes by integer and event index. The prefix of each trajectory is counted only until the first 1. The [crossing table](results/crossings.csv) and [run counts through 103](results/runs_via_103.csv) use one row per start and one count per crossing, respectively.
- [census.py](census.py) reverses the map by whole blocks and again by individual shortcut steps. Run `python census.py` for this portion alone. Each positive budget removes the return through 1.
- [scale.py](scale.py) memoizes odd tails in increasing order of starting integer. It uses the modulo-16 test of Proposition 1 and never propagates the special initial-even case. [The million-start edge list](results/edges_1M.csv) counts starts by integer edge. For the larger ten-million scan only summary counts are stored.
- [context.py](context.py) joins 06 to the 08 crossing definition and checks both sides of the 03 pair words. Inputs are projections of pinned public CSVs from the earlier eight-study cross-check. The first two digits of each input name give the source ID in [repositories.csv](inputs/repositories.csv). Study 08 uses the 2026-06-27 ZIP member postpass_step1_first_pass_classes.csv. The manuscript identifies related sources and earlier results.
- [reference_sha256.csv](inputs/reference_sha256.csv) lists the seven baseline output hashes of the earlier RT550 replication package, which was replayed separately. Those files and its scripts are not dependencies of this follow-up. The substantive comparisons use the transcribed public benchmark and computed trajectories.
