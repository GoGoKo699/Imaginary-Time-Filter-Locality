# Optimal normalization: proof and construction

We prove the [model's exact theorem](model.md). The optimization depends only on what each local instrument can learn or attenuate without carrying quantum information between factors. The key converse uses geometric means of outcome probabilities taken against locally consistent distributions; it does not assume that all the accepted outcomes form a single prescribed branch.

## The local-distribution linear program

Write $`\chi_{S,u}`$ for the indicator function of the local assignment $`x_S=u`$ on a support $`|S|\le k`$. A probability distribution $`\mu_S`$ is specified by $`\mu_S(u)`$. Marginal consistency is equivalent to the existence of a linear functional $`L:V_k\to\mathbb R`$ such that

```math
L(1)=1,\qquad L(\chi_{S,u})=\mu_S(u)\ge 0.
```

Indeed, local consistency ensures agreement of the expectation of every multilinear monomial supported on a specified set of at most $`k`$ bits. These monomials form a basis of $`V_k`$, so expectations of arbitrary local functions extend linearly and consistently. Conversely, the indicator identities $`\sum_u\chi_{S,u}=1`$ and the analogous marginalization identities show that any such functional gives normalized consistent local distributions. In particular, $`L`$ is nonnegative on any nonnegative function supported on at most $`k`$ bits, but not necessarily on every pointwise nonnegative function in their linear span.

The minimization of $`L(h)`$ subject to the displayed constraints is a finite linear program. Its dual is the maximum constant $`e`$ with a decomposition

```math
h-e\cdot 1=\sum_{S,u}t_{S,u}\chi_{S,u},
\qquad t_{S,u}\ge0,\quad |S|\le k.
```

For clarity, imposing the coefficient equality in a basis of $`V_k`$ gives the usual finite primal-dual linear programs with nonnegative variables $`t_{S,u}`$ and unrestricted constant variable $`e`$. Weak duality is immediate: applying any feasible $`L`$ to the right side gives $`L(h)\ge e`$. The primal is feasible (take a uniform distribution), and its feasible functionals are bounded because each monomial's expectation lies in $`[0,1]`$ in the Boolean monomial basis. The dual is feasible because any expression of $`h`$ as a sum of local real functions can be shifted by their individual minima, making each remaining local function nonnegative. Strong linear-programming duality with attainment on both sides therefore gives

```math
E_k=\max\left\{e:\ h=e+\sum_{|S|\le k}g_S,
\qquad g_S(x_S)\ge0\right\}.
```

Here a nonnegative function $`g_S`$ is the sum of the indicators for $`S`$ with coefficients $`t_{S,u}`$. This is an exact local decomposition, allowing arbitrary redistributions of terms across supports; it is not limited to partitioning the original Hamiltonian terms. The value depends only on $`h`$ and $`k`$, not on the initial representation of $`h`$.

## Why all successful branches have the same filter

Refine outcome histories through a Kraus representation at each node. The Kraus operator $`K_b`$ of a terminating history $`b`$ is the ordered product of its node operators. The accepted map is

```math
\mathcal S(\rho)=\sum_{b\,\mathrm{accepted}}K_b\rho K_b^\dagger.
```

The exact target is $`c F_\beta\rho F_\beta`$. For $`c>0`$ its Choi matrix has rank one. That matrix is a sum of rank-one positive operators formed from vectorized Kraus operators. Each vectorized accepted Kraus operator must lie in its same one-dimensional range: for any orthogonal vector, the expectation of the sum is zero and each term is nonnegative. Consequently,

```math
K_b=a_b F_\beta,\qquad
\sum_{b\,\mathrm{accepted}}|a_b|^2=c.
```

The identical conclusion follows if the conditional normalized output is specified for every pure input rather than if a success-map coefficient is specified in advance. For each accepted $`K_b`$, whenever $`K_b|\psi\rangle\ne0`$ purity implies that $`K_b|\psi\rangle`$ is proportional to $`F_\beta|\psi\rangle`$. For inputs where it vanishes the same collinearity holds with coefficient zero. Since $`F_\beta`$ is invertible at finite $`\beta`$, the linear operator $`F_\beta^{-1}K_b`$ takes every vector into its own span; testing basis vectors and their pairwise sums proves that it is a scalar multiple of the identity.

There is also a known-input consequence. If a single pure input $`|\psi\rangle`$ has nonzero amplitudes on all computational strings, and the successful mixture equals exactly the pure ideal conditional output, every accepted $`K_b|\psi\rangle`$ is collinear with $`F_\beta|\psi\rangle`$. Since $`K_b`$ and $`F_\beta`$ are diagonal, division by the nonzero input amplitudes gives $`K_b=a_b F_\beta`$ entrywise. In particular, for $`|\psi\rangle=|+\rangle^{\otimes n}`$ this is an exact bound on preparing the pure coherent Gibbs state (the square-root Gibbs probability amplitudes at inverse temperature $`2\beta`$) by this architecture. It is not a lower bound on preparing a mixed diagonal Gibbs state or on arbitrary quantum state-preparation circuits.

## Adaptive converse: virtual probabilities

Fix any feasible functional $`L`$, with local marginal $`\mu_S`$. At a node with support $`S`$, let $`p_i(u)=|d_i(u)|^2`$ be the probability of a refined outcome conditional on a basis string restricted to $`S`$. Assign a virtual weight to each outgoing edge:

```math
w_i=\exp\left(\sum_u\mu_S(u)\log p_i(u)\right).
```

If a probability vanishes on any positive-mass assignment, set the weight to zero; assignments of zero mass make no contribution. This convention is the limit of geometric means with positive probabilities approaching the given ones. By the weighted arithmetic-geometric mean inequality,

```math
\sum_i w_i
\le\sum_i\sum_u\mu_S(u)p_i(u)
=\sum_u\mu_S(u)\sum_i p_i(u)\le1.
```

This inequality remains valid when the outcomes are countable: all summands on the right are nonnegative. It uses the local distribution for the support selected at the particular node. No global distribution, posterior conditioned on previous outcomes, or independence of choices along the actual tree is assumed.

Assign the root weight one and multiply virtual weights along each path. At every node, the total mass of its children is at most that node's mass. Thus the sum of the products over any finite set of terminating leaves is at most one (the leaves are mutually non-ancestral). For countably many terminating accepted leaves, taking the increasing limit of finite subsets proves the same inequality for their full sum. Nontermination adds no successful leaves and cannot increase this bound.

Now consider an accepted leaf with $`a_b\ne0`$. Invertibility of $`F_\beta`$ means that its total Kraus operator is nonzero at every basis string. As every factor was diagonal, no factor along that leaf has a zero on any local assignment: such a zero would annihilate at least one global basis string. The logarithm of its probability is a sum of finite real local functions, so the virtual product equals

```math
\begin{aligned}
W_b&=\prod_{j\in b}w_j\\
&=\exp\!\left(L\left(\log|K_b(x)|^2\right)\right)\\
&=\exp\!\left(L\left(\log|a_b|^2-2\beta h(x)\right)\right)\\
&=|a_b|^2 e^{-2\beta L(h)}.
\end{aligned}
```

Here $`K_b(x)`$ denotes the diagonal entry of the branch operator, not its norm. An identically zero accepted branch contributes zero to the actual successful map and can simply be omitted from the inequality; the tree inequality already holds for all edge weights, including zero-probability edges. The constant $`L(1)=1`$ accounts for the transcript-dependent coefficient $`a_b`$.

Summing over nonzero accepted leaves gives

```math
1\ge\sum_{b:\,a_b\ne0}W_b
=e^{-2\beta L(h)}\sum_b|a_b|^2
=e^{-2\beta L(h)}c.
```

Choose a minimizing feasible $`L`$ to conclude $`c\le e^{2\beta E_k}`$. This proves the converse over all the allowed adaptive strategies, not just norm-saturating local filters or an all-success sequence. If $`h\notin V_k`$, any nonzero successful branch would still give the pointwise identity $`\log|K_b(x)|=\log|a_b|-\beta h(x)`$ with the left side a finite sum of local functions in $`V_k`$. That contradiction yields zero exact success for positive $`\beta`$.

## Matching construction

Take an attaining dual decomposition $`h=E_k+\sum_S g_S`$ with $`g_S\ge0`$. For each support use the local success contraction

```math
D_S=\sum_{u} e^{-\beta g_S(u)}|u\rangle\langle u|\otimes I_{S^c}.
```

It has norm at most one. A fresh flag initialized to $`|0\rangle`$ implements it by a rotation on the flag controlled on the local assignment $`u`$, followed by measuring the flag and accepting zero. Explicitly the rotation angle is $`2\arccos(e^{-\beta g_S(u)})`$. Other outcomes are terminating failures. The flag may be reset and reused for the next factor; it is never a persistent coherent accumulator.

All these diagonal factors commute, and the single all-zero accepted branch is exactly

```math
\prod_S D_S=e^{\beta E_k}e^{-\beta H}.
```

This attains the converse with input-independent coefficient $`e^{2\beta E_k}`$. Each controlled rotation table specifies an actual local circuit, not just a formal energy inequality. For a support of size $`j`$, the explicit equality-controlled rotation construction in [the implementation account](implementation.md) realizes the local table with $`O((1+j)2^j)`$ ideal elementary gates and $`O(j)`$ resettable scratch qubits, in addition to the flag; routing and finite-gate-set synthesis are separate. There are at most $`\sum_{j=0}^k\binom{n}{j}`$ supports in the displayed construction, and the finite relaxation has at most that many subsets and $`\sum_{j=0}^k 2^j\binom{n}{j}`$ local indicator entries. If the local terms of $`h`$ are supplied explicitly, the coefficient equality can be imposed in the degree-$`k`$ monomial basis without listing all $`2^n`$ strings. For fixed $`k`$, the linear-program description size and circuit gate count are polynomial in $`n`$. This is not an efficiency guarantee as $`k`$ grows or a bound on numerical optimization, classical bit complexity, or finite-precision synthesis.

The [frustration examples](frustration.md) evaluate this exact optimum. A separately [qualified accuracy result](robustness.md) bounds the success of branchwise approximate log-magnitude filters. See [conditional accuracy](conditional-accuracy.md) for a different argument allowing singular accepted leaves under a uniform state-error requirement.
