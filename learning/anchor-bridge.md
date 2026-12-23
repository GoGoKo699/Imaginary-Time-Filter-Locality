# From quantum operations to imaginary-time filtering

## Educational anchor

John Watrous, *The Theory of Quantum Information*, Cambridge University Press (2018). [Author-hosted 2018 pre-publication copy](https://jhwatrous.github.io/TQI.pdf) (verified section numbering; the linked copy identifies itself as a draft, not the final typeset book). The following sections provide the necessary foundations:

| Sections | Connection to this project |
| --- | --- |
| 1.1.3 | Spectral and singular-value decompositions; the operator norm that bounds every successful Kraus operator. |
| 1.2.1–1.2.3 | Convexity, probability, and conic optimization: expectation of logarithms, averaging, and the role of finite-dimensional optimization and duality. |
| 2.1.1–2.1.3 | Registers, density operators, tensor factors, reductions, and reference-entangled inputs. |
| 2.2.1–2.2.2 | Complete positivity, representations of maps by Kraus operators and Choi matrices. |
| 2.3.1–2.3.2 | Measurement outcomes, probabilities, and the distinction between an outcome-selected state and an unconditional output. |
| 3.1.1 | State discrimination and the change in probability of a measurement event under a trace-distance bound. |

Watrous develops the general quantum-information framework. He does not derive this project's particular local-marginal normalization law. The diagonal imaginary-time task, finite linear program, adaptive log-weight argument, and graph applications are supplied in the linked science pages.

## Translate the notation

A classical register value is here a bit string $`x\in\{0,1\}^n`$. We use $`|x\rangle`$ for its standard basis vector and $`\rho`$ for a normalized density operator. An orthogonal projector onto a local bit pattern $`a`$ on sites $`S`$ acts diagonally: its entry is the indicator $`\mathbf{1}[x_S=a]`$. Thus an energy function $`H(x)`$ is identified with a diagonal operator. With finite positive $`\beta`$ (or the trivial identity case at zero), the filter $`F_\beta=e^{-\beta H}`$, abbreviated $`F`$, multiplies each basis amplitude by $`e^{-\beta H(x)}`$.

Watrous's notation for an adjoint is $`A^*`$; we write $`A^\dagger`$. A measurement outcome with Kraus operator $`K`$ produces the unnormalized state $`K\rho K^\dagger`$, whose trace is the probability of seeing that outcome. If $`K^\dagger K\preceq I`$, it can be completed with other outcomes into a trace-preserving operation. A successful map is not in general a channel: it is completely positive and trace nonincreasing.

## Worked example: a frustrated triangle

Take three bits and a triangle of antiferromagnetic interactions. Using unit edge weights, define

```math
H(x)=\mathbf{1}[x_1=x_2]+\mathbf{1}[x_2=x_3]+\mathbf{1}[x_1=x_3].
```

Each edge wants different endpoint bits. For instance $`x=001`$ has one equal pair, giving energy one. The strings $`000`$ and $`111`$ have all three pairs equal, giving energy three. These are the only two possible energy values: it is impossible to make every pair different on a triangle. The global minimum is $`E_0=1`$.

Now suppose a permitted measured filter can depend on at most two data bits at a time. Each edge term can be filtered with a fresh success flag by the norm-one diagonal operator $`K_{ij}=e^{-\beta\mathbf{1}[x_i=x_j]}`$. Only when all three flags signal success is the complete attempt accepted. The product equals $`F`$. Each local term has minimum zero, so this construction has normalization coefficient one.

Could a clever adaptive sequence do better? The pair relaxation permits each edge's probability distribution to place weight one-half on each of its two unequal assignments. All one-bit marginals are uniform and agree on the intersections. These distributions are nevertheless not the pair marginals of any one joint distribution: a joint draw would have three unequal pairs with probability one, which no string can realize. The relaxed minimum is $`E_2=0`$, and nonnegativity shows it cannot be lower.

The general [optimal-normalization theorem](../science/optimal-normalization.md) says that the largest coefficient of the successful map $`cF\rho F`$ in the allowed measured architecture is

```math
c_{\mathrm{local}}=e^{2\beta E_2}=1.
```

An unrestricted coherent implementation instead uses the single norm-one contraction $`e^{\beta E_0}F`$ and has coefficient $`e^{2\beta}`$. For any fixed normalized input the ratio of these heralding probabilities is $`e^{-2\beta}`$. This is a ratio of probabilities, not a ratio of amplitudes.

For a concrete input consider the uniform superposition of all eight strings. Because six strings have energy one and two have energy three, its probabilities are

```math
p_{\mathrm{local}}=\frac{6e^{-2\beta}+2e^{-6\beta}}8,
\qquad
p_{\mathrm{global}}=\frac{6+2e^{-4\beta}}8.
```

Conditioned on success the output state is the same in both cases: each amplitude acquires the prescribed factor, and both resulting state vectors are then normalized. The difference is the fraction of attempts that succeed. Measuring the data in the computational basis is not an allowed shortcut; it generally loses the input coherences that the target filter preserves. Nor is the ratio alone a total runtime measurement: failed attempts may require input preparation, and the coherent scheme has its own cost.

## Bring the example to the general theorem

The pair distributions above illustrate how to replace a single joint probability distribution by overlapping local distributions. For general support size $`k`$, enforce agreement on every overlap and minimize the resulting expectation of the known energy function. This is a linear program; its minimum $`E_k`$ can be below the actual global minimum $`E_0`$.

The [proof](../science/optimal-normalization.md) does more than compare a few decompositions. It uses linear-program duality to obtain an attaining sum of nonnegative local functions. Then, for *any* adaptive measured protocol, it assigns a virtual multiplicative weight to every local outcome by taking an expected logarithm of its squared amplitude. Convexity bounds the sum of these weights by one at every node. Exactness of the final map forces each nonzero accepted history to be proportional to the same filter, so its virtual weight determines its contribution to the coefficient. This rules out improved normalization even when measurements, adaptation and several accepted histories are allowed.

The [frustration applications](../science/frustration.md) show why such an expectation gap need not remain small as the number of bits grows. The [implementation account](../science/implementation.md) explains how measuring a flag only after a coherent energy computation changes the effective support of an outcome; it cannot be counted as another two-bit measured filter simply because its circuit consists of few-qubit gates.

The [accuracy analysis](../science/robustness.md) also gives a qualified bound for uniformly small branchwise relative-log magnitude errors. This does not assert closeness of phases or apply to arbitrary approximate output states.

## From exact filtering to an output test

Pick two strings of different energies in the triangle, such as 000 and 001. Prepare input amplitudes proportional to $`e^{3\beta}`$ and $`e^\beta`$ respectively. The target multiplies each by the reciprocal factor, so a successful ideal output is the equal plus superposition. Measure first in the string basis on one trial, then in the plus/minus basis on a fresh trial. The ideal probabilities of 000 and minus are one half and zero. The second measurement detects phase and coherence errors invisible to the first.

The [conditional proof](../science/conditional-accuracy.md) applies these tests to every pair and controls the combined error of the accepted leaves. At width two, try evaluating twice the uniform average of the triangle energy minus the average on 000 and 111. It gives $`2(3/2)-3=0`$, the same relaxed energy obtained from anticorrelated pairs. This signed combination of ordinary averages connects state accuracy to the virtual probabilities. The proof supplies the fourth-moment estimate needed to take logarithms safely.

Continue to the [30-milestone map](MILESTONES.md), or consult the science pages for the full statements and proof assumptions.
