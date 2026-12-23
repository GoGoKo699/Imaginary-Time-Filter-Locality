# Finite verification

From the repository root, run:

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/verify_locality.py
python3 verification/check_accuracy.py
```

The main script needs Python 3.10 or newer, NumPy, and SciPy with the HiGHS linear-programming solver. The suite was run with NumPy 2.3.5 and SciPy 1.17.0. It does not use a quantum SDK or remote services. Randomized cases use a fixed seed.

The suite checks:

- 28 complete-graph instances, from two to eight qubits and every support cutoff from two through the system size. Independently formulated LPs minimize the energy over consistent normalized local marginals and maximize a nonnegative local decomposition of the energy above a constant. Both agree with the closed-form optimum.
- An exchangeable balanced distribution supplies the matching feasible local marginals. Exact rational arithmetic checks its consistency and objective. An explicit sum of shifted subset energies supplies the matching nonnegative local decomposition; every computational-basis configuration is checked using rational arithmetic.
- Four inverse temperatures per complete-graph instance give 112 comparisons of the local and global heralding probabilities and normalized conditional targets on complex input states. Nine further signed local Hamiltonians test the primal/dual equality and numerical certificate outside the complete-graph family.
- 1,000 seeded local-instrument examples check the virtual-mass Jensen inequality, including subnormalized outcome probabilities and zeros. A triangle with perfectly anticorrelated pair marginals demonstrates why an identically zero successful leaf cannot be assigned zero virtual mass in the inconsistent-marginal argument.
- Fifteen finite coherent-accumulator cases simulate count computation, a single flag rotation, and count uncomputation on a complex input. The accepted amplitudes agree with the globally normalized imaginary-time filter, and the work register returns to zero.

- Twenty finite branchwise relative-log filters test the nonzero-transcript virtual-mass accounting and acceptance bound. Forty-eight symmetric polynomial cases test the fixed-width interpolation bound with rational arithmetic.
- One hundred small reversible circuits test the effective support cap through exact truth tables.

The conditional accuracy tests in [check_accuracy.py](check_accuracy.py) independently reconstruct the balanced local moments from signed product laws. They compare the exact worst-case distortion against density matrices, evaluate every basis probability gain and check a successful map containing a singular outcome. They use an absolute tolerance of 2e-12 for floating-point comparisons and exact fractions for the moments. The final line reports the tested widths and cases.

For the main suite the expected final line is `All finite locality-filter checks passed.` Small floating-point tolerances apply to the numerical LP solutions and amplitude comparisons, not to rational complete-graph identities.

These checks are finite consistency and implementation tests. They do not prove the general adaptive-protocol converse, certify a scalable LP algorithm, test the asymptotic sparse-graph hierarchy gap, turn ideal rotations into exact discrete-gate implementations, or establish a result for approximate conditional output or arbitrary coherent circuits.
