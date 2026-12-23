# Thirty milestones

The project asks for the best success normalization of exact imaginary-time filtering when each measured diagonal operation can depend on only a bounded number of data bits. The 30 understanding targets below follow a prerequisite order.

**Background/preliminaries (M01–M12):** build the local ingredients, then assemble the operation and its classical optimization language. **Narrative/innovation (M13–M30):** derive the achievable normalization and adaptive converse, then connect them to examples, architectural consequences and limitations. Twelve preliminary milestones are sufficient because the necessary quantum-information machinery is concentrated in Watrous's first two chapters; the remaining eighteen follow the new proof and applications.

The references to Watrous are to the [verified educational anchor and bridge](anchor-bridge.md). Dependencies refer to earlier milestone IDs.

## Background/preliminaries

### M01 — Registers and coherent inputs

- **Central question:** What is different about a register in a superposition of bit strings from a random classical bit string?
- **Understanding target:** Distinguish amplitudes, computational-basis probabilities, density-operator entries and coherent superposition; understand why a filter should preserve off-diagonal information.
- **Dependencies:** None.
- **Role and connection:** Establish the input object before considering any operation on part of it.
- **Sources:** Watrous §§2.1.1–2.1.2; [model](../science/model.md), [anchor bridge](anchor-bridge.md).

### M02 — Local diagonal functions

- **Central question:** What does it mean for an energy term or a Kraus operator to depend on only a specified subset of bits?
- **Understanding target:** Read a function of a local bit pattern as a diagonal operator tensored with identity on the complement; distinguish an effective support bound from the number of primitive gates in its implementation.
- **Dependencies:** M01.
- **Role and connection:** Attach a precise meaning to locality without imposing a hardware graph or a gate-count limit.
- **Sources:** Watrous §§1.1.3, 2.1.1; [model](../science/model.md).

### M03 — Imaginary-time amplitudes

- **Central question:** How does a real diagonal energy function define a nonunitary filter?
- **Understanding target:** Explain why positive imaginary time damps high-energy basis amplitudes relative to low-energy amplitudes, and why the filter remains invertible at finite energy and imaginary time.
- **Dependencies:** M01, M02.
- **Role and connection:** Introduce the desired operation independently of how it will be implemented; the filter acts on amplitude rather than directly on a probability distribution.
- **Sources:** Watrous §1.1.3; [model](../science/model.md).

### M04 — Quantum operations for a selected outcome

- **Central question:** How is a successful quantum outcome represented before conditioning on success?
- **Understanding target:** Relate a trace-nonincreasing completely positive map, its Kraus operators, the trace of the unnormalized output and the normalized state after success.
- **Dependencies:** M01.
- **Role and connection:** Supply the mathematical distinction between success probability and quality of the conditional state.
- **Sources:** Watrous §§2.2.1–2.2.2, 2.3.1–2.3.2; [model](../science/model.md).

### M05 — Contractions and physical flags

- **Central question:** When is a desired operator a valid Kraus operator, and how can a measured ancillary flag realize it?
- **Understanding target:** Use the contraction condition that the largest singular value is at most one, explain the complementary failure branch, and distinguish amplitude scale from squared probability scale.
- **Dependencies:** M03, M04.
- **Role and connection:** Connect the spectral properties of a proposed filter to an executable heralded event.
- **Sources:** Watrous §§1.1.3, 2.2.2, 2.3.1; [implementation](../science/implementation.md).

### M06 — Instruments and histories

- **Central question:** What changes when several measurement outcomes are possible and their classical labels influence later operations?
- **Understanding target:** Distinguish a complete instrument, its outcome maps, a transcript of outcomes and the cumulative Kraus product for a refined history; understand that accepted history maps add, not their amplitudes.
- **Dependencies:** M04, M05.
- **Role and connection:** Move from one flagged contraction to a branching measured protocol.
- **Sources:** Watrous §§2.2.2, 2.3.2; [model](../science/model.md).

### M07 — Exact filtering with a reference

- **Central question:** Why specify the whole successful map instead of asking for a correct probability distribution over output strings?
- **Understanding target:** Explain what equality of a completely positive map guarantees on reference-entangled inputs; distinguish exact filtering from measurement and re-preparation, or output-state fidelity for one particular input.
- **Dependencies:** M01, M03, M04.
- **Role and connection:** Identify the universal exactness requirement that fixes the problem rather than allowing weaker substitutes.
- **Sources:** Watrous §§2.1.3, 2.2.1–2.2.2; [model](../science/model.md).

### M08 — Choi rank and Kraus representations

