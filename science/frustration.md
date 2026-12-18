# Frustration and the size of a filter

This section quantifies the separation between local and unrestricted diagonal filtering. We write $`E_0=\min_x h(x)`$ for the true minimum of the diagonal energy function and $`E_k`$ for its minimum pseudoexpectation over consistent probability marginals on all subsets of at most $`k`$ bits. All comparisons are made at the same inverse imaginary time $`\beta\geq 0`$, for the same exact target $`F_\beta=e^{-\beta H}`$ and the same input density operator $`\rho`$. In the measured/reset diagonal-instrument model, the sharp optimum satisfies

```math
p_k(\rho)=e^{2\beta E_k}\,\mathrm{Tr}(F_\beta\rho F_\beta),\qquad
p_{\mathrm{global}}(\rho)=e^{2\beta E_0}\,\mathrm{Tr}(F_\beta\rho F_\beta).
```

In particular, their ratio is input-independent:

```math
\frac{p_k(\rho)}{p_{\mathrm{global}}(\rho)}
=\exp\big[-2\beta(E_0-E_k)\big].
```

It is the *additive* local-consistency gap in the energy that becomes a multiplicative loss in filtering probability. This comparison allows arbitrary classical adaptivity, arbitrary overlapping subregions of size at most $`k`$, and any number of accepted outcomes; it does not charge the classical preprocessing required to discover an optimal decomposition.

## A complete-graph example with a closed form

Let $`x_i\in\{0,1\}`$ for $`1\leq i\leq n`$, with $`n\geq 2`$, and let

```math
h(x)=\frac1n\sum_{1\leq i\lt j\leq n}\mathbf{1}[x_i=x_j].
```

Every pair prefers opposite values, so these positive interactions cannot all be minimized simultaneously when $`n>2`$. The factor $`1/n`$ makes the total energy extensive. If a string has $`a`$ ones, the number of equal pairs is $`\binom{a}{2}+\binom{n-a}{2}`$. This is minimized by an as-balanced-as-possible string, giving

```math
E_0=\frac{\binom{n}{2}-\lfloor n^2/4\rfloor}{n}.
```

### Exact local-consistency energy

For $`2\leq k\leq n`$, the minimum fraction of equal pairs among assignments to any $`k`$ bits is

```math
q_k=\frac{\binom{k}{2}-\lfloor k^2/4\rfloor}{\binom{k}{2}}
=\begin{cases}
\dfrac{k-2}{2(k-1)}, & k\text{ even},\\[4pt]
\dfrac{k-1}{2k}, & k\text{ odd}.
\end{cases}
```

For any feasible family of local marginals, its expected number of equal pairs within any $`k`$-set is therefore at least $`q_k\binom{k}{2}`$. Sum this inequality over all $`k`$-sets. Each pair appears in $`\binom{n-2}{k-2}`$ sets, and the consistency constraints identify every copy of its expected indicator. Upon dividing by the multiplicity and by $`n`$, we obtain $`E_k\geq (n-1)q_k/2`$.

To attain the bound, assign every $`k`$-set the same exchangeable distribution, uniform on all strings of the most balanced Hamming weights. For odd $`k`$, include both the lower and upper balanced weights equally. On each smaller subset use the restriction of this distribution to as many coordinates as the subset contains. Exchangeability makes all restrictions on overlapping sets agree; a global probability distribution on all $`n`$ bits is not required. Every pair now has equal-bit probability precisely $`q_k`$. Hence

```math
E_k=\frac{n-1}{2}q_k
=\begin{cases}
\dfrac{(n-1)(k-2)}{4(k-1)},& k\text{ even},\\[4pt]
\dfrac{(n-1)(k-1)}{4k},& k\text{ odd}.
\end{cases}
```

For this example there is also a direct attaining decomposition, without solving a general linear program. Let $`m_k=\binom{k}{2}-\lfloor k^2/4\rfloor`$ and, for every $`k`$-set $`S`$, put

```math
g_S(x_S)=\frac{\sum_{\{i,j\}\subseteq S}\mathbf{1}[x_i=x_j]-m_k}
{n\binom{n-2}{k-2}}\geq 0.
```

Summing over all such $`S`$ gives exactly $`h-E_k`$. The local norm-one success factors $`e^{-\beta g_S}`$ thus attain $`p_k`$. This argument prices filter width, not the number of all $`k`$-sets that are used in this explicit construction.

### Consequence for measured/reset filtering

For even $`n`$, the gap is especially simple:

```math
E_0-E_k=\begin{cases}
\dfrac{n-k}{4(k-1)},& k\text{ even},\\[4pt]
\dfrac{n-k-1}{4k},& k\text{ odd}.
\end{cases}
```

