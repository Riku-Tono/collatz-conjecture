# Unit runs at a fixed Collatz boundary

Version 1.0.0 · Follow-up draft

[日本語の図解](Unit-runs-ja.pdf) · [English illustrated summary](Unit-runs-en.pdf) · [Complete mathematical note](Research-note.md) · [Source revisions](inputs/repositories.csv)

## 日本語の案内

調べるのは、初めて 1 になるまでの残りの割り算の回数 R が、64-95 から 32-63 へ移る時点です。そこで終わる長さ 1 の連続回数を L とします。A 型は L が 3 以上。最初の偶数処理も 1 ブロックに数えます。

- **整数の式から分かること**　着地点 y に対する最大連続回数は、y+1 を 3 で割れる回数に 1 を足した値です。103 を通る場合に許される A 型の遷移は、175 まで条件を緩めても同じ 2 本です。その直後の 263 を通る条件では 4 本に増えます。[局所の逆像表](results/local_inverse.csv)
- **103 を通る場合の極限**　5 回以上連続する初期値は 63 の 2 倍系列と 62、190 だけです。N 以下では N が 190 以上のとき floor(log2(N/63))+3 個。一方、47 を通る初期値の数は少なくとも N のある正のべきの速さで増えるので、103 経由の A 型に占める 5 回以上の割合はゼロに近づきます。自己完結した証明と、既存の定理を使う強い評価を [英文原稿第 4 節](Research-note.md) に収録しました。
- **計算機による有限全列挙**　経由条件を外すと、この境界での最大連続回数は 16 回。初期値 710491111422 が唯一の例です。初めの偶数処理を除く定義では最大 15 回です。これは任意の位置での連続回数に対する上限ではありません。[全列挙結果](results/census.csv)・[経路と長さ](results/witnesses.csv)
- **標本での観測**　既知群と比較群の A 型率差は、経由する点を 91、103、175 と変えると -2.69、+1.44、+4.64 ポイントと変わります。丸め前の値は [条件別集計](results/gates.csv) にあります。1,000 万までの [範囲別集計](results/scale.csv) では A 型に占める 2 本の割合が 89.81%、103 経由の通過に占める A 型の割合は 85.41%。これらの割合の極限は未確定です。
- **元資料への接続**　⑥の抽出イベントと⑧の通過を初期値・位置で突合。A 型がある 55 軌道のうち、4 件が抽出イベントより前、51 件が後で、同じ時点はありません。[275 件の明細](results/shape_pass_275.csv)・[集計表](results/shape_pass_summary.csv)。③と④は 198 項目中 5 項目の差を [別表](results/state_review.csv) に残しています。対象は 4 行で、同じ行の観測数を二重に足さないでください。

本資料は有限の逆像、条件付きの命題、数値観測を区別しています。コラッツ予想そのものの証明や、新規性の確定を主張しません。著者名、ライセンス、DOI は未設定です。

## Reproduction / 検算

Extract the whole archive and run these commands from the folder containing this file. Python 3.13.17 on Windows was used for the checks. Only the standard library is required. All checks run offline.

```console
python verify.py
python verify.py --full
```

The first command checks SHA-256 for the listed files, the 593 benchmark intervals, the 538 pass records, the local inverse lists, the witness trajectories, the conditioning comparison and the supporting 03/04/06 cross-checks. It recomputes eight result tables and uses the stored full census to pick the extremal witness. It does not certify maximality independently of that census.

The second command adds both exhaustive inverse enumerations at depth 63 and the forward scan from 3 through 10,000,000. It compares all 11 reference CSVs byte for byte. The two inverse algorithms track each valuation's count, minimum and sum together with residue counts. A full check takes longer than the first command. Each uses a temporary output directory. No existing reference data are overwritten.

ZIP を展開し、最初のコマンドで軽量検算、2 番目で全列挙を含む検算を実行できます。最大値を確認するには 2 番目を使います。初期値 1,000 万までの検算と、初期値に上限を設けない残り 63 回の逆像列挙は別々の処理です。

### Data and algorithms

- [verify.py](verify.py) builds each small trajectory one shortcut step at a time. It compares the original-start classes by integer and event index. The prefix of each trajectory is counted only until the first 1. The [crossing table](results/crossings.csv) and [run counts through 103](results/runs_via_103.csv) use one row per start and one count per crossing, respectively.
- [census.py](census.py) reverses the map by whole blocks and again by individual shortcut steps. Run `python census.py` for this portion alone. Each positive budget removes the return through 1.
- [scale.py](scale.py) memoizes odd tails in increasing order of starting integer. It uses the modulo-16 test of Proposition 1 and never propagates the special initial-even case. [The million-start edge list](results/edges_1M.csv) counts starts by integer edge. For the larger ten-million scan only summary counts are stored.
- [context.py](context.py) joins 06 to the 08 crossing definition and checks both sides of the 03 pair words. Inputs are projections of pinned public CSVs from the earlier eight-study cross-check. The first two digits of each input name give the source ID in [repositories.csv](inputs/repositories.csv). Study 08 uses the 2026-06-27 ZIP member postpass_step1_first_pass_classes.csv. The manuscript identifies related sources and earlier results.
- [reference_sha256.csv](inputs/reference_sha256.csv) lists the seven baseline output hashes of the earlier RT550 replication package, which was replayed separately. Those files and its scripts are not dependencies of this follow-up. The substantive comparisons use the transcribed public benchmark and computed trajectories.

No author, DOI or distribution license is assigned to this follow-up draft. The upstream studies and benchmark keep their own attribution and terms.