- **Central question:** What does it mean for a completely positive map to have a rank-one Choi matrix?
- **Understanding target:** Understand how a completely positive map determines a positive Choi matrix, how each Kraus operator contributes a positive rank-one term, and why rank one constrains all nonzero terms to the same line.
- **Dependencies:** M04, M07.
- **Role and connection:** Introduce the linear-algebra mechanism later used to constrain every accepted leaf of an adaptive filtering protocol.
- **Sources:** Watrous §2.2.2; [optimal normalization](../science/optimal-normalization.md).

### M09 — Expected logarithms

- **Central question:** When do arithmetic and geometric averages differ, and what does that imply for sums of local probabilities?
- **Understanding target:** Apply the concavity of the logarithm (or weighted arithmetic-geometric mean), understand zero-probability conventions, and distinguish the expectation of a logarithm from the logarithm of an expectation.
- **Dependencies:** M06.
- **Role and connection:** Prepare the multiplicative probability bound that will govern the virtual adaptive histories.
- **Sources:** Watrous §§1.2.1–1.2.2; [optimal normalization](../science/optimal-normalization.md).

### M10 — Marginals and compatibility

- **Central question:** What information about a joint distribution is retained in local marginals?
- **Understanding target:** Obtain marginals by summation, recognize agreement on overlapping subsets, and appreciate that overlap consistency may not imply the existence of a common global distribution.
- **Dependencies:** M01, M02, M09.
- **Role and connection:** Supply the classical analogue of locally accessible data patterns.
- **Sources:** Watrous §§1.2.2, 2.1.3; [model](../science/model.md), [anchor bridge](anchor-bridge.md).

### M11 — Relaxations and their certificates

- **Central question:** Why can minimizing energy over local distributions give a lower bound on minimizing over actual strings?
- **Understanding target:** Relate finite linear constraints, feasible probability vectors, an energy expectation linear in those probabilities and a dual certificate made of a constant plus nonnegative local terms.
- **Dependencies:** M02, M10.
- **Role and connection:** Introduce the optimization language through the difference between a genuine global assignment and a relaxed feasible point.
- **Sources:** Watrous §§1.2.1–1.2.3 for convexity and duality foundations; [optimal normalization](../science/optimal-normalization.md) for the specific finite linear program.

### M12 — The complete filtering problem

- **Central question:** Which parts of the apparatus and output are fixed, and which are optimized?
- **Understanding target:** Assemble the input, finite diagonal Hamiltonian, success coefficient, effective support cap, local measured outcomes, reset flags, classical adaptation and absence of persistent coherent workspace into one resource contract.
- **Dependencies:** M02–M11.
- **Role and connection:** Synthesize the preliminary phase into the task whose achievable and impossible success probabilities will now be derived.
- **Sources:** [model](../science/model.md), [anchor bridge](anchor-bridge.md).

## Narrative/innovation

### M13 — The unrestricted success standard

- **Central question:** What is the best possible success coefficient if a single global filter is allowed?
- **Understanding target:** Use the norm of the diagonal exponential to show why its largest amplitude occurs at a minimum-energy string, and why the optimal squared normalization is determined by that minimum.
- **Dependencies:** M03, M05, M12.
- **Role and connection:** Set a precise unrestricted benchmark for comparison with the local measured architecture.
- **Sources:** [model](../science/model.md), [optimal normalization](../science/optimal-normalization.md).

### M14 — The normalization of a product of local filters

- **Central question:** Why can multiplying valid normalized local filters waste heralding probability when the terms are frustrated?
- **Understanding target:** Relate a decomposition of the total energy to the product of commuting local contractions; explain why normalizing each term separately may underestimate the achievable normalization.
- **Dependencies:** M02, M03, M05, M13.
- **Role and connection:** Show how termwise normalization creates a concrete optimization problem even with exactly diagonal interactions.
- **Sources:** [optimal normalization](../science/optimal-normalization.md), [anchor bridge](anchor-bridge.md).

### M15 — The level-k local-marginal minimum

- **Central question:** How should the best possible local normalization be expressed independently of a chosen term decomposition?
- **Understanding target:** Define the local-marginal minimum through normalized, nonnegative, overlapping consistent marginals or an equivalent linear functional on local patterns; see why it never exceeds the actual minimum energy.
- **Dependencies:** M10, M11, M14.
- **Role and connection:** Identify the classical optimization quantity that will turn out to govern the whole quantum architecture.
- **Sources:** [optimal normalization](../science/optimal-normalization.md).

### M16 — The dual nonnegative local decomposition