For example, at $`n=8`$, the sequence $`E_k`$ for $`k=2,3,4,5,6,7,8`$ is $`0,\,7/6,\,7/6,\,7/5,\,7/5,\,3/2,\,3/2`$, whereas $`E_0=3/2`$. The ratio of success probabilities at $`k=2`$ and $`\beta=1`$ is $`e^{-3}`$. At any fixed positive $`\beta`$ and fixed $`k`$, the ratio on this family decreases exponentially in $`n`$; when $`k=o(n)`$, it tends to zero. To bound the ratio below by any fixed positive constant as $`n\to\infty`$ at fixed $`\beta>0`$, width of order $`n`$ is necessary. At $`\beta=0`$ no such overhead occurs. These are statements about the exact postselection probability, not the runtime of an algorithm for known-input ground-state search.

## Sparse bounded-degree interactions

The complete graph is transparent but not required for a large overhead. The following consequence of established classical integrality-gap theory gives a family with bounded degree and bounded interaction strength.

**Classical input.** Charikar, Makarychev and Makarychev, *Integrality Gaps for Sherali–Adams Relaxations* (STOC 2009), [primary paper](https://konstantin.makarychev.net/pdf/sa-final.pdf), Theorems 3.1, 5.2 and 5.3. For each fixed small $`\epsilon>0`$, their MaxCut construction gives a bounded-degree graph family on $`n`$ vertices, with $`|E|=\Theta(n)`$, such that the true cut fraction is at most $`1/2+\epsilon/6`$. A consistent local cut solution achieves edge cut fraction at least $`1-\epsilon/6`$ for a polynomial number of levels. More explicitly, their proof takes $`r=n^\gamma`$ (up to integer rounding) for some constant $`\gamma>0`$ and local metric embeddings on sets of size $`2(r+3)`$. Theorem 3.1 uses local random-hyperplane distributions on up to $`2r+3`$ vertices; Lemma 2.1 relates these consistent local distributions to the hierarchy on cut variables. We use subsets of at most $`2r+3`$ vertices, not an identification of their edge-variable hierarchy level with our vertex support $`k`$.

For clarity on the consistency: the sign of an isotropic Gaussian projection of each embedded vertex selects its side of the hyperplane. Since all vectors lie on the same centered sphere, their pairwise distances determine their Gram matrix and hence the joint law of these signs. Restricting to a subset preserves that law, independently of the larger embedding. This gives the binary marginals required in the filter theorem, not merely pairwise fractional cut values. The graph in the integrality-gap proof is obtained from a random fixed-degree regular graph by removing $`o(n)`$ edges, so its edge count is extensive. These classical constructions and their integrality gap are inherited results.

Now convert the graph to a diagonal qubit Hamiltonian with unit-strength two-bit edge penalties:

```math
h_G(x)=\sum_{\{i,j\}\in E}\mathbf{1}[x_i=x_j].
```

The minimum energy equals $`|E|`$ minus the maximum cut. The above local family gives a feasible point for every $`2\leq k\leq 2r+3`$, so

```math
E_0\geq (1/2-\epsilon/6)|E|,\qquad
E_k\leq (\epsilon/6)|E|.
```

In particular,

```math
E_0-E_k\geq (1/2-\epsilon/3)|E|,
\qquad
\frac{p_k(\rho)}{p_{\mathrm{global}}(\rho)}
\leq e^{-2\beta(1/2-\epsilon/3)|E|}.
```

Thus, for each such fixed gap parameter and fixed $`\beta>0`$, even polynomially growing effective support $`k\leq 2\lfloor n^\gamma\rfloor+3`$ can leave an exponentially small success ratio, on a Hamiltonian with bounded degree and bounded two-bit coupling strengths. The exponent $`\gamma`$ depends on the chosen classical construction; it is not a claim for arbitrary polynomial support or all graphs.

## What the example shows

The new operational implication is the conversion of these local-consistency gaps into a sharp probability loss for an entire class of adaptive, exact diagonal quantum instruments. The classical integrality-gap proofs do not themselves discuss quantum success probabilities. Conversely, the example is not a circuit lower bound for general quantum imaginary-time evolution. A coherent circuit may compute the integer-valued energy into a logarithmic-size register, apply a controlled attenuation using its accumulated value, and uncompute the register before postselecting once. If $`E_0`$ is known, a single such global effective filter attains the unrestricted normalization. This uses information distributed over the data coherently and is not an allowed local measured/reset instrument. Knowing the ground energy may also require expensive classical preprocessing. The probability separation must therefore be kept distinct from an unconditional gate-count or optimization-speedup claim.
