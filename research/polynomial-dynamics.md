# Exact variance correction for independently randomized quadratic images

Research note, v0.1.0, 2026-12-14. Elementary proof; priority not established.

Let $p$ be an odd prime, $A\subseteq\mathbb F_p$ nonempty, and $s=|A|$. Sample independent uniform $t\in\mathbb F_p$ at each layer and use $f_t(x)=x^2-tx$. The one-step formulas also hold for independently sampled nonzero leading coefficients and uniform lower coefficients: write a general quadratic as an affine output transformation of $f_t$ with uniform $t$. The conditional mean depends only on size, and the conditional variance is invariant under affine input changes. The tests below use the stated monic ensemble only.

Define $C_t(A)$ to be the number of unordered distinct pairs in $A$ with sum $t$. Distinct elements satisfy $f_t(x)=f_t(y)$ exactly when $x+y=t$. For fixed $t$, such pairs are disjoint because each element has at most one distinct partner. Therefore

$$|f_t(A)|=s-C_t(A).$$

Every unordered distinct pair contributes to exactly one $C_t$. Thus, writing $F(s)=s-s(s-1)/(2p)$, the conditional mean and variance are

$$\mathbb E[S_1\mid A]=F(s),\qquad V(A)=\operatorname{Var}(S_1\mid A)=\frac1p\sum_t C_t(A)^2-\left(\frac{\binom{s}{2}}p\right)^2.$$

For the random image sizes $S_j$ under fresh independent layers, write $\mu_j=\mathbb E[S_j]$ and $v_j=\operatorname{Var}(S_j)$. Taking conditional expectation and expanding the quadratic yields the exact recurrence

$$\mu_{j+1}=F(\mu_j)-\frac{v_j}{2p}.$$

In particular, with deterministic initial $A$,

$$\mathbb E[S_2\mid A]=F(F(s))-\frac{V(A)}{2p}.$$

This is a correction to the mean-field approximation: ignoring variance always overestimates or equals the next mean given the true previous mean. More generally the deterministic iteration $u_0=s, u_{j+1}=F(u_j)$ upper-bounds $\mu_j$ because $F$ is increasing on $[1,p]$. The gap $d_j=u_j-\mu_j$ satisfies

$$d_{j+1}=\left(1+\frac{1-u_j-\mu_j}{2p}\right)d_j+\frac{v_j}{2p}.$$

This follows by factoring $F(u_j)-F(\mu_j)$; the coefficient is positive on the specified interval. Hence the gap is a weighted accumulation of nonnegative variance corrections.

## Concrete exact witness

Over $\mathbb F_{43}$ choose $A=(0,1,2,3)$ and $B=(0,1,3,7)$. They have equal size 4. A has one repeated pair sum (3); B has six distinct pair sums. The sum of squared pair multiplicities is 8 versus 6, respectively. Consequently $V(A)-V(B)=2/43$. Their two-step expected sizes differ by exactly $1/43^2$:

- A: $6897/1849$
- B: $6898/1849$

This proves cardinality alone does not determine the two-step expected image size for this ensemble. It is a specific example of the role of additive pair-sum statistics. The model is a forward random process; it does not provide an inverse algorithm.

## Verification and limits

Exact rational arithmetic checks mean, variance and two-step expectation for every nonempty subset of the fields of orders 3, 5, 7 and 11 (2,212 subsets; 254,748 ordered pairs of layer parameters). The witness at 43 is checked separately. These checks supplement the proof. They do not verify large-field scaling, fixed-map dynamics, or a claim of priority. Related literature on polynomial value sets and iteration is listed in [references](references.md); the distinction between fresh independent layers and iteration of one fixed map matters.
