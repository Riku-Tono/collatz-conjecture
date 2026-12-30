# 検算手順 / Reproduction

[日本語の総説](README.md) · [English guide](../REPRODUCE.md) · [8件の固定版](../studies/connections/repositories.csv)

この作業ツリーか、[GitHubの最新版](https://github.com/Riku-Tono/collatz-conjecture/archive/refs/heads/main.zip)を展開したフォルダーで、`reproduce.py` がある場所から実行する。[旧版の再現用ZIP](https://github.com/Riku-Tono/collatz-conjecture/releases/download/v1.1.0/collatz-conjecture-v1.1.0-reproduction.zip)は v1.1.0 時点の内容で、周波数53の各章を含まない。動作確認環境は Windows、CPython 3.13、PowerShell 7.4 以降。Python 検算は標準ライブラリのみを使い、元の結果ファイルを上書きしない。`-O` や `PYTHONOPTIMIZE` で検査を無効にしないこと。

再現用ZIPに含まれる `SHA256SUMS` は検算開始時に自動で照合する。

## 周波数53の5章だけを検算する

~~~console
python -X utf8 -B reproduce.py --frequency53
python -X utf8 -B reproduce.py --frequency53 --full
~~~

どちらもオフラインで実行できる。全体検算にも同じ処理が含まれる。

| 章 | 通常の検算 |
|---|---|
| [逆像和](inverse53.md) | 標的平均の証明で使う整数不等式と深さ7までの偶奇語を検査。固定103の深さ32の18,230逆像から全305周波数の上下界を再計算。 |
| [合同残差](residual103.md) | 深さ1〜5の有限恒等式を照合。固定した288区間の保存度数から103の訪問数を復元し、1手の残差と143周波数の振幅を検算。 |
| [複素係数](projection53.md) | 特性根を囲い、保存された59,392区間の整数モーメントから103での3項と全実数 $2^{23}\le X\le2^{29}$ の誤差上界を確認。 |
| [奇数ごとの相殺](pairing53.md) | 41の最大性、12件の有理数の恒等式、332標的の保存表から得る内部の残存率の上界を確認。 |
| [263での合流](merge263.md) | $X=2^{23}$ で7標的への訪問を再計数。175と526の寄与が足し合わされること、長さの不等式、偏角4個を検算。 |

`--full` では、相殺の章で12,582,912までを走査し、332標的の重み付き和、71と103の差、103の全体の残存率の評価も再計算する。合同残差と複素係数に使う大規模な元データは第3節で別途作り直せる。漸近評価の証明や外部定理の形式検証はPythonの検査範囲に含まない。

## 1　保存データと章間の照合 / Offline checks

```console
python -X utf8 -B reproduce.py
```

- [章間照合](../studies/check_links.py)でRT550の7ファイルのSHA-256、593区間、538通過の初期値・位置・分類、全1,582通過の辺や連続長による判定を照合する。757の例も直接計算する。
- [8研究の検算](../studies/connections/verify.py)で7表を再生成し、2,750初期値から76,530事象を再構成する。[状態表の独立検算](../studies/state-audit/check_states.py)は4表を使用し、原表との差5項目を確認する。状態語の表は36行で分類名を英訳した。検算では元の表記に戻してから出典のハッシュと照合する。
- [単位ブロック](../studies/unit-runs/verify.py)の軽量検算では8表を再生成する。最大例の選択には保存した全列挙表を使う。RT550は区間別の追加走査を除く6ファイルを再計算する。
- [103の直接検算](../studies/boundary103/verify.py)と[訪問数の検算](../studies/cancellation103/analyze.py)を10万まで行う。保存済みの6つの訪問数ファイルから6表と[グラフ](../studies/figures/plot.py)を再生成する。
- 2つの集計法で共通する12根×5上限の60個の訪問数を照合し、[整数族の生の件数](../studies/family/family.csv)から2,188組の累積・非重複区間の順位を有理数で再計算する。
- [2,187の移動](shift2187.md)では103からの逆像と順方向の列挙を照合し、初期値3,088の例外と、奇数操作17回の97経路の割り当てを検査する。
- [観測区間の比較](windows103.md)は10万まで直接追跡し、旧版と重なる5上限を照合する。保存した16上限の件数から10区間の比較と[図](../studies/figures/windows.svg)を再生成する。
- [奇数操作の回数制限](fixed-depth.md)では、16回以下に限った10万までの順方向計数と逆像列挙を比較する。

## 2　全列挙と再集計 / Full Python checks

```console
python -X utf8 -B reproduce.py --full
```

通常の検算に次の処理を加える。全体で数分かかる場合がある。

| 計算 / Computation | 検査内容 / Scope |
|---|---|
| [RT550](../studies/rt550/README.md) | 4,615〜10万、10万超〜100万の追加走査を含む7ファイル |
| [Unit runs](unit-runs.md) | 残り63の逆像をブロック単位と1ステップ単位で列挙。3から1,000万までの順方向走査を含む11表 |
| [Boundary 103](boundary103-guide.md) | 初期値100万まで、順方向のブロック判定と逆像分類を照合 |
| [Cancellation](cancellation103.md) | 経路上限1億までの逆像重み、指数列、訪問数の分析を含む9表 |
| [Family](family.md) | 1,000万まで730組×12根を別実装で再計算。保存した全2,188組の件数から7表を再生成 |
| [奇数操作16回以下](fixed-depth.md) | 上限10万〜1,000億の5時点で、奇数逆像の列挙により通過数とA型数を再計算 |

回数を制限しない100億と1,000億の総数には、どちらのPython検算も保存した件数を使う。

## 3　整数の全数走査 / Regenerate raw counts

PowerShell 7.4 以降の `Add-Type` でC#をコンパイルする。以下の例は参照ファイルの上書きを避けるため、一時フォルダーに計数用のファイルを複製する。各ブロックを同じセッションで順に実行する。

```powershell
$ErrorActionPreference = 'Stop'
$work = New-Item -ItemType Directory -Path (Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString('N')))
Copy-Item -Path ./studies/cancellation103/scan.ps1, ./studies/family/*.ps1, ./studies/family/*.cs -Destination $work
```

### 周波数53の検算に使う整数データ

[整数モーメントの照合](../studies/projection53/moments.ps1)は32,769〜805,306,368の初期値を走査し、保存表と行ごとに比較する。[合同残差の走査](../studies/residual103/scan.ps1)は250億超から1,500億までを対象とする。直前の `$work` の下に専用のフォルダーを作り、生成したファイルのSHA-256を比較する。

~~~powershell
& ./studies/projection53/moments.ps1
$defect = New-Item -ItemType Directory -Path (Join-Path $work 'residual103')
Copy-Item -LiteralPath ./studies/residual103/scan.ps1 -Destination $defect.FullName
& (Join-Path $defect.FullName 'scan.ps1') -Workers 3
$old = Get-FileHash -LiteralPath ./studies/residual103/raw-50000000000.bin
$new = Get-FileHash -LiteralPath (Join-Path $defect.FullName 'raw-50000000000.bin')
if ($old.Hash -ne $new.Hash) { throw 'Histogram mismatch' }
~~~

### 103経由の通過を1,000億まで再計数

~~~powershell
Copy-Item -LiteralPath ./studies/windows103/direct.ps1 -Destination $work
& (Join-Path $work 'direct.ps1') -Workers 4
python -X utf8 -B ./studies/windows103/check.py (Join-Path $work 'rerun-100000000000.csv')
~~~

[保存したCSV](../studies/windows103/direct-100000000000.csv)の16行すべての全列と照合する。[集計方法](windows103.md)に最初の23手の処理と区間の定義を記した。1,000億までの走査は103だけを対象とする。

### 103の訪問数 / Six visit files

```powershell
& (Join-Path $work 'scan.ps1') -Threads 3
foreach ($ref in Get-ChildItem ./studies/cancellation103/visits-*.bin) {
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
$reference = [IO.File]::ReadAllLines((Resolve-Path ./studies/family/family.csv))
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
& ./studies/boundary103/run.ps1 -Limit 1000000000
```

標準出力を[累積表](../studies/boundary103/counts.csv)と[区間ごとの最小・最大](../studies/boundary103/ranges.csv)に照合する。浮動小数点で求めた補正和と整数で数えた件数は別の列である。

## 4　原典との照合 / Optional online check

```console
python -X utf8 -B studies/connections/sources.py
```

このコマンドだけはGitHubへの通信が必要。指定した[8コミット](../studies/connections/repositories.csv)のアーカイブから入力を再構成し、[38件の出典ハッシュ](../studies/connections/inputs/provenance.csv)と同一ファイルの組を確認する。各リポジトリで行った全標本の作成、統計モデルの再学習、原論文からの転記は再実行しない。

## 5　版の扱い / Editorial notes

- 既存8研究には変更を加えず、[横断検証](connections.md)と[単位ブロックの研究](unit-runs.md)は両方とも v1.0.0 の検算対象を保持した。古い総説の未確認事項については、後続の行単位の照合結果を採用した。
- [103の旧稿](boundary103.md)第4節で、757からの長さを $(5,1,1)$ に訂正。第5節の境界和の証明では $M\ge\max\{r,T(r)\}$ を明記した。表の値は変わらない。同節の $F_M$ は上限を越えて戻る経路も含める。後の[相殺の研究](cancellation103.md)では、最初に上限を越えたところで経路を切っている。
