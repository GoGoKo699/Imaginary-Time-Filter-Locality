# Imaginary-Time-Filter-Locality

**How much heralding probability must be sacrificed when an imaginary-time filter is implemented by adaptive, individually measured local operations?**

Imaginary-time evolution suppresses the amplitudes of high-energy configurations. Even when a Hamiltonian is diagonal, implementing the exponential as a sequence of separately heralded local contractions can be much less successful than implementing the same exponential coherently and heralding once. The loss is not necessarily a consequence of an inefficient decomposition.

## The result

Let $`H`$ be a known finite real diagonal Hamiltonian expressible as a sum of functions on at most $`k`$ data bits. The task at finite imaginary time $`\beta>0`$ is to realize a successful quantum operation proportional to the ideal filter on every input, including inputs entangled with a reference:

```math
F_\beta=e^{-\beta H},\qquad
\mathcal S(\rho)=c F_\beta\rho F_\beta.
```

At each stage, an instrument may have arbitrary diagonal Kraus outcomes with common effective support on at most $`k`$ bits. It may use and measure or discard local auxiliary registers, retain unlimited classical records, adapt to previous outcomes, and accept multiple terminating transcripts. It may not carry coherent auxiliary information between stages or apply general data basis changes.

Let $`E_0`$ be the true minimum of the energy function, and let $`E_k`$ be the minimum expectation over all normalized, mutually consistent probability marginals of at most $`k`$ bits. Such marginals need not extend to a joint distribution. Then the sharp optimum is

```math
c_{\max}=e^{2\beta E_k},
\qquad
\frac{p_k(\rho)}{p_{\mathrm{global}}(\rho)}
=e^{-2\beta(E_0-E_k)}.
```

The unrestricted benchmark is the norm-one contraction $`e^{\beta E_0}F_\beta`$. The ratio is independent of the input. A classical linear-programming dual gives an attaining sum of nonnegative local functions; a virtual probability mass formed from local expected logarithms upper-bounds **every** adaptive measured strategy in the architecture. In particular, recovering from intermediate outcomes or accepting many transcripts cannot improve the exact optimum.

## A concrete example

Consider a triangle of unit-strength pair interactions, with energy equal to the number of equal-bit edges. The ground energy is one, but perfectly anticorrelated pair marginals with uniform single-bit marginals give $`E_2=0`$. All these local distributions agree on overlaps even though no joint bit string makes all three edges unequal. Thus the best exact two-bit measured protocol has success probability smaller than the unrestricted filter by the factor $`e^{-2\beta}`$, regardless of input.

The complete-graph family has an explicit formula at every support width. Bounded-degree graph families from classical integrality-gap theory give an exponentially small relative success probability even for a polynomially growing support cap. A coherent count-and-uncompute circuit with logarithmic clean workspace and one success flag bypasses this restriction for the graph energies, if the ground energy is supplied.

## Research map

| Page | Content |
| --- | --- |
| [Science overview](science/README.md) | Main theorem, consequences, open boundary |
| [Model](science/model.md) | Exact task, effective support, and local-marginal relaxation |
| [Optimal normalization](science/optimal-normalization.md) | Adaptive converse and matching construction |
| [Frustration](science/frustration.md) | Complete-graph formula and sparse bounded-degree separation |
| [Implementation](science/implementation.md) | Local flag circuits, coherent workspace bypass, reversible depth extension |
| [Accuracy and scope](science/robustness.md) | Relative-log error bound and limitations of the exact proof |
| [Related work](references/RELATED_WORK.md) | Scientific attribution and differences from existing methods |
| [Verification](verification/README.md) | Reproducible finite LP, probability, and circuit checks |
| [Learning route](learning/README.md) | Educational anchor, worked triangle, and 30 ordered milestones |

## Scope and open question

Effective support is not the arity of elementary gates. The converse is not a lower bound on arbitrary coherent circuits, approximate conditional-state preparation, or the runtime of finding a ground state. In particular the exactness assumption cannot simply be removed: approximate accepted maps need not have rank-one Choi matrices, and individual accepted branches may have zeros. We prove a restricted branchwise relative-log magnitude bound; the uniform approximate-map frontier remains unresolved.

**Open question.** Does an exponential relative heralding penalty survive when exact equality of the accepted map is replaced by a uniformly accurate approximate filter, without imposing a branchwise relative-log promise?

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
