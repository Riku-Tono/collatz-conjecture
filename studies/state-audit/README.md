# State transitions and feature changes in B001–B004

[Review of the five flags](flag-review.csv) · [Independent comparison](../unit-runs/results/state_review.csv) · [Original and recomputed labels](../connections/results/bundle_comparison.csv)

Two studies of paired Collatz trajectories report the same 100 observations across 22 transition keys. Comparing the source and target states directly reveals **five discrepancies in 198 feature flags**. They affect four keys, all in B001, accounting for 45 observations. Both sets of labels remain available.

This audit starts from the published state dictionary and state sequences for 50 pairs. It checks the transitions and labels within those records. It does not reconstruct the initial sampling process or generate trajectories from starting integers.

## Reproduce the audit

The [data directory](data/) contains four tables. In `local_state_words_by_pair.csv`, the English label `multiple_differences` replaces a Japanese label in `source_minus4_split_type` on 36 rows. It means that several features differ at position −4. The other three files are unchanged. The repository retains the original paired table under `ja/`, separately from the English release.

From the directory containing this README, run the following with Python 3.9 or later. The standalone script uses only the standard library.

```console
python -B check_states.py ./data
```

The final argument specifies the folder containing the CSV files. If omitted, the program reads the current directory. [The script](check_states.py) works offline, leaves the inputs unchanged and prints SHA-256 digests, group counts and each differing flag. It reports the known differences as findings. Invalid input, duplicate keys and inconsistent transition counts raise errors.

The links below identify the source versions. The [cross-study provenance table](../connections/inputs/provenance.csv) records the original digests. For the paired table, the repository's `reproduce.py` restores the original label in memory before checking the source SHA-256. The English file on disk has a different digest. The audit compares the state identifiers directly, so the translated label has no effect on these counts.

| Input | Pinned source |
|---|---|
| State dictionary | [local_state_dictionary.csv](https://github.com/Riku-Tono/collatz-conditioned-state-audit/blob/9050cc56f97210a7f8b9716392df8cbfde245f88/source/local_state_dictionary.csv) |
| Paired state sequences | [local_state_words_by_pair.csv](https://github.com/Riku-Tono/collatz-conditioned-state-audit/blob/9050cc56f97210a7f8b9716392df8cbfde245f88/source/local_state_words_by_pair.csv) |
| Published flags for nine features | [cross_basin_feature_change_flags.csv](https://github.com/Riku-Tono/collatz-co-change-bundles/blob/42c8f58046f3adcd27f2c37d482e6c8853fa7326/data/cross_basin_feature_change_flags.csv) |
| Conditioned transition counts and labels | [minus4_to_minus3_transition_table.csv](https://github.com/Riku-Tono/collatz-conditioned-state-audit/blob/875df7e882198b0fb0c3b904e21d6dedeed7ae4f/position-audit/minus4_to_minus3_transition_table.csv) |

## How many successors does a state have?

Each pair has a `miss` side and a `control` side. Each side supplies a sequence of six states at positions −5 through 0. The two sides differ at position −4 in 36 pairs and agree there in 14. All 50 miss trajectories have distinct identifiers. Only four control trajectories appear, used 26, 8, 4 and 12 times. This reuse limits the independence of the 100 records.

Counting each adjacent pair of positions once gives 500 possible observations. The missing-state marker `S000` excludes 80 transitions from −5 to −4. The remaining 420 observations contain 30 distinct source states and 37 distinct ordered pairs of source and target states.

| Grouping key | Groups with one observed successor / all groups | Groups with a single observation |
|---|---:|---:|
| Source state | 24 / 30 | 8 |
| Source state and source position | 24 / 30 | 8 |
| Source state, position and side | 31 / 38 | 8 |
| Source state, position, side and terminal sequence | 56 / 56 | 10 |
| Source state and terminal sequence | 43 / 43 | 10 |

Each denominator counts distinct grouping keys. The script reports both `unique`, meaning one observed successor, and `dominant>=95%`, meaning at least 95% of observations in a group share a successor. The two counts agree for this sample.

The terminal sequence consists of the four states at positions −3 through 0. The two sides of each pair share this sequence, and there are four distinct sequences. For transitions starting at −4 or later, the terminal sequence already contains the destination. For the 20 valid observations from −5 to −4, each of the nine source states already has a single observed successor. Thus the 56/56 and 43/43 results describe retrospective groups. Prediction using only information available before the transition remains untested.

## Which features change from −4 to −3?

The two transition tables agree on the number of observations for each key consisting of basin, source state and target state. Pooling across basins also reproduces the source–target frequencies counted from the paired state sequences.

For each key, the audit assigns a 1 to a feature exactly when the source and target dictionary values differ. Of the 22 × 9 comparisons, five published values of 1 become 0.

| B001 identifier | Transition | Observations | Features with equal dictionary values |
|---|---|---:|---|
| A001 | S017 → S012 | 40 | `front`, `chain_status` |
| A004 | S021 → S012 | 2 | `chain_status` |
| A005 | S023 → S012 | 2 | `chain_status` |
| A006 | S020 → S012 | 1 | `chain_status` |

A001 contributes 40 observations once, even though two of its flags differ. The recomputed combinations agree with all 22 labels in the conditioned transition table.

| Recomputed feature changes | Keys | Observations |
|---|---:|---:|
| All nine | 9 | 18 |
| All except `chain_status` | 9 | 18 |
| Six | 3 | 52 |
| Three | 1 | 12 |
| **Total** | **22** | **100** |

Some features derive from the same numerical quantities. Counting the changed fields as independent evidence would overstate the information in a transition.