- **Central question:** How does the dual of a marginal optimization produce physical ingredients for filtering?
- **Understanding target:** Interpret the dual as the largest constant that can be subtracted so that the remaining energy is a sum of nonnegative functions supported on at most k bits; distinguish this from positivity of the total function alone.
- **Dependencies:** M11, M15.
- **Role and connection:** Convert a classical lower bound on energy into the structure of candidate local measurement operators.
- **Sources:** [optimal normalization](../science/optimal-normalization.md).

### M17 — Attaining the local normalization

- **Central question:** How does a dual-optimal decomposition directly construct a successful protocol?
- **Understanding target:** Explain why exponentiating each nonnegative local term gives a contraction, why the products commute, and how the subtracted constant becomes a single global amplitude factor.
- **Dependencies:** M05, M14, M16.
- **Role and connection:** Prove the achievable side with one measured fresh flag per local term and all accepted successes retained.
- **Sources:** [optimal normalization](../science/optimal-normalization.md), [implementation](../science/implementation.md).

### M18 — Adaptive histories as a tree

- **Central question:** What is the most general class of adaptive measured local protocols that the converse must cover?
- **Understanding target:** Model each transcript node by a local instrument conditioned on prior outcomes, allow varying supports and refined outcomes, and track stopping or rejecting leaves without assuming one fixed factorization.
- **Dependencies:** M06, M12.
- **Role and connection:** Widen the comparison from the constructive product to arbitrary permitted adaptive strategies.
- **Sources:** [model](../science/model.md), [optimal normalization](../science/optimal-normalization.md).

### M19 — Exact success forces a common leaf direction

- **Central question:** Why can several distinct accepted histories not hide different distortions of the target filter?
- **Understanding target:** Use rank-one Choi positivity to show that each nonzero refined successful Kraus product must be a scalar multiple of the exact filter; explain why all accepted scalar weights contribute to the map coefficient.
- **Dependencies:** M07, M08, M18.
- **Role and connection:** Apply the quantum exactness condition to individual classical histories, making a history-by-history converse possible.
- **Sources:** [optimal normalization](../science/optimal-normalization.md).

### M20 — Virtual local outcome weights and conservation

- **Central question:** How can locally consistent distributions assign weights to quantum outcomes even if no global random string exists?
- **Understanding target:** Define the exponential of the local expectation of the log squared Kraus amplitude, handle vanishing factors, and use weighted arithmetic-geometric mean and instrument completeness to show that the sum of child weights is at most one.
- **Dependencies:** M06, M09, M15, M18, M19.
- **Role and connection:** Introduce the novel link between the classical relaxation and the quantum protocol: virtual weights act as a budget at every local decision.
- **Sources:** [optimal normalization](../science/optimal-normalization.md).

### M21 — From local conservation to an adaptive converse

- **Central question:** Why is the sum of the virtual masses of all accepted histories at most one?
- **Understanding target:** Propagate the one-step bound through the tree, use disjoint terminal histories, and extend to countably many terminating leaves; distinguish an all-zero Kraus leaf from a leaf with zero virtual mass.
- **Dependencies:** M18, M20.
- **Role and connection:** Establish the global budget that survives arbitrarily many classical decisions and accepted outcomes.
- **Sources:** [optimal normalization](../science/optimal-normalization.md).

### M22 — Exact optimal-normalization theorem

- **Central question:** How do the achieving construction and the adaptive converse meet at one number?
- **Understanding target:** Express each nonzero accepted leaf's virtual mass through its scalar contribution to the successful map and the relaxed energy; combine the tree budget with an optimal consistent-marginal functional and the dual construction. Derive the local/global success ratio for every input.
- **Dependencies:** M13, M15–M17, M19–M21.
- **Role and connection:** Complete the main theorem and connect its quantum and classical ingredients.
- **Sources:** [optimal normalization](../science/optimal-normalization.md).

### M23 — A single known full-support input

- **Central question:** Does the same obstruction survive if only one known pure input is required to be transformed exactly?
- **Understanding target:** Explain how a pure conditional output forces all accepted leaf vectors onto one line, and why nonzero amplitude on every basis string upgrades that condition to proportional diagonal operators; recognize the importance of the full-support assumption.
- **Dependencies:** M01, M07, M19, M22.
- **Role and connection:** Separate universal map exactness from the strictly scoped known-input extension.
- **Sources:** [optimal normalization](../science/optimal-normalization.md), [robustness and scope](../science/robustness.md).

### M24 — From output tests to a probability bound

