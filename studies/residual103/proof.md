# The residue class of a start visiting a fixed target

[One-step error](README.md) · [Application to density](density.md) · [Finite checks](check_defect.py) · [日本語](../../ja/defect-lemma.md)

This is an unrefereed proof draft. Its external analytic input is [T. Tao, Proposition 7.3, equation (7.10)](https://arxiv.org/pdf/1909.03562#page=35) in [*Almost all orbits of the Collatz map attain almost bounded values*](https://doi.org/10.1017/fmp.2022.8). We explain the extra digit, the division sum and the transfer to starts below. Tao's main theorem alone does not give the assertion here.

## Proposition D

Let $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$. Suppose $|f|\le1$ on the positive integers and $f(x)=f(Tx)$ whenever $x\gt R$ for a fixed $R$. For example, the indicator $V_r(x)$ of visiting $r$ at time zero or later has this property with $R=\max(1,r)$, even when we stop at the first 1.

Fix $A\gt0$, $0\lt\eta\le1$ and a residue $d$ modulo 3. For sufficiently large $X$ (depending also on $R$) and any bounded $I=(a,b]$ with $a\ge X$ and length $W=b-a\gt0$,

$$
\left|\sum_{x\in I\cap\mathbb Z}f(x)
  \left(\mathbf{1}_{x\equiv d\pmod 3}-\tfrac13\right)\right|
  \ll_{A,\eta} W(\log X)^{-A}+X^\eta . \tag{D1}
$$

Write $B_r(I)=\sum_{x\in I\cap\mathbb Z} V_r(x)$ and $P_r(I)=B_r(I)/W$. Restrict $B_{r,2}$ to starts congruent to 2 modulo 3. Splitting by parity gives

$$
\begin{aligned}
D_r(I)&=P_r(I)-\tfrac12 P_r(I/2)-\tfrac12 P_r(3I/2)\\
&=\frac{B_{r,2}((3I+1)/2)-B_r(3I/2)/3}{W}.
\end{aligned}
$$

The half-unit endpoint shifts cost $O(1/W)$. For $W\ge X^\theta$, fixed $\theta\gt0$, take $\eta\lt\theta$ in (D1) to obtain

$$
D_r(I)\ll_{A,\theta}(\log X)^{-A}.\tag{D2}
$$

This applies to each fixed $r$, including 103. A term of size $X^{-0.006974}$ eventually falls below every such inverse logarithm. The estimate cannot identify a dominant frequency.

## 1. Mixing the extra ternary digit while keeping the division sum

Let the independent positive integers $a_i$ have probabilities $\Pr(a_i=t)=2^{-t}$. Put

$$
S_j=\sum_{i=1}^j a_i,\qquad F_j=\sum_{i=1}^j 3^{i-1}2^{-S_i}.
$$

Modulo powers of 3 use multiplicative inverses for the negative powers of 2. In real intervals use the ordinary rational numbers. Section 2 uses the division counts in **reverse** chronological order.

For $q=3^{n+1}$ define measures on $\mathbb Z/q\mathbb Z$ by

$$
\mu_s(z)=\Pr(S_n=s,F_n\equiv z\bmod q),\qquad
H\mu_s(z)=\tfrac13\sum_{d=0}^2\mu_s(z+d3^n).
$$

We claim, with the counting norm $\|\rho\|_1=\sum_z|\rho(z)|$,

$$
\sum_s\|(1-H)\mu_s\|_1\ll_A n^{-A}.\tag{1}
$$

The extra digit carries the initial residue. Keeping $s$ inside the estimate lets us use the correct image interval for each slope.

### 1.1. Fourier decay with a bounded weight

Write $e(t)=\exp(2\pi i t)$. For $3\nmid\xi$ and $|G|\le1$ we have, uniformly for every $B\gt0$,

$$
\left|\mathbb E\left[G(S_m)e\left(-\xi(F_m\bmod 3^{m+1})/3^{m+1}\right)\right]\right|
\ll_B m^{-B}.\tag{2}
$$

Use Tao's estimate with $M=m+1$ independent variables. Condition on the pair sums $b_j=a_{2j-1}+a_{2j}$ and write $L_j=b_1+\cdots+b_j$. A complete pair in $F_m$ contributes

$$
3^{2j-2}2^{-L_j}(2^{a_{2j}}+3).
$$

Splits of distinct pairs remain independent. For even $m$ the sum $S_m$ is fixed and the last variable is unused. For odd $m$ condition also on both entries of the last pair. This fixes $G(S_m)$ and the unpaired term in $F_m$ while leaving earlier splits unchanged.

When $b_j=3$ the two splits have equal probability. The modulus of the conditional factor is $|\cos(\pi\vartheta_j)|$ for

$$
\vartheta_j=\frac{\xi(3^{2j-2}2^{-L_j+1}\bmod 3^M)}{3^M}\pmod1 .
$$

Choose $\varepsilon\gt0$ sufficiently small for the requested $B$. For $\|\vartheta_j\|_{\mathbb R/\mathbb Z}\gt\varepsilon$ this modulus is at most $\exp(-\varepsilon^3)$. Bound all other factors by one. Let $Z_M$ count the pairs satisfying both tests among all complete pairs of length $M$, as in [Tao, `7.1](https://arxiv.org/pdf/1909.03562#page=34). We lose at most the last pair. Take the conditional absolute value and then average with the **original** law of the pair sums. Proposition 7.3 bounds the result by

$$
e^{\varepsilon^3}\mathbb E e^{-\varepsilon^3 Z_M}\ll_B M^{-B}.
$$

### 1.2. From individual frequencies to (1)

Fix $D\gt A+3$. Set $L=\lfloor\log_2 q-3D\log_2 n\rfloor$ and $K=\min\{j:S_j\ge L\}$. For large $n$ retain only

$$
K\le\lfloor0.95n\rfloor,\quad S_K\le L+D\log_2 n,\quad F_K\le n^D,\quad S_n\le3n.\tag{3}
$$

The discarded mass is $O_D(n^{1-D})$. The first and fourth failures have exponential tails since $\mathbb E a_i=2$, the moment generating function $e^t/(2-e^t)$ is finite near zero and $L/n\to\log_2 3\lt1.9$. Overshooting by more than $D\log_2 n$ requires a step that large. Finally $F_K\le F_n$ on $K\le n$, and $\mathbb E 2^{-a_i}=1/3$ gives $\mathbb E F_n=n/3$. Removing a mass changes the left side of (1) by at most twice that mass.

For each retained $k=K$, $l=S_K$, $s=S_n$, let $\rho_{k,l}$ be the subprobability law of $F_k\bmod q$ with just $K=k$, $S_k=l$, $F_k\le n^D$ imposed. These events concern the prefix alone. We have

$$
\|\rho_{k,l}\|_\infty\le2^{-l}\le2n^{3D}/q.\tag{4}
$$

Indeed $2^l F_k$ is a positive integer at most $2^l n^D\le qn^{-D}\lt q$, so its residue determines it exactly. For $k\ge2$,

$$
2^lF_k-3^{k-1}=2^{a_k}(2^{S_{k-1}}F_{k-1}).
$$

The factor in parentheses is odd. Recover $a_k$ by the valuation, continue backwards, and recover $a_1$ from $l$. Each word has mass $2^{-l}$.

Use an independent suffix to form

$$
\beta_{k,l,s}(z)=\Pr(S'_{n-k}=s-l,\ 3^k2^{-l}F'_{n-k}\equiv z\bmod q).
$$

The required measure for this triple is $\rho_{k,l}*\beta_{k,l,s}$. For $\widehat\nu(\xi)=\sum_z\nu(z)e(-\xi z/q)$ and $3\nmid\xi$, (2) gives $|\widehat\beta_{k,l,s}(\xi)|\ll_B n^{-B}$. The suffix has length $n-k\ge n/20$, its frequency is $\xi 2^{-l}$ modulo $3^{n-k+1}$ and $G(t)=\mathbf{1}_{t=s-l}$.

Only frequencies with $3\nmid\xi$ survive $1-H$. Cauchy–Schwarz, Parseval and (4) give

$$
\|(1-H)(\rho_{k,l}*\beta_{k,l,s})\|_1
\le\sqrt q\,\|\rho_{k,l}\|_2\sup_{3\nmid\xi}|\widehat\beta_{k,l,s}(\xi)|
\ll_B n^{3D/2-B}.
$$

Sum over $O(n^3)$ triples with $B\gt A+3D/2+4$ and restore the discarded mass to obtain (1).

## 2. Transfer to residue classes of starts

Set $n=\lfloor\eta\log_2 X/8\rfloor$. Write $x=2^c u$ with $u$ odd. Keep $c\le n$ and let $(a_n,\ldots,a_1)$ be the exponents of 2 divided out in the next $n$ odd-to-odd steps. For $s=S_n\le3n$ the final odd integer is

$$
y=3^n2^{-s-c}x+F_n.\tag{5}
$$

The $s+c\le4n$ shortcut steps stay at or above $X2^{-4n}\ge\sqrt X$. For large $X$ we therefore have $f(x)=f(y)$.

### 2.1. Discarded words

There are $O(W2^{-n}+1)$ starts with $c\gt n$. At fixed $c$, each word specifies exactly one odd class of $u$ modulo $2^{s+1}$ by the condition

$$
3^n u+2^s F_n\equiv2^s\pmod{2^{s+1}}.
$$

This enforces the valuations at all intermediate steps. For $n\gt1$ reduce the equation modulo $2^{a_n+1}$ to obtain $3^{n-1}(3u+1)+3^{n-2}2^{a_n}\equiv0$. Thus $\nu_2(3u+1)=a_n$. Remove the first step and repeat. The case $n=1$ follows directly.

Each word accounts for $W2^{-s-c-1}+O(1)$ starts. The number with $s\le3n$ is $\binom{3n}{n}\le2^{3n}$ when counting words. Subtract their counts from the entire class at $c$ to bound the number of excluded starts by

$$
O(W2^{-c}\Pr(S_n\gt3n)+2^{3n})=O(W2^{-c}e^{-\gamma n}+2^{3n})
$$

for some $\gamma\gt0$. The probability here sums word weights. No independence of the steps of a uniformly chosen integer in $I$ is assumed. For counting words alone one may continue the odd map at 1 by sending 1 to itself.

### 2.2. Keep the residue shift and remove only the real translation

For fixed word, $c$ and starting residue $d$, the images are exactly the odd $y$ satisfying

$$
y\in 3^n2^{-s-c}I+F_n,\qquad
y\equiv F_n+3^n2^{-s-c}d\pmod{3^{n+1}}.\tag{6}
$$

The congruence modulo $3^n$ makes $u=2^s(y-F_n)/3^n$ integral and its numerator is odd. The previous valuation argument applies. The extra digit enforces $2^cu\equiv d\bmod3$ and the interval places the start in $I$.

Since $F_n\le(3/2)^n-1$, removing the translation in the real interval changes at most two points of each progression of spacing $2q$. Keep $F_n$ in the congruence. Put

$$
C_{c,s}(z)=\sum_{\substack{y\in 3^n2^{-s-c}I\cap\mathbb Z\\y\text{ odd},\ y\equiv z\pmod q}}f(y),
\qquad |C_{c,s}(z)|\le1+W2^{-s-c}/6 .
$$

The three $t_d=3^n2^{-s-c}d\bmod q$ permute $0,3^n,2\cdot3^n$. Each word with sum $s$ has probability $2^{-s}$. At fixed $c$ the retained contribution to (D1) is

$$
\sum_{s\le3n}2^s\sum_{z\bmod q} C_{c,s}(z)\bigl[(1-H)\mu_s\bigr]\,(z-t_d)+O(2^{3n}).
$$

By (1) its absolute value is $\ll_A(2^{3n}+W2^{-c})n^{-A}+2^{3n}$. Sum over $c=0,\ldots,n$ and include the excluded starts. The total is

$$
\ll_A W(n^{-A}+2^{-n}+e^{-\gamma n})+(n+1)2^{3n}+1.
$$

Substitution of $n$ proves (D1). The reasoning does not require all orbits to reach 1.

## 3. An alternative identity for the extra digit

Related joint estimates appear in [Retaining the division sum in Syracuse fine-scale mixing](https://rstation.ai/problems/collatz/papers/5/v2) and [Natural-density almost boundedness of Collatz orbits via the renewal theorem](https://rstation.ai/problems/collatz/papers/6/v2). The argument above uses neither as an assumption.

Modulo $3^{n+1}$ let $\nu_s$ be the subprobability distribution of $F_{n+1}$ with $S_{n+1}=s$. Set $\widetilde\nu_s(z)=\nu_s(z+3^n2^{-s})$, with impossible slices zero. The last increment in $F_{n+1}$ gives

$$
\widetilde\nu_s=\sum_{b\ge1}2^{-b}\mu_{s-b},\qquad
\mu_s=2\widetilde\nu_{s+1}-\widetilde\nu_s.
$$

Translations commute with $H$, so $\sum_s\|(1-H)\mu_s\|_1\le3\sum_s\|(1-H)\nu_s\|_1$.

## 4. Finite checks

For $n=1,\ldots,5$ [check_defect.py](check_defect.py) enumerates the words with $s\le3n$. It verifies (6) in both directions, the translation bound, the signed sum and the extra-digit identity. In $(2^{4n+9}+113,2^{4n+9}+11291]$ the retained starts number 7,336, 8,712, 9,539, 10,020 and 10,304. These tests check finite identities only.
