# Accuracy and the scope of the converse

The exact filtering theorem is a statement about a success map proportional to $`F_\beta\rho F_\beta`$, where $`F_\beta=e^{-\beta H}`$ and the diagonal Hamiltonian $`H`$ is specified by the finite real-valued energy function $`h`$ on the data bits. In particular, it is not a claim that any procedure that happens to produce a low-energy state must have small success probability. The distinction between exact filtering, relative amplitude approximation and approximate preparation matters here.

For a guarantee on the **combined conditional output**, see [the uniform trace-distance theorem](conditional-accuracy.md). It controls general accepted leaves for several energy families. This page treats a separate promise on each leaf, allowing arbitrary phases.

## Why exactness is used

Refine each accepted transcript into its local Kraus labels, and let its overall diagonal operator be $`K_b`$. For an exact success map

```math
\sum_b K_b\rho K_b^\dagger=c F_\beta\rho F_\beta
```

the Choi operator has rank one if $`c>0`$. Every nonzero accepted Kraus operator is therefore of the form $`K_b=a_b F_\beta`$ for a scalar $`a_b`$. Finite energies and finite $`\beta`$ make $`F_\beta`$ invertible. Consequently such a transcript cannot include a zero diagonal entry anywhere: if any local factor vanished on a bit pattern, the product would vanish on every corresponding extension. This rank-one and invertibility argument justifies taking logarithms of the nonzero accepted products and comparing their local pseudoexpectations.

Approximate versions of the success map need not have rank one and need not have such nonsingular transcript operators. Even with $`H=0`$, one may accept either Kraus operator $`\sqrt{1-\varepsilon}I`$ or $`\sqrt{\varepsilon}P`$ and reject $`\sqrt{\varepsilon}(I-P)`$, where $`P`$ is a diagonal projector on one bit and $`0\lt\varepsilon\lt1`$. The instrument is trace-preserving when the rejection is included, its total acceptance is at least $`1-\varepsilon`$ for every input, and the conditional state has trace distance at most $`\varepsilon`$ from the input (also for reference-extended inputs). Nevertheless, one accepted operator has zeros. This is a failure of the exact proof's premise under approximate output, not a counterexample to the exact probability theorem or a claim that this particular approximate protocol improves it.

## A relative-log robustness bound

There is a useful restricted approximation setting in which the probability converse does remain valid up to an explicit correction. Retain the same width-$`k`$ diagonal-instrument tree, with classical feedforward and no persistent coherent ancillary register. Assume for every nonzero accepted transcript that there is a number $`a_b>0`$ and a real function $`r_b`$ such that

```math
|K_b(x)|=a_b\exp[-\beta h(x)+r_b(x)],
\qquad \max_x|r_b(x)|\leq\delta.
```

This is a *branchwise, multiplicative* approximation of the diagonal magnitudes, uniformly over every computational-basis assignment. It does not require the phases to approximate those of the target, so the conclusion below concerns the success probability, not a channel error guarantee. Zero operators contribute no physical success probability and can be ignored in the bound. The condition in particular imposes no zeros in the remaining accepted operators, and implies $`r_b\in V_k`$, the space of functions expressible as sums of $`k`$-bit functions, because logarithms of the constituent magnitudes and $`h`$ all belong to that space.

Let $`L`$ be any feasible level-$`k`$ pseudoexpectation, and suppose $`L(h)=E_k`$. On a nonzero accepted transcript its virtual weight is

```math
W_b=a_b^2\exp[-2\beta E_k+2L(r_b)].
```

The same Jensen inequality on the children of each tree node gives $`\sum_b W_b\leq 1`$, since that inequality concerns instrument completeness, not the exact target. Hence if $`|L(r)|\leq C\|r\|_\infty`$ for every $`r\in V_k`$, then

```math
\sum_b a_b^2\leq\exp[2\beta E_k+2C\delta].
```

Because $`K_b^\dagger K_b\leq a_b^2 e^{2\delta} F_\beta^2`$ pointwise, for all input density operators $`\rho`$ the actual probability of acceptance obeys

```math
\frac{\sum_b \mathrm{Tr}(K_b\rho K_b^\dagger)}
{p_{\mathrm{global}}(\rho)}
\leq\exp[-2\beta(E_0-E_k)+2(C+1)\delta],
```

