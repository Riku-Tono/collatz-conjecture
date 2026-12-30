# B001–B004 の状態語と特徴変化の独立検算

公開された状態辞書と50組の状態語から、遷移の分岐と9特徴の変化を再集計する。整数から元の軌道や標本を生成する処理は含まない。公開元の表は変更しない。

## 実行方法

[data](../studies/state-audit/data/) に4表を同梱した。状態語の表は分類名「複数同時に違う」を36行で `multiple_differences` と英訳した。[原表](local_state_words_by_pair.csv)もここに保存した。ルートの `reproduce.py` は英訳部分を元の表記に戻してからハッシュを確認する。下記は各ファイルの GitHub 固定リンクで、[8研究の出典表](../studies/connections/inputs/provenance.csv)の SHA-256 とも照合できる。

1. [local_state_dictionary.csv](https://github.com/Riku-Tono/collatz-conditioned-state-audit/blob/9050cc56f97210a7f8b9716392df8cbfde245f88/source/local_state_dictionary.csv)
2. [local_state_words_by_pair.csv](https://github.com/Riku-Tono/collatz-conditioned-state-audit/blob/9050cc56f97210a7f8b9716392df8cbfde245f88/source/local_state_words_by_pair.csv)
3. [cross_basin_feature_change_flags.csv](https://github.com/Riku-Tono/collatz-co-change-bundles/blob/42c8f58046f3adcd27f2c37d482e6c8853fa7326/data/cross_basin_feature_change_flags.csv)
4. [minus4_to_minus3_transition_table.csv](https://github.com/Riku-Tono/collatz-conditioned-state-audit/blob/875df7e882198b0fb0c3b904e21d6dedeed7ae4f/position-audit/minus4_to_minus3_transition_table.csv)

Python 3.9 以降の標準ライブラリのみを使う。[計算用フォルダー](../studies/state-audit/)で次のように実行する。引数は CSV を置いたフォルダーで、省略時は現在のフォルダーを読む。

```sh
python check_states.py ./data
```

入力ごとの SHA-256、集計値、異なるフラグを画面に表示する。ネットワークに接続せず、ファイルを書き換えない。公表値と異なるフラグは検算結果として列挙する。キーの重複や表間の件数不一致などはエラーで停止する。

## 観測単位と分岐

位置 −5 から 0 までの各状態語について、隣接する位置を1回ずつ数える。50組のうち −4 で両側が異なるのは36組。同一は14組。左右合わせて500枠あるが、−5→−4 の80枠には欠損記号 S000 がある。これを除いた420遷移で、出発状態は30種、出発と到着の組は37種。miss 軌道 ID は50種類、control は4種類で各26、8、4、12回使われている。100側を独立した100軌道とは扱えない。

| 集計キー | 到着先が1種類の群 / 全群 | 観測1件の群 |
|---|---:|---:|
| 出発状態 x | 24/30 | 8 |
| x と出発位置 p | 24/30 | 8 |
| x、p、side | 31/38 | 8 |
| x、p、side、終端語 | 56/56 | 10 |
| x と終端語 | 43/43 | 10 |

`unique` は到着先が1種類の群数、`dominant>=95%` は最多の到着先が95%以上を占める群数。今回は両者が一致する。分母は観測件数ではなく各集計キーの種類数である。

終端語は −3、−2、−1、0 の状態列で、両側とも全組で一致した。4種類の列を直接キーに使う。−4→−3 以降は目的の到着先が終端語に含まれる。−5→−4 の有効20観測は出発状態だけで9群とも到着先が一意だった。このため56/56や43/43は事後分類の結果であり、未来を見ない予測能力は未評価である。

## −4→−3 の特徴フラグ

表3と4は basin、出発状態、到着状態で照合した。22行で重みが一致し、対応する100観測の出発・到着別の合計も表2の再計数と一致した。表2からの合計照合では basin をまとめている。表1の9列について2状態の値が異なるときだけ1として再計算すると、表3の198フラグ中5個が異なった。

| B001 の矢印 | 遷移 | 観測数 | 公表値1に対して再計算値0の列 |
|---|---|---:|---|
| A001 | S017→S012 | 40 | front、chain_status |
| A004 | S021→S012 | 2 | chain_status |
| A005 | S023→S012 | 2 | chain_status |
| A006 | S020→S012 | 1 | chain_status |

この4行の重みは計45。再計算した変化の組合せは表4と全22行で一致した。全9特徴が変わるものは9行18観測、chain_status 以外が変わるものは9行18観測、6特徴は3行52観測、3特徴は1行12観測。特徴の一部は同じ数値から算出されており、独立な証拠として足し合わせられない。

## 確認範囲

統合版では公開CSV原本4表を用いて検算する。[差分の5項目](../studies/state-audit/flag-review.csv)は[単位ブロックの検証で得た別表](../studies/unit-runs/results/state_review.csv)でも確認できる。
