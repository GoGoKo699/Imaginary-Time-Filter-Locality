# How much can a small output error buy?

An exact filter can lose an exponential factor in success probability when every measurement has small effective support. Could many slightly inaccurate outcomes, each filtering a different part of the input, recover this loss? For the complete graph at fixed width, the best uniform improvement is only linear in the allowed error, **as a fraction of the exact local success probability**.

## Task and result

Use the [adaptive diagonal instruments](model.md) of width $`k`$. Write $`F=e^{-\beta H}`$ for a finite diagonal energy $`h`$ of degree at most $`k`$ and $`\beta>0`$. Let $`\mathcal S`$ be the sum of **all** successful outcomes, with probability $`p(\rho)`$. Require positive success on every input and

```math
\frac12\left\|
 \frac{\mathcal S(\rho)}{p(\rho)}
 -\frac{F\rho F}{\mathrm{Tr}(F^2\rho)}
\right\|_1\le\varepsilon .
```

An untouched reference is allowed, with identity actions understood. No accuracy, phase, or invertibility condition is imposed on individual accepted outcomes. Even the converse below uses only pure inputs supported on two strings.

Let $`p_k(\rho)=e^{2\beta E_k}\mathrm{Tr}(F^2\rho)`$ be the [exact local optimum](optimal-normalization.md). For every permutation-invariant $`h`$ and fixed $`k`$, there are constants $`B_k,\varepsilon_k>0`$ independent of system size, energy scale and imaginary time such that

```math
p(\rho)\le (1+B_k\varepsilon)p_k(\rho)
\quad (0\le\varepsilon\le\varepsilon_k).
```

The same estimate holds at width two for any sum of nonnegatively weighted equal-bit edge penalties, including on irregular graphs. The allowed instruments can couple any subset within the width cap.

For the [scaled complete graph](frustration.md), fix $`k\ge2`$ and $`\beta>0`$. For sufficiently large $`n`$ and small positive error, the optimal worst-input ratio satisfies

```math
\sup_{\mathcal S}\inf_\rho
 \frac{p(\rho)}{p_{\mathrm{global}}(\rho)}
 =e^{-2\beta(E_0-E_k)}
 \bigl(1+\Theta_k(\varepsilon)\bigr).
```

Here the denominator uses the exact norm-one global filter at the requested time. The gain is achievable on every input simultaneously. The constants in the upper proof are conservative.

## Two strings constrain the whole accepted map

Let $`K_b`$ be the diagonal product on an accepted leaf. Collect the relative amplitudes on a basis string into a vector $`v_x=(K_b(x)/F(x))_b`$. Fix a string $`y`$ and put $`a=v_y`$, $`A=\|a\|^2>0`$. For another string $`x`$, put $`B=\|v_x\|^2`$ and $`d_x=v_x-a`$. Choose an input proportional to $`F^{-1}(|x\rangle+|y\rangle)`$. Its ideal conditional output is the equal plus superposition.

Measuring the population on $`x`$ gives $`B/(A+B)`$ instead of one half. Measuring the minus superposition gives $`\|d_x\|^2/[2(A+B)]`$ instead of zero. Each probability changes by at most the trace distance, so both $`|B-A|`$ and $`\|d_x\|^2`$ are bounded by $`2\varepsilon(A+B)`$. With $`e=4\varepsilon/(1-2\varepsilon)`$ for $`\varepsilon\lt1/2`$, this yields

```math
\|d_x\|^2\le eA,\qquad
|\mathrm{Re}\langle a,d_x\rangle|\le eA .
```

The second bound follows by expanding $`B`$. Both hold also at $`x=y`$. They serve different purposes. Dephasing with Kraus operators $`\sqrt{1-\varepsilon}I`$ and $`\sqrt{\varepsilon}Z`$ has trace error at most $`\varepsilon`$ against the identity, yet its two amplitude vectors differ by $`2\sqrt{\varepsilon}`$. The linear estimate requires summing the first-order terms **before** bounding them.

## Represent the minimizing functional by ordinary tests

Assume a minimizing [local-marginal functional](optimal-normalization.md) $`L`$ can be written on degree-at-most-$`k`$ functions as

```math
L=\sum_{j=1}^{J} c_j\,\mathbb E_j,\qquad
C=\sum_j|c_j|.
```

Each test is a product distribution generated with at most $`\ell`$ independent fair bits per coordinate, using disjoint groups of bits. Include the uniform law, with zero coefficient if necessary. The coefficients can have either sign. Only the original consistent local marginals enter the virtual tree probabilities.

* For a symmetric energy, average a minimizer over permutations. Its moment on a product of distinct signs $`s_i=(-1)^{x_i}`$ depends only on their number $`d`$ and lies in $`[-1,1]`$. Choose $`k+1`$ distinct dyadic sign means including zero. Under independent signs of common mean $`t`$, this moment is $`t^d`$. Solving for the coefficients for $`d=0,\ldots,k`$ uses an invertible Vandermonde matrix depending only on $`k`$. This gives bounded $`J,C,\ell`$ and matches the whole Walsh basis through degree $`k`$.
* For equal-bit penalties at width two, use twice the uniform expectation minus half the sum of evaluations on the two constant strings. It takes one to one, each sign to zero and every distinct pair product to minus one. These are consistent perfectly anticorrelated pair marginals. They give $`E_2=0`$.

## Discard little weight and control the logarithms

