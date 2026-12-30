# What cancels along one chain of doubles?

[日本語](../../ja/pairing53.md) · [Complex projection](../projection53/README.md) · [Integer checks](check.py) · [Bounds for 332 targets](interior.csv)

For the target 103, the odd predecessor 41 gives the largest single correction from the $+1$ in $3n+1$. Its magnitude exceeds 0.313. At $X=2^{23}$, combining it with the corresponding terms from the residue sum leaves less than $3.536\times10^{-7}$. The cancellation follows from a geometric series. Summing over **all** odd predecessors introduces additional terms, so the local calculation alone cannot settle the limit.

## The identity

Let $T$ halve an even input and send an odd input $p$ to $(3p+1)/2$. Fix an odd $r\gt 2$ whose orbit reaches 1. A visit includes the starting point and stops at the first 1. Write $A_r$ for the positive integers whose orbits visit $r$, and $P_r$ for the odd members other than $r$. This definition does not require every orbit to reach 1.

Use the [characteristic root](../projection53/README.md) $z\simeq0.99302589338+480.49477314575\,i$. Put

$$
\rho=\Re z,\qquad w(t)=t^{-z},\qquad a=2^{-z},\qquad b=(3/2)^z/3,
\qquad a+b=1,\qquad d=a\log 2-b\log(3/2).
$$

For even $X\ge r$ let $Y=3X/2$. Restrict the following sums over $m$ to $A_r$. The three contributions to the projection $C=R+D+H$ are

$$
\begin{aligned}
dR &=w(r),\\
dD &=3b\sum_{\substack{m\le Y\\m\equiv2\pmod{3}}} w(m)-b\sum_{m\le Y}w(m),\\
dH &=3b\sum_{\substack{m\le Y\\m\equiv2\pmod{3}}}\big[w(m-\tfrac12)-w(m)\big].
\end{aligned}
$$

For any odd $p\in A_r$ with $p\le Y$, let $q_p$ be the first member of $p,2p,4p,\ldots$ above $Y$. Now take $p\in P_r$ with $p\le X$ and put $m=T(p)$. Pair the positive term of $dD$ at $m$ with every negative term whose odd part is $p$. Write the result as $dD[p]$, and the correction at $m$ as $dH[p]$. Then

$$
\begin{aligned}
dD[p]&=w(p+\tfrac13)-w(p)+w(q_p),\\
dH[p]&=w(p)-w(p+\tfrac13),\\
d(D[p]+H[p])&=w(q_p).
\end{aligned}
$$

**Proof.** The inverse $p=(2m-1)/3$ pairs the indicated positive terms bijectively with $P_r\cap[1,X]$. The endpoint uses even $X$. The target itself has no return, and neither 1 nor 2 visits $r$. Since $m=\tfrac32(p+\tfrac13)$, multiplying $w(m)$ and $w(m-1/2)$ by $3b$ gives $w(p+1/3)$ and $w(p)$. A start at $2^jp$ has the same visit status as $p$ because $r$ is odd. With $2^Jp\le Y\lt q_p=2^{J+1}p$, the subtracted sum is

$$
b\sum_{j=0}^J w(2^jp)=(1-a)\sum_{j=0}^J a^jw(p)=w(p)-w(q_p).
$$

The argument works for any such root with $\rho\gt 0$ and $d\ne0$. Even without the root condition the shifted weight cancels, but the last line becomes $[(1-a-b)w(p)+bw(q_p)]/(1-a)$. For fixed $p$ this tends to zero exactly when $a+b=1$.

**Two endpoints.** For $p=r$, adding $dR$ to its negative terms leaves $w(q_r)$. For odd $X\lt p\le Y$ in $A_r$ only the negative terms occur. Thus

$$
dC=\sum_{\substack{p\in A_r,\ p\,\mathrm{odd}\\p\le Y}}w(q_p)
-\sum_{\substack{p\in A_r,\ p\,\mathrm{odd}\\X\lt p\le Y}}w(p).
$$

Indeed $p\mapsto q_p/2$ lists the visits in $(Y/2,Y]$ exactly once. Splitting off the even visits in $(X,Y]$ recovers $dC=a\sum_{X/2\lt m\le X}w(m)-b\sum_{X\lt m\le Y}w(m)$. The number of chains can grow with $X$. The elementary absolute bound on the first sum is $O(X^{1-\rho})$.

## From a single correction to a limit

Write $h_p=H[p]$. Since $|w'(t)|=|z|t^{-1-\rho}$, we have $|h_p|\le |z|p^{-1-\rho}/(3|d|)$. Thus the series $H_\infty=\sum_{p\in P_r}h_p$ converges absolutely. Integrate over $[p-2,p]$ to bound the sum of $|h_p|$ over odd $p\gt M$ by

$$
\tau(M)=\frac{|z|}{6\rho|d|}(M-1)^{-\rho}
\qquad(M\ge2\ \mathrm{even}).
$$

Let $D_{\le M}(X)$ sum $D[p]$ over $p\in P_r$ up to $M\le X$, keeping each chain up to $Y$. Then

$$
|D_{\le M}(X)+H_\infty|\le \frac{M}{2|d|}Y^{-\rho}+\tau(M).
$$

