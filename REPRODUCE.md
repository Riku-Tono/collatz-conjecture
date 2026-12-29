# 検算手順 / Reproduction

[日本語の総説](README.md) · [English overview](README.en.md) · [8件の固定版](connections/repositories.csv)

GitHub の **Code → Download ZIP** で取得したフォルダーを展開し、`reproduce.py` がある場所から実行する。動作確認環境は Windows、CPython 3.13、PowerShell 7。Python 検算は標準ライブラリのみを使い、元の結果ファイルを上書きしない。`-O` や `PYTHONOPTIMIZE` で検査を無効にしないこと。

Extract the whole archive and run from its root with CPython 3.13. The Python tests use the standard library, work offline and keep reference outputs intact. Leave assertions enabled. Preserve the original line endings for byte comparisons.

## 1　保存データと章間の照合 / Offline checks

```console
python -X utf8 -B reproduce.py
```

- [章間照合](check_links.py)でRT550の7ファイルのSHA-256、593区間、538通過の初期値・位置・分類、全1,582通過の辺や連続長による判定を照合する。757の例も直接計算する。
- [8研究の検算](connections/verify.py)で7表を再生成し、2,750初期値から76,530事象を再構成する。[状態表の独立検算](state-audit/check_states.py)は公開CSV4表を使用し、原表との差5項目を確認する。
- [単位ブロック](unit-runs/verify.py)の軽量検算では8表を再生成する。最大例の選択には保存した全列挙表を使う。RT550は区間別の追加走査を除く6ファイルを再計算する。
- [103の直接検算](boundary103/verify.py)と[訪問数の検算](cancellation103/analyze.py)を10万まで行う。保存済みの6つの訪問数ファイルから6表と[グラフ](figures/plot.py)を再生成する。
- 2つの集計法で共通する12根×5上限の60個の訪問数を照合し、[整数族の生の件数](family-study/family/family.csv)から2,188組の累積・非重複区間の順位を有理数で再計算する。

The quick test verifies the pinned projections offline, recalculates the small benchmark and state comparisons, cross-checks shared starts and events, and recomputes the two family rankings from saved integer counts. Running `python -B check_links.py` alone performs just the cross-study checks.

## 2　全列挙と再集計 / Full Python checks

```console
python -X utf8 -B reproduce.py --full
```

通常の検算に次の処理を加える。全体で数分かかる場合がある。

| 計算 / Computation | 検査内容 / Scope |
|---|---|
| [RT550](rt550/README.md) | 4,615〜10万、10万超〜100万の追加走査を含む7ファイル |
| [Unit runs](unit-runs/README.md) | 残り63の逆像をブロック単位と1ステップ単位で列挙。3から1,000万までの順方向走査を含む11表 |
| [Boundary 103](boundary103/README.md) | 初期値100万まで、順方向のブロック判定と逆像分類を照合 |
| [Cancellation](cancellation103/README-ja.md) | 経路上限1億までの逆像重み、指数列、訪問数の分析を含む9表 |
| [Family](family-study/family/README-ja.md) | 1,000万まで730組×12根を別実装で再計算。保存した全2,188組の件数から7表を再生成 |

Full mode adds two depth-63 enumerations, the forward scan through ten million, the RT comparison ranges, a direct million-start check, the inverse-weight calculation through a path cutoff of 100 million and an independent check on 730 families through ten million. It rebuilds the derived tables for all 2,188 families. **Both Python modes read the saved counts at ten billion.** Section 3 describes how to regenerate those inputs.

## 3　整数の全数走査 / Regenerate raw counts

PowerShell 7 の `Add-Type` でC#をコンパイルする。以下の例は参照ファイルの上書きを避けるため、一時フォルダーに計数用のファイルを複製する。各ブロックを同じセッションで順に実行する。

