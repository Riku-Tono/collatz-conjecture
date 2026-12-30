# 固定標的の訪問者を法3で分けたときの誤差

[合同残差の概要](residual103.md) · [自然密度への応用](density.md) · [English](../studies/residual103/proof.md)

以下は未査読の証明稿。使う外部の解析的評価は [T. Tao, *Almost all orbits of the Collatz map attain almost bounded values*, Forum of Mathematics, Pi (2022), Proposition 7.3, 式 (7.10)](https://doi.org/10.1017/fmp.2022.8) である。[著者版の第7節](https://arxiv.org/pdf/1909.03562#page=33) でも確認できる。総除算数を保持する拡張と固定標的への適用は以下で説明する。Tao の定理の結論として直接引用するものではない。

## 命題D（合同残差）

短縮写像 $T$ は偶数を $x/2$、奇数を $(3x+1)/2$ へ移す。$f:\mathbb N_{\gt 0}\to\mathbb C$ は $|f|\le1$ を満たし、ある固定した $R$ より大きいすべての $x$ について $f(x)=f(Tx)$ が成り立つとする。たとえば、固定した標的 $r$ を後で訪れるか、すでにその値にいるときに1をとる指示関数 $f_r$ でよい。初めて1に着いた時点で軌道を止める場合も $R\ge\max(1,r)$ とすればよい。

任意の $A\gt 0$、$0\lt \eta\le1$、$d\in\mathbb Z/3\mathbb Z$、実数 $X$ が十分大きく $I=(a,b]$ が $a\ge X$ を満たす有限区間なら、$W=b-a$ として

$$
\left|\sum_{x\in I\cap\mathbb Z} f(x)
    \left(\mathbf{1}_{x\equiv d\pmod 3}-\tfrac13\right)\right|
\ll_{A,\eta} W(\log X)^{-A}+X^\eta . \tag{D1}
$$

$X$ の下限は $R$ にも依存してよい。正の固定べき以上の幅であれば、$\eta$ をそのべき指数より小さくとって右辺の第2項を吸収できる。

$B_r(I)=\sum_{x\in I\cap\mathbb Z} f_r(x)$、$P_r(I)=B_r(I)/W$ とし、法3で2の入力のみに制限した個数を $B_{r,2}$ とする。偶奇で分けた恒等式から

$$
\begin{aligned}
D_r(I)&=P_r(I)-\tfrac12P_r(I/2)-\tfrac12P_r(3I/2)\\
&=\frac{B_{r,2}((3I+1)/2)-\tfrac13 B_r(3I/2)}{W}.
\end{aligned}
$$

右辺の2つの区間は端点が $1/2$ だけずれる。従って、$W\ge X^\theta$ で固定した $\theta\gt 0$ に対し

$$
D_r(I)\ll_{A,\theta}(\log X)^{-A} \qquad (A\gt 0). \tag{D2}
$$

これは $r=103$ を含む各固定標的の主張である。標的平均をとらない。この評価から直ちに53周辺の極が最大の減衰モードだとはいえない。例えば $X^{-0.006974}$ は、すべての固定 $A$ について $(\log X)^{-A}$ よりも最終的に小さくなる。

## 1. 総除算数を残した最上位桁の平滑化

独立な正整数 $a_i$ を $\Pr(a_i=t)=2^{-t}$ でとり、

$$
 S_j=\sum_{i=1}^j a_i,\qquad
 F_j=\sum_{i=1}^j 3^{i-1}2^{-S_i}
$$

とする。$F_j$ を法 $3^\ell$ で扱うときは、2の負べきに乗法逆元を使う。実数として扱う場合と区別する。Syracuse写像の除算数は後で**逆順**にこの式へ入れる。

$q=3^{n+1}$、$z\in\mathbb Z/q\mathbb Z$ に対し

$$
\mu_s(z)=\Pr(S_n=s,\ F_n\equiv z\bmod q),\qquad
(H\mu_s)(z)=\tfrac13\sum_{d=0}^2\mu_s(z+d3^n).
$$

必要なのは次の評価である。$\|\rho\|_1=\sum_z|\rho(z)|$ とする。

$$
\sum_s\|(1-H)\mu_s\|_1\ll_A n^{-A}\quad\text{（任意の }A\gt 0\text{）}. \tag{1}
$$

ここでは $n$ 個の除算数を使って法 $3^{n+1}$ の上位1桁を調べる。法 $3^n$ の分布だけでは、最初の入力がどの剰余類にいたかを追えない。また $s$ で決まる到着区間が異なるので、$s$ を足し合わせてから絶対値をとった評価でも足りない。

### 1.1. 重み付きフーリエ減衰

任意の $m\ge1$、$3\nmid \xi$、$|G|\le1$ について、$e(t)=\exp(2\pi i t)$ と書くと

$$
\left|\mathbb E\left[G(S_m)
 e\left(-\xi (F_m\bmod 3^{m+1})/3^{m+1}\right)\right]\right|
\ll_B m^{-B}\qquad(B\gt 0). \tag{2}
$$

**証明。** Tao の Proposition 7.3 を長さ $M=m+1$、法 $3^M$、周波数 $\xi$ に適用する。独立な $a_1,\ldots,a_M$ を用意し、完全なペアの和 $b_j=a_{2j-1}+a_{2j}$、累積和 $L_j=b_1+\cdots+b_j$ とする。$F_m$ に両項とも含まれるペア $j\le\lfloor m/2\rfloor$ の寄与は

$$
3^{2j-2}2^{-L_j}(2^{a_{2j}}+3).
$$

全ペアの和を固定すると各ペア内の分割は独立である。$m$ が偶数なら $S_m$ は固定済みで、$a_M$ は使わない。$m$ が奇数なら $a_m$ と $a_M$ も個別に固定する。これで $G(S_m)$ と余った1項の位相が固定され、前の完全なペアの条件付き分布に影響しない。

ペア和が3の場合は $(1,2),(2,1)$ の2通りが等確率なので、対応する条件付き特性関数の絶対値は

$$
\left|\cos(\pi\vartheta_j)\right|,\qquad
\vartheta_j=
\frac{\xi\,(3^{2j-2}2^{-L_j+1}\bmod 3^M)}{3^M}
\pmod 1 .
$$

必要な減衰次数 $B$ に応じて十分小さい $\varepsilon\gt 0$ をとる。$\|\vartheta_j\|_{\mathbb R/\mathbb Z}\gt \varepsilon$ ならこれは高々 $\exp(-\varepsilon^3)$。他のペアには自明な上界1を用いる。長さ $M$ の全ペアのうち、$b_j=3$ かつこの不等式を満たす個数を $Z_M$ とする。これは Tao の式 (7.7)〜(7.10) で数えるものと同じである。今回使えないのは高々最後の1ペアなので、(2) の左辺は

$$
\le e^{\varepsilon^3}\,\mathbb E\exp(-\varepsilon^3 Z_M)
\ll_B M^{-B}
$$

となる。最後の評価にのみ [Tao, Proposition 7.3](https://arxiv.org/pdf/1909.03562#page=35) を用いた。ペア和の分布を条件付きの別の分布に置き換えておらず、固定した後で絶対値をとり、最後に元の分布で平均している点が重要である。

### 1.2. 高周波ごとの上界から全変動の上界へ

大きい固定定数 $D\gt A+3$ をとる。以下は十分大きい $n$ で考える。

$$
L=\lfloor\log_2 q-3D\log_2 n\rfloor,\qquad
K=\min\{j:S_j\ge L\}.
$$

次を満たす部分に限ってよい。

$$
K\le\lfloor0.95n\rfloor,\qquad S_K\le L+D\log_2 n,\qquad
F_K\le n^D,\qquad S_n\le3n. \tag{3}
$$

除く質量は $O_D(n^{1-D})$ 以下である。第1、第4の失敗確率は $\mathbb E a_i=2$ と指数モーメントの存在から指数的に小さい。実際 $\mathbb E e^{t a_i}=e^t/(2-e^t)$ が $t=0$ の近傍で有限で、$L/n\to\log_2 3\lt 1.9$ である。第2の失敗には $i\le n$ のどこかで $a_i\gt D\log_2 n$ が必要。第3には、実数で $F_K\le F_n$ および $\mathbb E2^{-a_i}=1/3$ から従う $\mathbb E F_n=n/3$ を使う。取り除いた質量が (1) の左辺に与える影響は、その2倍以内である。

固定した $k=K,\ l=S_K,\ s=S_n$ ごとに、接頭部分 $F_k\bmod q$ の劣確率分布を $\rho_{k,l}$ とする。ここでは $K=k,\ S_k=l,\ F_k\le n^D$ だけを課す。これらの条件は先頭 $k$ 個だけで判定できる。各点の質量には次の上界がある。

$$
\|\rho_{k,l}\|_\infty\le 2^{-l}\le 2 n^{3D}/q. \tag{4}
$$

理由は、$2^lF_k$ が $0\lt 2^lF_k\le 2^l n^D\le q n^{-D}\lt q$ を満たす整数なので、その剰余から値そのものが復元できるからである。$k\ge2$ なら

$$
2^lF_k-3^{k-1}=2^{a_k}\left(2^{S_{k-1}}F_{k-1}\right)
$$

で括弧内は奇数であり、左辺の2進付値で $a_k$ がわかる。順に戻せば最後の $a_1$ も総和 $l$ で決まる。各語の確率は $2^{-l}$ なので (4) が従う。

独立な残りの $n-k$ 個から作る $F'_{n-k},S'_{n-k}$ について

$$
\beta_{k,l,s}(z)=\Pr(S'_{n-k}=s-l,\ 3^k2^{-l}F'_{n-k}\equiv z\bmod q)
$$

とおく。求める部分分布は $\rho_{k,l}*\beta_{k,l,s}$ である。フーリエ変換を $\widehat\nu(\xi)=\sum_z\nu(z)e(-\xi z/q)$ とすると、$3\nmid\xi$ のとき

$$
\left|\widehat\beta_{k,l,s}(\xi)\right|\ll_B n^{-B}
$$

となる。実際、周波数は法 $3^{n-k+1}$ で $\xi 2^{-l}$ に変わり、依然として3の倍数でない。$n-k\ge n/20$ であり、(2) に $G(t)=\mathbf{1}_{t=s-l}$ を使えばよい。

$1-H$ は $3\nmid\xi$ の周波数のみを残す。Cauchy–Schwarz と Parseval の等式、および $\|\rho_{k,l}\|_1\le1$ により

$$
\begin{aligned}
\|(1-H)(\rho_{k,l}*\beta_{k,l,s})\|_1
&\le \sqrt q\ \|\rho_{k,l}\|_2
 \sup_{3\nmid\xi}|\widehat\beta_{k,l,s}(\xi)|\\
&\ll_B n^{3D/2-B}.
\end{aligned}
$$

有効な $(k,l,s)$ は $O(n^3)$ 通り。$B\gt A+3D/2+4$ をとって足し合わせ、(3) で除いた質量も加えれば (1) が従う。

## 2. 平滑化を初期値の合同類に移す

$n=\lfloor\eta\log_2 X/8\rfloor$ とする。$x\in I\cap\mathbb Z$ を $x=2^c u$、$u$ 奇数と分け、まず $c\le n$ に限る。奇数 $u$ から次の奇数へ進む Syracuse 写像 $v\mapsto(3v+1)/2^{\nu_2(3v+1)}$ の最初の $n$ 回の除算数を順に $(a_n,\ldots,a_1)$ とする。$s=S_n\le3n$ の語を考えると、到着した奇数は

$$
y=3^n2^{-s-c}x+F_n . \tag{5}
$$

進む短縮写像の手数は $s+c\le4n$ なので途中のすべての値は $X2^{-4n}\ge\sqrt X$ 以上である。$X$ を十分大きくとれば $f(x)=f(y)$ が確実に成り立つ。

### 2.1. 切り落とした語

$c\gt n$ の整数は $O(W2^{-n}+1)$ 個。固定した $c\le n$ で、一つの語 $(a_n,\ldots,a_1)$ は $u$ のただ1つの奇数剰余類 $\bmod\,2^{s+1}$ を指定する。実際、$y$ が奇数となるための式

$$
3^n u+2^s F_n\equiv 2^s \pmod{2^{s+1}}
$$

が1つの類を指定する。この合同式は各段の除算数が指定と一致することも保証する。最初の除算前の式 $3u+1$ の付値は、$n=1$ なら上の式から、$n\gt 1$ なら
$3^{n-1}(3u+1)+3^{n-2}2^{a_n}+\cdots\equiv0\bmod 2^{a_n+1}$
から $a_n$ とわかる。先頭の1回を取り除いて繰り返せばよい。

したがって各語に対応する $x$ は $W2^{-s-c-1}+O(1)$ 個である。$s\le3n$ の語数は $\sum_{s\le3n}\binom{s-1}{n-1}=\binom{3n}{n}\le2^{3n}$。$c$ 固定の全件から有効な語を差し引くと、$s\gt 3n$ の件数は

$$
O\!\left(W2^{-c}\Pr(S_n\gt 3n)+2^{3n}\right)
= O\!\left(W2^{-c} e^{-\gamma n}+2^{3n}\right)
$$

となる。$\gamma\gt 0$ は絶対定数。ここでの確率は語の個数をまとめるための表現で、有限区間の軌道が厳密に独立同分布だという仮定は使わない。軌道を1で止める場合にも、数え上げ用の除算数だけは $1\mapsto1$ として定義を延長してよい。

### 2.2. 区間と合同類の同時処理

固定した語、$c$、$d$ に対応する到着値は正確に次の奇数 $y$ である。

$$
y\in 3^n 2^{-s-c}I+F_n,\qquad
y\equiv F_n+3^n2^{-s-c}d \pmod{q},\qquad q=3^{n+1}. \tag{6}
$$

実際、法 $3^n$ で $y\equiv F_n$ なら $u=2^s(y-F_n)/3^n$ は整数。分子は奇数であり、$y$ が奇数のとき前節の付値の条件を満たす。区間条件で $2^c u\in I$ が保証される。もう1桁の合同条件は $2^c u\equiv d\bmod 3$ と同値である。これで逆向きの対応も示せた。

$F_n\le\sum_{i=1}^n3^{i-1}2^{-i}=(3/2)^n-1$ なので、(6) の**実区間だけ**から平行移動 $F_n$ を取り除いても、間隔 $2q$ の等差数列に対する変化は語ごとに高々2個である。合同条件の $F_n$ は保持する。そこで

$$
C_{c,s}(z)=\sum_{\substack{y\in 3^n 2^{-s-c}I\cap\mathbb Z\\
 y\ {\rm odd},\ y\equiv z\pmod q}} f(y),
\qquad |C_{c,s}(z)|\le 1+W2^{-s-c}/6
$$

とおく。$t_d=3^n2^{-s-c}d\bmod q$ とすると $t_0,t_1,t_2$ は $0,3^n,2\cdot3^n$ の並べ替えである。同じ総和 $s$ の語はすべて確率 $2^{-s}$ なので、固定 $c$ で有効な語から (D1) の符号付き和へ寄与する量は

$$
\sum_{s\le3n} 2^s\sum_{z\bmod q}
 C_{c,s}(z)\,\bigl[(1-H)\mu_s\bigr]\,(z-t_d)+O(2^{3n}).
$$

従って絶対値は (1) により

$$
\ll_A (2^{3n}+W2^{-c})n^{-A}+2^{3n}.
$$

$0\le c\le n$ について和をとり、切り落とした語の評価も加えると

$$
\ll_A W(n^{-A}+2^{-n}+e^{-\gamma n})+(n+1)2^{3n}+1.
$$

$n=\lfloor\eta\log_2 X/8\rfloor$ を代入すれば (D1) が従う。以上の議論は、標的への到達が保証された軌道だけに限る必要がない。

## 3. もう1桁の精度を得る別の恒等式

総和同時混合の類似の議論は [Retaining the division sum in Syracuse fine-scale mixing](https://rstation.ai/problems/collatz/papers/5/v2) や [Natural-density almost boundedness of Collatz orbits via the renewal theorem](https://rstation.ai/problems/collatz/papers/6/v2) にもある。これらの資料は上の証明の前提にしていない。法 $3^m$ で $m$ 個の除算数と総和を同時に扱う結果があれば、次の恒等式でも必要な1桁が得られる。

法 $3^{n+1}$ で $\nu_s$ を $(S_{n+1}=s,F_{n+1})$ の劣確率分布とし、$\widetilde\nu_s(z)=\nu_s(z+3^n2^{-s})$ とする。添字が不可能なときの分布は0とする。$F_{n+1}=F_n+3^n2^{-S_{n+1}}$ より

$$
\widetilde\nu_s=\sum_{b\ge1}2^{-b}\mu_{s-b},
\qquad \mu_s=2\widetilde\nu_{s+1}-\widetilde\nu_s.
$$

平行移動と $H$ は可換である。従って $\sum_s\|(1-H)\mu_s\|_1\le 3\sum_s\|(1-H)\nu_s\|_1$。総和を保持していれば、1項少ない逆像の式へも同じ減衰次数で移せる。

## 4. 有限の恒等式の確認

[check_defect.py](../studies/residual103/check_defect.py) は Python 3.10 以降の標準ライブラリで動く。$n=1,\ldots,5$ で $s\le3n$ の語を全列挙し、(6) の逆算、平行移動による格子点変化数、$1-H$ で表した符号付き和、および第3節の分布の恒等式を整数演算で確認する。前向きな軌道計算と比較する区間は $(2^{4n+9}+113,\ 2^{4n+9}+11291]$。対象になる初期値の件数は順に7,336、8,712、9,539、10,020、10,304であった。この検算で漸近評価やその定数を判定することはできない。