where $`p_{\mathrm{global}}(\rho)=e^{2\beta E_0}\mathrm{Tr}(F_\beta\rho F_\beta)`$ is the exact unrestricted benchmark. This upper bound need not be at most one, because the approximate task may differ from exact filtering. Setting $`\delta=0`$ recovers the exact success-probability upper bound (without requiring correct phases).

One universal, but potentially large, choice of $`C`$ is

```math
M_{n,k}=\sum_{d=0}^k\binom{n}{d}.
```

Indeed, $`V_k`$ has the Walsh monomials of degrees at most $`k`$ as a basis. Every such monomial takes values in $`\{-1,1\}`$ on its support, so its pseudoexpectation has magnitude at most one. Each uniform Walsh coefficient of $`r`$ has magnitude at most $`\|r\|_\infty`$. The triangle inequality proves the bound with $`C=M_{n,k}`$. This estimate alone may be uninformative for large systems.

## A uniform fixed-width bound for the symmetric complete graph

For the complete-graph energy in [Frustration and the size of a filter](frustration.md), the exchangeable balanced marginals from that section provide a minimizing pseudoexpectation $`L`$ invariant under every permutation of the $`n`$ input bits. This additional symmetry yields a constant depending on $`k`$ alone, independent of $`n`$.

Let $`s_i=(-1)^{x_i}`$ and $`t(x)=n^{-1}\sum_i s_i`$. If $`r\in V_k`$, replace it by its permutation average $`\bar r`$. Then $`L(\bar r)=L(r)`$ and $`\|\bar r\|_\infty\leq\|r\|_\infty`$. A symmetric multilinear polynomial of degree at most $`k`$ in the signs $`s_i`$ is an ordinary polynomial $`q(t)`$ of degree at most $`k`$ on the grid $`t=-1,-1+2/n,\ldots,1`$. To see this, each symmetric sum of degree-$`d`$ Walsh monomials is

```math
\sum_{j=0}^d(-1)^j\binom{a}{j}\binom{n-a}{d-j},
\qquad a=\frac{n(1-t)}2,
```

which is a polynomial in $`t`$ of degree at most $`d`$.

Assume $`n\geq 2k`$. Choose $`k+1`$ grid points $`t_i`$ closest to the equally spaced points $`-1+2i/k`$, for $`0\leq i\leq k`$. Any two are separated by at least $`1/k`$: the spacing before rounding is at least $`2/k`$, and the two rounding displacements sum to at most $`2/n\leq 1/k`$. Lagrange interpolation gives

```math
q(t)=\sum_{i=0}^k q(t_i)\prod_{j\ne i}\frac{t-t_j}{t_i-t_j}.
```

Since every $`|t_j|\leq1`$, the sum of absolute coefficients of each numerator polynomial is at most $`2^k`$, and its denominator has magnitude at least $`k^{-k}`$. Thus the sum of the absolute coefficients of $`q`$ is at most

```math
C_k\|r\|_\infty,\qquad C_k=(k+1)(2k)^k.
```

For $`d\leq k`$, the polynomial $`t^d`$ is the average of $`n^d`$ products of signs (indices may repeat), each reducing to a Walsh monomial of degree at most $`k`$. Therefore $`|L(t^d)|\leq1`$. Applying $`L`$ to the interpolating polynomial proves $`|L(r)|\leq C_k\|r\|_\infty`$.

Combining with the relative-log bound, at fixed $`k\geq2`$, fixed $`\beta>0`$ and fixed finite $`\delta`$, the success ratio for the symmetric complete-graph family still decays exponentially in $`n`$. The interpolation constant is deliberately loose, but independent of system size. This does not establish stability at arbitrary growing $`k`$, nor transfer the conclusion to a general approximate success map whose accepted leaves lack the branchwise relative-log promise.

## Other boundaries

- The result is about *effective diagonal factor support* between measured/reset instrument steps, not the number of qubits touched by each native gate. A local-gate circuit that preserves coherent information while accumulating phase or energy can produce a diagonal factor with global effective support.
- The target is filtering on all inputs, including unknown superpositions and their external reference correlations. A known full-support pure input has an exact consequence in this architecture, but a general state-specific preparation problem, classical sample generation, or a low-energy-state certificate is different.
- The exact formulas assume ideal operations and arbitrary real filter angles. They are not fault-tolerant synthesis bounds. A separate error convention is needed to price approximation of angles, implemented instruments, or physical control noise.
- The [two-string argument](conditional-accuracy.md) recovers an exponential loss for small uniform conditional error on complete graphs at fixed width. A guarantee on just one approximate output remains outside that result.