Use PowerShell 7 from the repository root. Run the blocks below in order in one session. They copy just the counting programs into a new temporary directory and leave the archived files intact. The scans are CPU intensive. On a different operating system the C# CSV line endings may differ, so compare CSV rows as text.

```powershell
$ErrorActionPreference = 'Stop'
$work = New-Item -ItemType Directory -Path (Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString('N')))
Copy-Item -Path ./cancellation103/scan.ps1, ./family-study/family/*.ps1, ./family-study/family/*.cs -Destination $work
```

### 103の訪問数 / Six visit files

```powershell
& (Join-Path $work 'scan.ps1') -Threads 3
foreach ($ref in Get-ChildItem ./cancellation103/visits-*.bin) {
    $new = Join-Path $work $ref.Name
    if ((Get-FileHash $new).Hash -ne (Get-FileHash $ref.FullName).Hash) { throw $ref.Name }
    "Matched $($ref.Name)"
}
```

各ファイルは0〜65,535を添字とする符号付き64ビット整数65,536個、リトルエンディアン。最初の1で止まり、1は数えない。上限は10万、100万、1,000万、1億、10億、100億。各行の `high=0` は指定した高位除外点への訪問が検出されなかったことを示す。

### 2,188組 / Twelve-root counts and skip check

```powershell
& (Join-Path $work 'run.ps1') -Top 2187 -End 10000000000 -Workers 4
& (Join-Path $work 'check-gap.ps1')
$reference = [IO.File]::ReadAllLines((Resolve-Path ./family-study/family/family.csv))
$actual = [IO.File]::ReadAllLines((Join-Path $work 'family.csv'))
if ($reference.Length -ne $actual.Length) { throw 'Different row counts' }
for ($i = 0; $i -lt $actual.Length; $i++) {
    if ($reference[$i] -cne $actual[$i]) { throw "Different row $($i+1)" }
}
"Matched $($actual.Length) lines"
```

`check-gap.ps1` は整数族へ平行移動した通過条件での高位除外を検査する。主比較は12本の根の合計が分母で、移動後の通過条件を使う列は補助的なもの。各上限の順位は累積なので、区間が独立とは限らない。

### 初期の10億計算 / Earlier billion-start scan

```powershell
& ./boundary103/run.ps1 -Limit 1000000000
```

標準出力を[累積表](boundary103/counts.csv)と[区間ごとの最小・最大](boundary103/ranges.csv)に照合する。浮動小数点で求めた補正和と整数で数えた件数は別の列である。

## 4　原典との照合 / Optional online check

```console
python -X utf8 -B connections/sources.py
```

このコマンドだけはGitHubへの通信が必要。指定した[8コミット](connections/repositories.csv)のアーカイブから入力を再構成し、[38件の出典ハッシュ](connections/inputs/provenance.csv)と同一ファイルの組を確認する。各リポジトリで行った全標本の作成、統計モデルの再学習、原論文からの転記は再実行しない。

This optional check downloads the pinned public snapshots, rebuilds the inputs and compares the source hashes. It does not execute upstream code or refit the original models.

## 5　版の扱い / Editorial notes

- 既存8研究には変更を加えず、[横断検証](connections/README.ja.md)と[単位ブロックの研究](unit-runs/README.md)は両方とも v1.0.0 の検算対象を保持した。古い総説の未確認事項については、後続の行単位の照合結果を採用した。
- [103の旧稿](boundary103/Collatz103-ja.md)第4節で、757からの長さを $(5,1,1)$ に訂正。第5節の境界和の証明では $M\ge\max\{r,T(r)\}$ を明記した。表の値は変わらない。同節の $F_M$ は上限を越えて戻る経路も含める。後の[相殺の研究](cancellation103/README-ja.md)では、最初に上限を越えたところで経路を切っている。
- The earlier 103 note now gives the corrected block lengths for 757 and a sufficient cutoff for its boundary-sum identity. Its conditional limiting formulas rely on external density and equidistribution results. The finite counts are independent of those assumptions.
