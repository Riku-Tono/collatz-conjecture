# Reproducing the results

[Research overview](README.md) · [Source revisions](studies/connections/repositories.csv) · [Citation metadata](CITATION.cff) · [Licenses](LICENSE.md)

Extract the [v1.2.0 reproduction ZIP](https://github.com/Riku-Tono/collatz-conjecture/releases/download/v1.2.0/collatz-conjecture-v1.2.0-reproduction.zip) or the [tagged source archive](https://github.com/Riku-Tono/collatz-conjecture/archive/refs/tags/v1.2.0.zip). Run from the folder containing `reproduce.py`. The checks below use only the Python standard library. The tested environment is Windows with CPython 3.13. PowerShell 7.4 or later is needed only for the separate raw counts. Keep assertions enabled and preserve file line endings.

## Check just the five frequency-53 chapters

~~~console
python -X utf8 -B reproduce.py --frequency53
python -X utf8 -B reproduce.py --frequency53 --full
~~~

Both modes run offline. The repository-wide commands below include these checks.

| Chapter | Standard check |
|---|---|
| [Inverse sum](studies/inverse53/README.md) | Check the average's integer inequalities and parity words through depth 7. Recompute all 305 amplitude bounds from the 18,230 depth-32 preimages of 103. |
| [Congruence error](studies/residual103/README.md) | Verify finite identities at depths 1–5. Reconstruct 288 visit counts from saved histograms for 103 and bound the one-step discrepancy and 143 frequencies. |
| [Complex coefficient](studies/projection53/README.md) | Enclose the characteristic root and use 59,392 saved cells of integer moments to check the three terms at 103 and a bound for all real $2^{23}\le X\le2^{29}$. |
| [Doubling chains](studies/pairing53/README.md) | Verify the maximum at 41, twelve rational identities and the interior bounds from the saved table for 332 targets. |
| [Merger at 263](studies/merge263/README.md) | At $X=2^{23}$ recompute visits to seven targets, check addition at 263, compare lengths and enclose four angles. |

Adding `--full` recomputes the weighted sums for 332 targets through 12,582,912, the difference between 71 and 103 and the overall cancellation bound for 103. Section 3 covers regeneration of the large histogram and moment files. Python checks finite statements. It does not verify asymptotic arguments or rebuild external formal proofs.

## 1. Check the archive and the shared observations

```console
python -X utf8 -B reproduce.py
```

The release ZIP includes `SHA256SUMS`. If present, the runner checks all listed files before any computations. To verify the ZIP itself, compare its SHA-256 with the companion `.zip.sha256` file from the release. Reference tables stay in place while the runner compares regenerated files with them. A successful run ends with `PASS (quick, ... )` or `PASS (full, ... )`.

The quick run works offline. It checks the following results.

- [Common observations](studies/check_links.py) include seven benchmark hashes, 593 segments, all 538 catalogue crossings and the edge and run classifications for 1,582 crossings. The script also works out the example starting at 757.
- [Eight-study verification](studies/connections/verify.py) reconstructs 76,530 events from 2,750 starts and rebuilds seven tables. The [state audit](studies/state-audit/README.md) preserves five differences on four transition keys. One categorical label in 36 rows is in English here. The runner restores the source spelling in memory for the comparison with the [pinned hashes](studies/connections/inputs/provenance.csv).
- The [unit-run check](studies/unit-runs/verify.py) rebuilds eight tables using the saved census for the maximum. The RT550 check regenerates six files.
- [Boundary classification](studies/boundary103/verify.py) and [visit counts](studies/cancellation103/analyze.py) are checked directly through 100,000. Six saved visit files supply the counts for six derived tables and the [branch comparison](studies/figures/cancellation.svg).
- Two counting methods agree on 12 roots at five common cutoffs. The runner recomputes the cumulative and disjoint-interval rankings of all 2,188 families from [integer counts](studies/family/family.csv) using exact fractions.
- [The shift check](studies/shift2187/check.py) compares inverse words with an independent forward count at 103, tests the cutoff exception at 3,088 and assigns all 97 paths at the 17th odd step by congruence.
- [The interval check](studies/windows103/check.py) replays starts through 100,000, checks five common cutoffs against the earlier scan, and recomputes the ten disjoint intervals from 16 saved rows. The runner regenerates [the chart](studies/figures/windows.svg).
- [The fixed-depth check](studies/fixed-depth/check.py) compares direct and inverse counts for at most 16 odd steps through 100,000.

To run only the cross-study checks, use `python -X utf8 -B studies/check_links.py`.

## 2. Repeat the finite enumerations and analyses

```console
python -X utf8 -B reproduce.py --full
```

Allow several minutes. This includes the quick checks and adds the following computations.

| Study | Additional work |
|---|---|
| [RT550](studies/rt550/README.md) | Extend the scan from 4,615 through 100,000 and then to one million. Compare seven files. |
| [Unit runs](studies/unit-runs/README.md) | Enumerate the inverse tree at remaining time 63 both by blocks and by single steps. Check 12,474,275 odd landings and 1,386,952 possible A edges. Scan forward from 3 through ten million and compare eleven tables. |
| [Boundary at 103](studies/boundary103/README.md) | Compare forward block classification with inverse classification through one million. |
| [Cancellation](studies/cancellation103/README.md) | Recompute the inverse weights through a path cutoff of 100 million, the exponent sequences and the visit analyses. Compare nine tables. |
| [Related families](studies/family/README.md) | Independently count visits through ten million for the twelve roots of each of 730 families. Rebuild seven tables for all 2,188 families from saved counts. |
| [Bounded odd steps](studies/fixed-depth/README.md) | Recompute restricted crossings and A counts at five cutoffs through 100 billion by enumerating odd predecessors. |

**Both Python modes read saved unrestricted totals at ten billion and 100 billion.** The inverse census fixes the remaining time, while the forward scans bound the starting integer. These are different domains.

## 3. Regenerate the raw counts

These CPU-intensive scans use PowerShell 7.4 or later and compile the supplied C# with `Add-Type`. Run the blocks in order in one session from the archive root. The first block copies the counting programs to a fresh temporary folder to protect the archived counts.

```powershell
$ErrorActionPreference = 'Stop'
$work = New-Item -ItemType Directory -Path (Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString('N')))
Copy-Item -Path ./studies/cancellation103/scan.ps1, ./studies/family/*.ps1, ./studies/family/*.cs -Destination $work
```

### Integer data for the frequency-53 checks

[Recompute the moments](studies/projection53/moments.ps1) from starts 32,769 through 805,306,368 and compare every row in memory. The [congruence scan](studies/residual103/scan.ps1) covers starts above 25 billion through 150 billion. Use a separate subdirectory of `$work` from the preceding block and compare the regenerated histogram by SHA-256.

~~~powershell
& ./studies/projection53/moments.ps1
$defect = New-Item -ItemType Directory -Path (Join-Path $work 'residual103')
Copy-Item -LiteralPath ./studies/residual103/scan.ps1 -Destination $defect.FullName
& (Join-Path $defect.FullName 'scan.ps1') -Workers 3
$old = Get-FileHash -LiteralPath ./studies/residual103/raw-50000000000.bin
$new = Get-FileHash -LiteralPath (Join-Path $defect.FullName 'raw-50000000000.bin')
if ($old.Hash -ne $new.Hash) { throw 'Histogram mismatch' }
~~~

### Strict crossings at 103 through 100 billion

~~~powershell
Copy-Item -LiteralPath ./studies/windows103/direct.ps1 -Destination $work
& (Join-Path $work 'direct.ps1') -Workers 4
python -X utf8 -B ./studies/windows103/check.py (Join-Path $work 'rerun-100000000000.csv')
~~~

The comparison checks all 16 rows and every column against [the archived CSV](studies/windows103/direct-100000000000.csv). The [method and interval definitions](studies/windows103/README.md) explain the separate prefix count and the grouped 23-step maps. The larger cutoff applies only to 103.

### Six visit files through ten billion

```powershell
& (Join-Path $work 'scan.ps1') -Threads 3
foreach ($ref in Get-ChildItem ./studies/cancellation103/visits-*.bin) {
    $new = Join-Path $work $ref.Name
    if ((Get-FileHash $new).Hash -ne (Get-FileHash $ref.FullName).Hash) { throw $ref.Name }
    "Matched $($ref.Name)"
}
```

The six upper bounds are successive powers of ten from 100,000 through ten billion. Each binary file holds 65,536 little-endian signed 64-bit integers indexed by state, starting at zero. Counting stops before the first 1. A printed `high=0` records no hits on the designated high exclusion points.

### Twelve-root counts for 2,188 families

```powershell
& (Join-Path $work 'run.ps1') -Top 2187 -End 10000000000 -Workers 4
& (Join-Path $work 'check-gap.ps1')
$reference = [IO.File]::ReadAllLines((Resolve-Path ./studies/family/family.csv))
$actual = [IO.File]::ReadAllLines((Join-Path $work 'family.csv'))
if ($reference.Length -ne $actual.Length) { throw 'Different row counts' }
for ($i = 0; $i -lt $actual.Length; $i++) {
    if ($reference[$i] -cne $actual[$i]) { throw "Different row $($i+1)" }
}
"Matched $($actual.Length) lines"
```

The comparison uses text lines to allow for platform-specific line endings. The separate gap check covers the shifted crossing conditions. The primary ranking uses the raw sum of twelve branch counts as its denominator. The shifted crossing counts appear in supplementary columns.

### Earlier scan through one billion

```powershell
& ./studies/boundary103/run.ps1 -Limit 1000000000
```

Compare standard output with the [cumulative counts](studies/boundary103/counts.csv) and [interval extrema](studies/boundary103/ranges.csv). The floating-point correction sums and exact integer counts occupy separate columns.

## 4. Check upstream inputs online

```console
python -X utf8 -B studies/connections/sources.py
```

This optional step needs network access to GitHub. It rebuilds the inputs from eight pinned public revisions and checks 38 source hashes and the file pairs recorded as identical. It neither runs upstream programs nor refits the original models.

## 5. Reading the versions

The [earlier 103 note](studies/boundary103/README.md) gives the corrected block lengths $(5,1,1)$ for 757 and the sufficient cutoff $M\ge\max\{r,T(r)\}$ for the boundary sum. The table values are unchanged. In that note, $F_M$ includes paths that leave the cutoff and return. The [later cancellation analysis](studies/cancellation103/README.md) truncates each path on its first exit.

The conditional limit formulas rely on external density and equidistribution results. The finite integer counts are independent of those assumptions. Each source retains its own attribution and terms.