For $`a_b\ne0`$ set $`u_b(x)=d_x(b)/a_b`$ and $`t_{bj}=\mathbb E_j|u_b|^2`$. Put $`D=k\ell`$ and take

```math
\eta=\min\{2^{-k-1},\,1/(16\cdot3^{2D})\}.
```

Keep a leaf if $`a_b\ne0`$ and all its $`t_{bj}\le\eta`$. For every test, $`\sum_{b:a_b\ne0}|a_b|^2 t_{bj}\le eA`$. Hence the discarded squared anchor mass is at most $`JeA/\eta`$.

On a kept leaf a zero local factor would force $`u_b=-1`$ on a cylinder of uniform mass at least $`2^{-k}`$. Thus no such zero exists. The function $`r_b=\log|1+u_b|`$ is finite and has degree at most $`k`$, since it equals a sum of local log magnitudes plus $`\beta h-\log|a_b|`$.

Fix a test and a kept leaf, suppressing the indices. Pulling back to its fair bits makes $`r`$ a polynomial of degree at most $`D`$. The Bonami inequality gives $`\|r\|_4^2\le3^D\|r\|_2^2`$. For completeness, write a polynomial as $`f+s g`$ in its last fair sign. The fourth moment is the expectation of $`f^4+6f^2g^2+g^4`$. Cauchy–Schwarz bounds its square root by $`\|f\|_4^2+3\|g\|_4^2`$. Induction on the number of bits, with degrees at most $`D`$ and $`D-1`$ for the two parts, gives the stated inequality. Constants give the base case.

On $`|u|\le1/2`$, the series for the complex logarithm gives $`|r|\le2|u|`$ and $`|r-\mathrm{Re}\,u|\le|u|^2`$. The remaining set has probability at most $`4t`$. By Cauchy–Schwarz its contribution to the second moment of $`r`$ is at most $`2\sqrt t\,3^D\mathbb E r^2`$, at most half the total. It follows that

```math
\mathbb E r^2\le8t,\qquad
\mathbb E|r-\mathrm{Re}\,u|\le9t .
```

Indeed the exceptional set costs at most $`2\sqrt t(\sqrt{8t}+\sqrt t)`$ in the second estimate, and the rest costs at most $`t`$.

## Sum first, then apply the virtual budget

For each test, the weighted error in replacing $`r_b`$ by $`\mathrm{Re}\,u_b`$ on kept leaves is at most $`9eA`$. The full sum of the linear terms is the test average of $`\mathrm{Re}\langle a,d_x\rangle`$, bounded in magnitude by $`eA`$. Removing the discarded terms costs at most $`eA\sqrt{J/\eta}`$ by Cauchy–Schwarz using the discarded mass and $`\|d_x\|^2`$. Thus

```math
\left|\sum_{b\ \mathrm{kept}}|a_b|^2 L(r_b)\right|
\le C(10+\sqrt{J/\eta})eA .
```

All these series converge absolutely by the squared moment bounds and finite $`A`$, including for countably many leaves. The [virtual probability budget](optimal-normalization.md#adaptive-converse-virtual-probabilities) holds for any subset of terminating leaves. For a kept leaf its weight is

```math
W_b=|a_b|^2\exp(-2\beta E_k+2L(r_b)).
```

Using $`\exp(t)\ge1+t`$ and summing gives

```math
\begin{aligned}
1&\ge A e^{-2\beta E_k}(1-eQ),\\
Q&=J/\eta+2C(10+\sqrt{J/\eta}).
\end{aligned}
```

For $`\varepsilon\le\min(1/4,1/(16Q))`$ we have $`eQ\le1/2`$ and hence $`A\le e^{2\beta E_k}(1+16Q\varepsilon)`$. The anchor was arbitrary. Summing over the input populations proves the promised bound also for mixed inputs with a reference.

## A matching gain by shortening the evolution

Write $`R=\max h-E_0>0`$. Apply the exact local construction at time $`\beta-\Delta`$, choosing

```math
\Delta=\frac{1}{R}\log\frac{1+\varepsilon}{1-\varepsilon}
\lt\beta .
```

The relative transformation on the ideal output is multiplication by $`T=e^{\Delta H}`$ followed by normalization. If its smallest and largest eigenvalues are $`m,M`$, then $`T^2\le(m+M)T-mM I`$. For a pure ideal output the squared overlap with the new state is $`\langle T\rangle^2/\langle T^2\rangle`$. The displayed operator inequality bounds this below by $`4mM/(m+M)^2`$, by completing a square in $`\langle T\rangle`$. The trace distance is at most $`(M-m)/(M+m)=\varepsilon`$. Purifying the input and tracing out the extra reference gives the same bound for mixed states.

Every basis probability gains a factor $`\exp(2\Delta(h(x)-E_k))`$ over the exact local benchmark. The minimum is attained on ground strings. For the scaled complete graph at fixed width, both $`R`$ and $`E_0-E_k`$ grow linearly in $`n`$ by the [clique formulas](frustration.md). The minimum gain is therefore $`1+\Omega_k(\varepsilon)`$ for large $`n`$. This proves the matching order.

The proof uses the ability to test very uneven input superpositions. It leaves open a guarantee based on a single input or an average over an input ensemble. It also gives no size-independent constant for general growing width. See [related work](../references/RELATED_WORK.md) and [finite checks](../verification/README.md).
