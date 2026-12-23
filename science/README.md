# Scientific account

The central problem is exact heralded implementation of a diagonal imaginary-time operator with bounded effective support per measured instrument. The optimum is determined by a classical consistency relaxation rather than by the original term grouping.

## Results and evidence

1. [**The model and exact frontier**](model.md) defines the successful map, the architecture (including adaptivity, multiple accepted outcomes, and the absence of persistent coherent workspace), and the normalization law.
2. [**Optimal normalization**](optimal-normalization.md) gives the local-distribution linear program, its dual decomposition, the rank-one Choi argument, and the virtual-probability proof. The same law holds for a single full-support pure input within this diagonal model.
3. [**Frustration**](frustration.md) evaluates the frontier exactly on a normalized complete-graph antiferromagnet. It then transfers a published classical Sherali–Adams gap to a sparse bounded-degree Hamiltonian with exponentially suppressed relative heralding probability.
4. [**Implementation**](implementation.md) implements the attaining local decomposition with measured flags and compares it with coherent reversible energy accumulation followed by one measurement. It also proves a support-expansion bound for bounded-depth reversible data permutations.
5. [**Accuracy and scope**](robustness.md) proves a restricted robustness estimate for branchwise relative-log magnitude errors, with a system-size-independent constant at fixed width for the symmetric example. This controls probabilities even with arbitrary phases.
6. [**Conditional accuracy**](conditional-accuracy.md) proves stability from uniform final-state trace error alone for symmetric energies at fixed width and for weighted equal-bit penalties at width two. A shorter evolution attains the order of the gain on complete graphs.

The [finite verification suite](../verification/README.md) independently tests small-system formulas with primal and dual LPs, exact rational identities, complex inputs, local outcome probabilities, and reversible counter simulations. Numerical checks complement rather than replace the proofs. The sparse asymptotic consequence inherits its classical gap from the cited primary source; see [related work](../references/RELATED_WORK.md).

## Remaining boundary

The exact result is a sharp architecture-specific success law. A fully general approximate successful-map trade-off is not established, nor is the cost of exact ground-energy computation or synthesis over a discrete gate set. The coherent bypass is a conditional resource upper bound for supplied minimum energies, not an unconditional ground-state algorithm speedup.
