# From the optimum to circuits

The local optimum is a constructive statement. It specifies a sequence of effective diagonal filters reaching the best permitted heralding probability. It is not an assertion that the optimizing decomposition can always be found cheaply.

## 1. Implementing the optimal local decomposition

Write the diagonal entries of the Hamiltonian as the real function $`H(x)`$ on $`n`$ bits. The dual of the consistent local-marginal linear program gives a decomposition

```math
H(x)-E_k=\sum_{S:\,|S|\le k}g_S(x_S),
\qquad g_S(a)\ge 0.
```

Combine terms on the same support. Let $`\mathcal S`$ be the set of supports with nonzero functions in a chosen optimal decomposition. A classical linear program can find such a decomposition: use nonnegative variables $`g_S(a)`$ for assignments $`a\in\{0,1\}^{|S|}`$, and maximize the free scalar in the identity above. Equality can be imposed coefficient-wise in a Boolean monomial basis through degree $`k`$, because both sides lie in that finite-dimensional function space. The number of table entries available is

```math
L_k=\sum_{j=0}^k\binom{n}{j}2^j.
```

This is polynomial in system size for fixed support cap, but can grow exponentially when that cap grows with the system. The coefficient representation, optimization, and synthesis of rotations are offline costs; the theorem uses an exact optimal decomposition.

For every support, initialize a flag in zero and perform the controlled rotation

```math
|a\rangle|0\rangle
\longmapsto |a\rangle\left(
e^{-\beta g_S(a)}|0\rangle+
\sqrt{1-e^{-2\beta g_S(a)}}|1\rangle\right).
```

The exponential is between zero and one because the local function is nonnegative. Equivalently, the flag receives a rotation about its $`Y`$ axis through the angle $`2\arccos(e^{-\beta g_S(a)})`$. Measure the flag and continue only on zero. Reset it before the next filter. The successful effective Kraus operator on the data is

```math
K_S=\sum_a e^{-\beta g_S(a)}
|a\rangle\langle a|_S\otimes I_{S^c}.
```

All operators commute, and the product on the successful sequence is exactly

```math
K_{\mathrm{loc}}=\prod_{S\in\mathcal S}K_S
=e^{\beta E_k}e^{-\beta H}.
```

No product-formula approximation is required. This fixed sequence attains the upper bound proved for the larger adaptive class.

Here is a direct gate account in an ideal gate model with arbitrary-angle single-qubit rotations, CNOT, and Toffoli gates (a Toffoli may also be decomposed into a constant number of one- and two-qubit gates). For a table on $`j=|S|\ge1`$ bits, perform one equality-controlled flag rotation per assignment. Compute the equality of the data bits to that assignment into a work bit using a chain of Toffoli gates with zero-initialized scratch, rotate the flag conditioned on that bit, then reverse the computation. Each row costs order $`j`$ elementary gates; this supplies an upper bound of order $`j2^j`$ gates for the full table. A constant function needs only an unconditional flag rotation. The scratch is returned to zero before the flag is measured. The same scratch and flag can be reused for the next support.

The resulting per-attempt resource upper bounds are

```math
\begin{aligned}
G_{\mathrm{loc}}&=O\left(\sum_{S\in\mathcal S}(1+|S|)2^{|S|}\right),\\
W_{\mathrm{loc}}&=n+O(k)+1,\\
M_{\mathrm{loc}}&=|\mathcal S|.
\end{aligned}
```

Here gates, width, and flag measurements are counted separately; these are sufficient bounds, not optimal synthesis results. A sequential schedule also gives a depth no greater than the gate count. No clean work register carries quantum information from one measured filter to the next. The decomposition and the real rotation angles are assumed known exactly for the exact-filter assertion.

## 2. A coherent energy accumulator

The support restriction is a restriction on effective Kraus operators, not on the arity of primitive gates. A circuit can use only small primitive gates yet realize a successful filter with effective support on the entire data register.

For the unweighted MaxCut cost on a graph with $`m\ge1`$ edges, let $`q(x)`$ be the integer count of unsatisfied edges:

```math
H(x)=q(x)=\sum_{(i,j)\in E}\mathbf{1}[x_i=x_j],
\qquad E_0=\min_x q(x).
```

Suppose the true minimum energy $`E_0`$ is **supplied or has already been computed offline**. The following coherent circuit realizes the unrestricted optimal norm-one filter.

1. Allocate a zero-initialized counter register with $`b=\lceil\log_2(m+1)\rceil`$ bits, scratch bits and one flag.
2. Reversibly compute the energy count into the counter: $`U_q:|x\rangle|0^b\rangle\mapsto |x\rangle|q(x)\rangle`$.
3. Rotate the flag, conditioned on the counter label. For every attainable counter value $`v`$, its zero-state amplitude is $`e^{-\beta(v-E_0)}`$.
4. Apply the inverse count computation to return all work registers to zero; do not measure the counter.
5. Measure the flag once and accept on zero.

The rotation is a valid unitary on the full counter register: for unattainable labels (in particular those below the true minimum), choose any valid rotation. The action on the initialized registers is

```math
|x\rangle|0^b\rangle|0\rangle
\longmapsto
|x\rangle|0^b\rangle\left(
e^{-\beta(q(x)-E_0)}|0\rangle
+\sqrt{1-e^{-2\beta(q(x)-E_0)}}|1\rangle\right).
```

