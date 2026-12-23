# Model and exact claim

A diagonal Hamiltonian is already in the basis required for imaginary-time filtering. This eliminates noncommutativity and product-formula error, but it does not eliminate the normalization loss of separately heralded operations. We ask how much of that loss is forced by the support of the allowed operations, rather than by a particular Pauli grouping.

## Task

There are $`n`$ data qubits, with computational basis labeled by $`x\in\{0,1\}^n`$. A known finite real-valued energy function $`h`$ specifies the Hamiltonian and its imaginary-time filter:

```math
H=\sum_x h(x)|x\rangle\langle x|,
\qquad F_\beta=e^{-\beta H},\qquad \beta>0.
```

Here the energy function $`h(x)`$ is also written $`H(x)`$, and the filter $`F_\beta`$ is abbreviated $`F`$ in the examples.

The input is an arbitrary state of the data, possibly unknown and entangled with a reference. The successful completely positive map must be exactly proportional to the ideal filter:

```math
\mathcal S(\rho)=c F_\beta\rho F_\beta,\qquad c\ge 0.
```

Here $`c`$ is independent of the input. The probability of success on a density operator $`\rho`$ is $`c\,\mathrm{Tr}(F_\beta^2\rho)`$. The unsuccessful map need not preserve the input and is otherwise unrestricted within the architecture below. The optimization is over the total success probability, including every accepted outcome, not over the probability of just one selected transcript. There is no second copy of the input or input-preparation oracle.