- **Central question:** Can output accuracy control success when a branch has zeros?
- **Understanding target:** Use an inverse-weighted pair of strings to bound the squared amplitude mismatch and its linear projection. Explain why a cylinder of zeros removes a leaf from the retained set. Derive the fair-bit fourth-moment estimate and sum the linear terms before taking absolute values. Compare this with the separate relative-log promise.
- **Dependencies:** M19–M23.
- **Role and connection:** Identify exactly which stability claim survives the relaxation of exactness and prepare its symmetric-graph application.
- **Sources:** [conditional accuracy](../science/conditional-accuracy.md), [robustness and scope](../science/robustness.md).

### M25 — Frustration on three bits

- **Central question:** How can every pair locally satisfy the antiferromagnetic preference while the triangle cannot?
- **Understanding target:** Construct the consistent unequal-pair marginals, compute the local and global minima and compare the two heralding probabilities; explain why the conditional states nevertheless coincide.
- **Dependencies:** M14, M15, M22.
- **Role and connection:** Interpret the abstract normalization theorem in a complete, small physical/computational example.
- **Sources:** [anchor bridge](anchor-bridge.md), [frustration](../science/frustration.md).

### M26 — Success and accuracy on complete graphs

- **Central question:** How does the support cap change the probability penalty on a complete antiferromagnetic graph?
- **Understanding target:** Relate a balanced cut on a k-vertex clique to the maximum number of unequal pairs, use symmetry to build compatible marginals, and see how averaging over cliques certifies the matching relaxed minimum. Distinguish fixed-k exponential suppression from growing-k behavior at fixed positive imaginary time; interpolate the exchangeable moments with product tests. Show how shortening the imaginary time attains a linear fractional gain in the trace tolerance.
- **Dependencies:** M15, M16, M22, M24, M25.
- **Role and connection:** Move from the triangle's mechanism to a family with an exact size-dependent formula.
- **Sources:** [frustration](../science/frustration.md), [conditional accuracy](../science/conditional-accuracy.md), [robustness and scope](../science/robustness.md).

### M27 — Sparse graphs and polynomial support

- **Central question:** Can severe local normalization loss persist even when each bit interacts with only a bounded number of others?
- **Understanding target:** Connect a known classical local-marginal integrality gap for bounded-degree MaxCut graphs to an extensive relaxed energy gap; understand why that implies exponentially smaller success at fixed positive imaginary time, even for the stated polynomial support regime.
- **Dependencies:** M15, M22, M26.
- **Role and connection:** Isolate the result's operational consequence from the imported classical gap theorem and avoid relying on dense interactions alone.
- **Sources:** [frustration](../science/frustration.md), including its primary classical source.

### M28 — One coherent flag after reversible energy counting

- **Central question:** Why can keeping an energy register coherent until a single final measurement evade the measured-support penalty?
- **Understanding target:** Follow reversible energy accumulation, a conditional flag rotation referenced to the supplied minimum energy, uncomputation and one final flag measurement; distinguish elementary two-qubit operations from the effective support of the net accepted Kraus operator.
- **Dependencies:** M03, M05, M12, M13, M22.
- **Role and connection:** Exhibit the architectural resource distinction by comparing an explicit coherent bypass with the proven measured architecture.
- **Sources:** [implementation](../science/implementation.md).

### M29 — Reversible permutations and effective support

- **Central question:** How can a finite reversible basis permutation alter the support of later diagonal functions?
- **Understanding target:** Pull an effective diagonal outcome back through a classical reversible circuit; bound its enlarged support by the backward light cone, and recognize that nonzero exact accepted leaves require the net basis permutation to return to the target basis.
- **Dependencies:** M02, M07, M18, M19, M22, M28.
- **Role and connection:** Show which broader circuits can still be brought under a modified support bound without pretending arbitrary quantum basis mixing is diagonal filtering.
- **Sources:** [implementation](../science/implementation.md), [conditional accuracy](../science/conditional-accuracy.md), [robustness and scope](../science/robustness.md).

### M30 — Architectural frontier and scientific scope

- **Central question:** What precisely has been determined about exact and approximate imaginary-time filtering?
- **Understanding target:** Integrate the optimal local normalization, exactness and support assumptions, classical frustration witnesses and coherent bypass; distinguish success probability from per-attempt cost, input preparation, minimum-energy computation, approximate filtering and end-to-end advantage. State the small-error and fixed-width limits of the conditional theorem. Identify the missing control for one specified input.
- **Dependencies:** M12, M22–M29.
- **Role and connection:** Connect marginal consistency to the success cost of accurate quantum measurement.
- **Sources:** [model](../science/model.md), [optimal normalization](../science/optimal-normalization.md), [frustration](../science/frustration.md), [implementation](../science/implementation.md), [robustness and scope](../science/robustness.md).
