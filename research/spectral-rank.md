# Fixed stable and participation ranks do not determine Frobenius approximation rank

Research note, v0.1.0, 2026-12-14. Proof supplied; priority not established.

## Definitions

For a nonzero matrix with singular values $\sigma_i$, define $p_i=\sigma_i^2/\sum_j\sigma_j^2$. The vector $p$ is nonnegative and sums to one. Define stable rank $r_s=1/\max_i p_i$, participation ratio $r_2=1/\sum_i p_i^2$, and energy-entropy rank $\exp(-\sum_i p_i\log p_i)$. The last is based on squared singular values; Roy–Vetterli's original effective rank uses normalized singular values, not their squares.

For $0\le\epsilon<1$, the relative Frobenius approximation rank $R_\epsilon(p)$ is the least integer $k$ for which the sum of the $k$ largest $p_i$ is at least $1-\epsilon^2$ (Eckart–Young–Mirsky). Every probability spectrum here is realized by a diagonal matrix with diagonal $\sqrt{p_i}$.

## Proposition 1: explicit unbounded separation

For integer $m\ge2$, put

$$b_m=\frac{1+\sqrt{m(m-1)/2}}{2(m+1)},\qquad d_m=\frac12-b_m.$$

Let $P_m=(1/2,1/4,1/4,0,\ldots,0)$ of length $m+2$, and let $Q_m=(1/2,b_m,d_m/m,\ldots,d_m/m)$ of the same length (exactly $m$ equal tail entries). Then

$$\max P_m=\max Q_m=1/2,\qquad \sum P_{m,i}^2=\sum Q_{m,i}^2=3/8.$$

For every fixed $0<\epsilon^2<1/2-1/(2\sqrt2)$, $R_\epsilon(P_m)=3$ and

$$R_\epsilon(Q_m)=2+\left\lceil m\left(1-\epsilon^2/d_m\right)\right\rceil.$$

Consequently their ratio grows linearly with $m$. The coefficient for $R_\epsilon(Q_m)/m$ tends to $1-\epsilon^2/(1/2-1/(2\sqrt2))>0$.

### Proof

The definition of $b_m$ is the larger root of $b^2+(1/2-b)^2/m=1/8$. It is between $1/4$ and $1/(2\sqrt2)$, and all tail entries are smaller than $b_m$. The sums and second moments follow immediately. In particular both stable ranks are 2 and both participation ratios are 8/3.

For the stipulated error, $\epsilon^2<1/4$, so the first two entries of $P_m$ are insufficient and all three suffice. Also $d_m>1/2-1/(2\sqrt2)>\epsilon^2$; the first two entries of $Q_m$ are insufficient. Retaining $j$ of its equal tail entries leaves discarded energy $d_m(1-j/m)$. The smallest feasible integer $j$ is exactly the displayed ceiling. Finally $b_m\to1/(2\sqrt2)$, which proves the limit and unbounded separation. QED.

### Infinite rational subfamily

When $m(m-1)/2$ is a perfect square, the spectra are rational. Starting from $(x,y)=(3,2)$, iterate $(x,y)\mapsto(3x+4y,2x+3y)$. This preserves $x^2-2y^2=1$, odd $x$ and even $y$. Setting $m=(x+1)/2$ and $q=y/2$ gives $q^2=m(m-1)/2$. The sequence includes $m=2,9,50,289,1682,9801,\ldots$.

The test uses exact fractions with $\epsilon^2=1/10000$. It tests six rational witnesses and the reported ranks; it does not allocate dense matrices of the largest sizes. The infinite-family conclusion follows from the proof, not finite testing.

## Proposition 2: sharp dimension-aware top-k energy bound

Let $n$ be the spectrum length, $c=\sum_i p_i^2$, and $1\le k<n$. With $t$ the sum of the largest $k$ entries, two applications of Cauchy–Schwarz give

$$c\ge t^2/k+(1-t)^2/(n-k).$$

Equivalently,

$$t\le \min\left\{1,\frac{k}{n}+\sqrt{\frac{k(n-k)}n\left(c-\frac1n\right)}\right\}.$$

For $1/n\le c\le1/k$, equality is achieved by a two-level spectrum: the first $k$ entries are $t/k$, the others $(1-t)/(n-k)$. Since $t\ge k/n$, the entries have the required order. For $c\ge1/k$ the upper bound is 1, attained by a distribution supported on at most $k$ entries with second moment $c$ (vary continuously from uniform to a point mass). Thus the bound is sharp for these data. For $k=n$ the upper bound is 1 trivially.

This is an elementary specialization of trace/majorization bounds and is not claimed as new. The 4,998 exact tests verify the inequality on normalized integer spectra of dimension 2 through 5. It supplies a necessary condition for attaining a target approximation error, not a prediction of a unique rank.

## Literature and limitations

See [references](references.md). The specific rational family is an explicit research candidate; a limited literature search did not establish priority. The counterexample concerns stable and participation rank, **not equal Shannon entropy**, and not all possible spectral summaries. It does not establish faster computation, a universal compression method, or any result about cryptographic search.