For a nonzero exact successful map, the normalized output on a pure state is $`F_\beta|\psi\rangle/\|F_\beta|\psi\rangle\|`$. Requiring that normalized output for every pure input, wherever the success probability is positive, gives the same nonzero successful map: every successful Kraus operator must be proportional to $`F_\beta`$. The proof also covers exact preparation from a single full-support pure input within the diagonal architecture; see [the rank-one argument](optimal-normalization.md#why-all-successful-branches-have-the-same-filter).

## Architecture: adaptive local diagonal instruments

Fix an effective data-support limit $`1\le k\le n`$. A node of a classical outcome tree chooses a subset $`S\subseteq\{1,\ldots,n\}`$ with $`|S|\le k`$ and applies an instrument whose refined Kraus operators are

```math
D_i=\sum_{u\in\{0,1\}^{S}}d_i(u)|u\rangle\langle u|\otimes I_{S^c},
\qquad \sum_i |d_i(u)|^2\le 1\quad\text{for every }u.
```

The support $`S`$ is common to all outcomes of the chosen instrument; it is not a different support chosen after learning its outcome. A missing outcome can be made a terminating failure, so allowing the inequality does not increase the optimum. Arbitrary complex phases, local outcome alphabets, overlaps of supports, repetitions, randomization and classical feedback are allowed. Coarse-grained instruments can be refined into their diagonal Kraus outcomes for the analysis, retaining the same subsequent choices. Different nodes can use different supports and instruments. The number of operations is not prescribed. A finite or countable outcome tree is allowed; only finite terminating accepted histories contribute to success. Nontermination is counted as failure.

An auxiliary register may be used inside an individual node and measured or discarded at its end, but no auxiliary quantum information is carried to later nodes. Classical records can be retained without limit, while the data remain the only persistent quantum system. Each complete realized Kraus operator of a node must be diagonal and depend on at most $`k`$ of the original data bits. A pure permutation of basis strings, a change of basis, or non-diagonal coherent processing of the data between nodes is not part of this model.

**Effective support is not elementary gate arity or ancillary-register width.** For example, computing a parity of many source bits into one wire, applying a controlled attenuation and uncomputing the parity is an operation supported on all those source bits. Its gate instructions may be two-qubit gates, and its flag may be a single qubit, but it is not a one-bit filter. A flag kept coherently across multiple interactions, uncomputed only at the end, can implement a different and more powerful architecture. The bound below does not apply merely because a circuit uses one auxiliary qubit or a local elementary gate set.

## The classical relaxation controlling normalization

Let $`V_k`$ be the real vector space of functions on all $`n`$ bits spanned by functions depending on at most $`k`$ bits. The main theorem assumes $`h\in V_k`$, as holds for any diagonal Hamiltonian specified by terms of support at most $`k`$.

A feasible family of local probability distributions $`\{\mu_S:|S|\le k\}`$ has one normalized nonnegative distribution on each subset and satisfies exact marginal consistency: if $`T\subseteq S`$, then the marginal of $`\mu_S`$ on $`T`$ equals $`\mu_T`$. It need not come from any joint distribution on all $`n`$ bits. It defines a well-defined linear functional $`L`$ on $`V_k`$ by taking local expectations. Write

```math
E_k=\min_L L(h),\qquad E_0=\min_x h(x).
```

The first minimum is the degree-$`k`$ local-distribution version of the Sherali–Adams relaxation; we specify the index by number of input bits, rather than by a lift-and-project convention for a particular integer-program formulation. The feasible distributions are defined directly here, so no index conversion is needed in this theorem. Actual probability distributions are feasible, giving $`E_k\le E_0`$. At $`k=n`$ the two energies coincide. Larger $`k`$ cannot decrease $`E_k`$ as long as $`h\in V_k`$.

## Main theorem

For all $`h\in V_k`$ and all finite $`\beta>0`$, the optimal accepted-map coefficient in the stated architecture is

```math
c_{\max}=e^{2\beta E_k}.
```

A deterministic choice of local filter sequence with one selected success flag at each node attains this coefficient. No adaptive tree, multiple accepted outcomes, or diagonal failure-recovery strategy within the architecture can exceed it. Thus the optimal input-dependent probability is

```math
p_k(\rho)=e^{2\beta E_k}\,\mathrm{Tr}(e^{-2\beta H}\rho).
```

In unrestricted quantum processing the contraction $`\exp[-\beta(H-E_0 I)]`$ is the successful Kraus operator of a two-outcome instrument. Trace nonincrease requires $`cF_\beta^2\preceq I`$, hence $`c\le e^{2\beta E_0}`$. Therefore

```math
p_{\mathrm{global}}(\rho)=e^{2\beta E_0}\,\mathrm{Tr}(e^{-2\beta H}\rho).
```

The exact ratio is

```math
\frac{p_k(\rho)}{p_{\mathrm{global}}(\rho)}
=\exp[-2\beta(E_0-E_k)].
```

This ratio is independent of the input. It is the additional penalty imposed by the bounded-effective-support architecture, not the intrinsic probability of exact imaginary-time evolution. In particular, it equals the absolute optimal probability on a ground state, where the unrestricted operation succeeds with probability one. The ratio also multiplies the success probability for every other input, on which even the unrestricted operation may rarely succeed. With independent fresh identical inputs available, its reciprocal is the ratio of expected attempt counts, not necessarily the ratio of expected elementary gate costs.

Constant energy shifts cancel out of the ratio and the successful map. If $`h\notin V_k`$ and $`\beta>0`$, a nonzero exact success branch is impossible in this architecture, even if the number of operations is unbounded; the logarithm of its magnitude would belong to $`V_k`$. At $`\beta=0`$ the identity is trivially deterministic and no locality assumption on $`h`$ is needed.

## Interpretation and limits

The characterization is exact at finite size and at any finite positive imaginary time in the ideal-gate model. It compares resource restrictions on a heralded operator, not arbitrary algorithms for ground-state energy estimation, classical Gibbs sampling, or approximate state preparation. It does not lower-bound the number of local operations needed to realize the optimum, nor the cost of solving the classical relaxation for growing $`k`$. A single known full-support input has the same exact success bound under diagonal instruments, but arbitrary known-state preparation can use non-diagonal gates or coherent input reflections and falls outside the model.

Read [the optimal-normalization proof](optimal-normalization.md) for the dual construction and adaptive converse, [the frustration examples](frustration.md) for exact probability losses, and [the separate accuracy analysis](robustness.md) for a branchwise log-magnitude promise. The [conditional accuracy theorem](conditional-accuracy.md) studies approximate normalized outputs without that promise.