Consequently the accepted map on an arbitrary input, including one correlated with an untouched reference, has successful Kraus operator

```math
K_{\mathrm{glob}}=e^{\beta E_0}e^{-\beta H}.
```

The coefficient is the unrestricted optimum, regardless of the sum of local term minima.

### Explicit cost of the bypass

For each edge, compute its equality bit using two CNOTs and a NOT, conditionally increment the counter, then undo the equality calculation. A reversible increment from most significant bit to least significant bit toggles each higher bit exactly when the control and all its lower bits are one; a final CNOT toggles the lowest bit. A chain decomposition of each multi-controlled NOT gives order $`b^2`$ gates and order $`b`$ reusable clean scratch per controlled increment. The counter is large enough to avoid overflow on any input string.

Apply a table of at most $`m+1`$ counter-controlled rotations (with arbitrary valid values on unattainable labels). Each equality control can be computed and uncomputed in order $`b`$ gates. Uncomputing the energy count duplicates the counting cost, but resets the coherent workspace before the single measurement. Thus a direct sufficient resource bound is

```math
G_{\mathrm{glob}}=O\bigl(mb^2+(m+1)b\bigr),
\qquad W_{\mathrm{glob}}=n+O(b)+1,
\qquad M_{\mathrm{glob}}=1.
```

There is no assumed QRAM or free energy-evaluation oracle. The graph and the rotation table are compiled into the circuit, with their classical generation and the cost of obtaining the exact minimum included as offline requirements. The resource bound is for one ideal attempt, with arbitrary-angle rotations. It does not claim exact finite synthesis over a discrete fault-tolerant gate set, negligible routing cost, or a particular optimal depth.

For the complete-graph cost divided by $`n`$, one can instead count the Hamming weight $`w(x)`$ using the same reversible controlled increments. The energy is then

```math
H(x)=\frac{\binom{w(x)}{2}+\binom{n-w(x)}{2}}{n}.
```

It is minimized at the nearest integers to half the system size. The count and the rotation table each use at most $`n+1`$ labels; in this family the optimal filter needs only order $`n\log^2(n+1)`$ ideal gates and order $`\log(n+1)`$ clean work bits plus the flag.

The coherent accumulator deliberately preserves energy information until the flag has been rotated. This violates the measured local instrument model even though the arithmetic can be built from bounded-arity gates. On the sparse gap families, its success probability divided by the optimum local success probability is exponentially large at fixed positive inverse temperature. That is a comparison of heralding probabilities, not a claim of a speedup for discovering a ground state.

## 3. A bounded-depth extension for reversible data permutations

One can permit restricted basis changes without losing the local-marginal proof. Consider a protocol that interleaves the measured diagonal instruments with data-register reversible basis permutations. Along every successful history, the total permutation depth is at most $`D`$, measured in parallel layers of disjoint one- or two-bit reversible permutation gates. The permutations may depend on earlier classical outcomes; there is still no persistent quantum workspace. This extension does **not** cover general nonmonomial unitaries built from small gates.

At a fixed history preceding a local diagonal stage, let $`\pi`$ be the accumulated data permutation. On the original input string, the multiplier at the next stage is the local diagonal function evaluated at the permuted string. If the instrument has common support $`S`$, this pulled-back function depends on the union of the backward dependencies of the bits in that support.

Each layer can at most double the number of dependencies of an output bit. Thus a stage whose current support contains at most $`k`$ bits has pulled-back support at most

```math
\ell=\min\{n,k2^D\}.
```

For a given refined branch, the resulting Kraus operator is a product of pulled-back diagonal functions times its final basis permutation. Every nonzero accepted Kraus operator of the exact map must be a scalar times the invertible diagonal filter. Hence every multiplier on such a branch is nonzero at every input string, and the final permutation must be the identity: any other permutation changes at least one basis label.

The pulled-back instrument at each relevant node still obeys the pointwise completeness inequality, because it is the original inequality evaluated at the permuted input. It has common support of size at most $`\ell`$ for all refined outcomes of that node. The virtual-log-mass argument therefore applies with any consistent marginal system through support size $`\ell`$. Nodes not lying on a nonzero successful leaf may be discarded from the successful tree with the completeness inequality retained. In this larger architecture, the success coefficient obeys

```math
c\le e^{2\beta E_\ell}.
```

This is an upper bound, not a general achievability claim at the enlarged support using depth $`D`$. In particular it does not identify the full cost of implementing arbitrary effective supports by shallow permutations. If constant-factor relative success requires system-size effective support, then the condition on the enlarged support gives a depth obstruction when the original support remains small. The obstruction refers to reversible dependency depth and does not carry over automatically to arbitrary quantum circuits.

## 4. What a successful attempt supplies

For either exact construction, the success probability on a normalized density matrix is the corresponding coefficient times

```math
\mathrm{Tr}(e^{-2\beta H}\rho).
```

Success supplies the correct normalized imaginary-time update, preserving the required data-reference coherences. If the input can be freshly prepared after every failure, independent repeats require the reciprocal of this probability many attempts in expectation, and all attempts consume resources. An arbitrary unknown input cannot simply be copied for retries; in that setting the theorem describes a heralded instrument for one supplied input.

The unrestricted global success probability may itself be very small, for example when imaginary time is large and the initial ground-subspace weight is tiny. Neither the local theorem nor the coherent bypass provides a generic complexity guarantee for classical optimization, unknown-ground-energy estimation, or preparation from an arbitrary initial state.