Both terms vanish if $M\to\infty$ with $M=o(Y^\rho)$. For the full sum put $S=D+H=C-R$ and $\eta=|S|/(|D|+|H|)$. Whenever $H_\infty\ne0$,

$$
\frac{|S|}{|S|+2|H|}\le\eta\le\frac{|S|}{|H|}
\quad\Longrightarrow\quad
\boxed{\eta(X)\to0\ \Longleftrightarrow\ C(X)\to R}.
$$

Here $|H|$ stays bounded above and away from zero for large even $X$. The equivalence leaves convergence of $C$ open.

## Computer-assisted bounds at this root

Set $U=2^{23}$ and $M=2^{14}$. The numerical statements below use integer enclosures. The cutoffs $M$ and 200 were selected after exploration.

**Largest correction at 103.** The odd visits below 45 are 27, 31 and 41. The first two corrections have magnitude below 0.241. For $p\ge45$ the triangle inequality gives $|h_p|\le2\cdot45^{-\rho}/|d|\lt 0.313$. For $41\to62\to31$, the bounds at $X=U$ are

$$
0.3134820694\lt |h_{41}|\lt 0.3134820695,\qquad
3.535\times10^{-7}\lt |w(21\,495\,808)/d|\lt 3.536\times10^{-7}.
$$

**Interior sum for 332 targets.** Take all odd $3\le r\le999$ with $3\nmid r$. For every even $X\ge U$, $\tau(U)\lt 0.000073$ and $Y^{-\rho}/|d|\lt 0.00000061$. These follow from $\rho\gt 0.993$, $|z|\lt 481$, $|d|\gt 0.148$ and the sharper disk bound for $|d|$ in the check. The [table](interior.csv) gives the number $n_r$ of included $p\le M$, a lower bound on $|H(U)|$ and an upper bound on $|H(U)-H(M)|$. Both bounds are scaled by $10^{12}$. Define

$$
L_r=|H(U)|-0.000073,\qquad
B_r=0.00000061\,n_r+|H(U)-H(M)|+0.000073.
$$

For each target $|H_\infty|\ge L_r\gt 0.000672$. Also $|D_{\le M}(X)+H(X)|\le B_r\lt L_r\le |H(X)|$. The reverse triangle inequality now gives

$$
\frac{|D_{\le M}(X)+H(X)|}{|D_{\le M}(X)|+|H(X)|}
\le\frac{B_r}{2L_r-B_r}\lt 0.095.
$$

**The difference between 103 and 71.** Since 71 visits 103 and 103 never visits 71, $P_{71}\subset P_{103}$. The difference below 200 consists of

$$
63,\ 71,\ 91,\ 95,\ 107,\ 121,\ 137,\ 143,\ 161,\ 199.
$$

Let $K$ sum their corrections and $\Delta=H_{103}-H_{71}$. The scan gives $|\Delta(U)|\gt 0.3294846929$ and $|\Delta(U)-K|\lt 0.0031735583$. The difference uses just one subset of the odd tail, hence for every even $X\ge U$ and at infinity,

$$
\frac{|\Delta(X)-K|}{|\Delta(X)|}
\lt \frac{0.0031735583+0.000073}{0.3294846929-0.000073}\lt 0.00986.
$$

**Full sum at 103.** At $U$ the magnitudes of $R,D,H,D+H,C$ lie respectively between the following values and those values plus $10^{-9}$.

$$
0.067742675,\quad 0.218193901,\quad 0.250329047,\quad 0.040750985,\quad 0.029271602.
$$

The [projection bound](../projection53/README.md) limits the change in $S=C-R$ to $0.000828$ for even $U\le X\le2^{29}$. The change in $|D|+|H|$ is at most $0.000828+2(0.000073)=0.000974$. Combining the two estimates gives **$0.085\lt \eta(X)\lt 0.089$** on this finite range.

## Reproduction

Run from this directory with Python 3.10 or later. The first check validates the example at 41, twelve exact rational identities at $z=1$, the odd counts and the bounds derived from the table. The second also reconstructs the weighted sums through $3U/2=12\,582\,912$. The projection bound has its [own check](../projection53/README.md).

~~~sh
python -B check.py
python -B check.py --full
~~~

[The code](check.py) classifies each start by its first odd state at most 999. Every odd state up to 999 is traced to 1. For larger starts it reuses the class at first descent. There is no height cutoff. The [root and disk arithmetic](../projection53/certify.py) use denominator $2^{176}$. We evaluate weights directly through 4096. Above this, split each $(2^k,2^{k+1}]$ into 4096 equal cells. In each cell $(l,u]$ evaluate the degree-nine Taylor polynomial at $u$ for $t=m$ and $m-1/2$, using integer powers of $2(t-u)$. Since $|t-u|\le l/4096$, $|z+j|\lt 490$ for $0\le j\le9$ and $t^{-\rho}\le6/(5t)$ here, the remainder per weight is bounded by

$$
\frac{6}{5l}\frac{490^{10}}{10!\,4096^{10}}.
$$

Add the coefficient radii times $[2(u-l)]^j$ to this bound. Each $m$ contributes at most twice the resulting error before multiplying by $b$ or $3b$. Each target uses disjoint classes, so the total error over all starts bounds the error for every target.
