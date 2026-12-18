"""Deterministic finite checks for exact heralded diagonal filtering.

The general optimality theorems are analytical, not consequences of these
experiments. The two LP formulations below are intentionally independent.
"""
from fractions import Fraction
from itertools import combinations
from math import comb

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, dok_matrix

TOL = 1e-8
RNG = np.random.default_rng(20261218)


def assignments(n):
    return np.arange(1 << n, dtype=np.int64)


def local_words(n, support):
    x = assignments(n)
    return sum((((x >> q) & 1) << j for j, q in enumerate(support)),
               start=np.zeros(len(x), dtype=np.int64))


def all_supports(n, k):
    return [S for s in range(k + 1) for S in combinations(range(n), s)]


def edge_terms(n, edges, scale=1):
    return {tuple(sorted(edge)): np.array([scale, 0, 0, scale], dtype=float)
            for edge in edges}


def energies(n, terms):
    return sum((values[local_words(n, support)]
                for support, values in terms.items()),
               start=np.zeros(1 << n))


def direct_local_marginal_primal(n, k, terms):
    """Minimize over explicitly normalized, consistent local distributions.

    The LP variables are mu_S(a) for all |S| <= k (including empty S).
    Immediate-deletion consistency implies consistency for all inclusions.
    No primal constraints are obtained from the certificate LP.
    """
    ss = all_supports(n, k)
    index = {}
    pos = 0
    for S in ss:
        d = 1 << len(S)
        index[S] = np.arange(pos, pos + d)
        pos += d
    objective = np.zeros(pos)
    for S, values in terms.items():
        objective[index[S]] += values

    rows, cols, data, targets = [0], [0], [1.0], [1.0]
    row = 1
    for S in ss[1:]:
        for j in range(len(S)):
            T = S[:j] + S[j + 1:]
            for b in range(1 << len(T)):
                # Insert one bit, zero or one, at coordinate j.
                low, high = b & ((1 << j) - 1), b >> j
                a0 = low | (high << (j + 1))
                a1 = a0 | (1 << j)
                rows.extend((row, row, row))
                cols.extend((index[S][a0], index[S][a1], index[T][b]))
                data.extend((1.0, 1.0, -1.0))
                targets.append(0.0)
                row += 1

    eq = coo_matrix((data, (rows, cols)), shape=(row, pos)).tocsr()
    res = linprog(objective, A_eq=eq, b_eq=targets, bounds=(0, None),
                  method="highs")
    assert res.success, res.message
    assert np.max(np.abs(eq @ res.x - targets)) < TOL
    assert np.min(res.x) >= -TOL
    marginals = {S: res.x[idx] for S, idx in index.items()}
    assert all(abs(mu.sum() - 1.0) < TOL for mu in marginals.values())
    return float(res.fun), marginals


def nonnegative_decomposition_dual(n, k, h):
    """Maximize e subject to H(x) = e + sum_{|S|=k} g_S(x_S), g>=0.

    Supports of exactly size k suffice since smaller-support nonnegative
    functions can be extended trivially. This LP uses the full energy
    table and independent pointwise decomposition constraints.
    """
    ss = list(combinations(range(n), k))
    M = dok_matrix((1 << n, 1 + len(ss) * (1 << k)))
    M[:, 0] = 1
    for i, S in enumerate(ss):
        for row, a in enumerate(local_words(n, S)):
            M[row, 1 + i * (1 << k) + int(a)] = 1
    c = np.zeros(M.shape[1])
    c[0] = -1
    eq = M.tocsr()
    res = linprog(c, A_eq=eq, b_eq=h,
                  bounds=[(None, None)] + [(0, None)] * (M.shape[1] - 1),
                  method="highs")
    assert res.success, res.message
    assert np.max(np.abs(eq @ res.x - h)) < TOL
    assert np.min(res.x[1:]) >= -TOL
    cert = {S: res.x[1 + i * (1 << k):1 + (i + 1) * (1 << k)]
            for i, S in enumerate(ss)}
    return float(res.x[0]), cert


def complete_energy(k):
    """Normalized by n in the n-vertex case; exact rational result."""
    return Fraction(comb(k, 2) - k * k // 4, k)


def complete_relaxation(n, k):
    """E_k = (n-1)/2 * (1 - floor(k^2/4)/C(k,2))."""
    return Fraction(n - 1, 2) * (1 - Fraction(k * k // 4, comb(k, 2)))


def constructive_complete_certificate(n, k):
    """Explicit nonnegative g_S based on k-subset energy above its minimum."""
    denom = n * comb(n - 2, k - 2)
    min_eq = comb(k, 2) - k * k // 4
    table = []
    for a in range(1 << k):
        r = a.bit_count()
        eq = comb(r, 2) + comb(k - r, 2)
        table.append(Fraction(eq - min_eq, denom))
    assert all(v >= 0 for v in table)
    return {S: tuple(table) for S in combinations(range(n), k)}


def balanced_marginal(k, s):
    """Uniform balanced k-bit assignments, restricted to first s bits."""
    balanced = [a for a in range(1 << k)
                if a.bit_count() in {k // 2, (k + 1) // 2}]
    counts = [0] * (1 << s)
    for a in balanced:
        counts[a & ((1 << s) - 1)] += 1
    return tuple(Fraction(c, len(balanced)) for c in counts)


def assert_balanced_primal(n, k):
    # Exchangeability reduces all marginal constraints to one per size.
    for s in range(k + 1):
        mu = balanced_marginal(k, s)
        assert sum(mu) == 1 and min(mu) >= 0
        if s:
            smaller = balanced_marginal(k, s - 1)
            for b, p in enumerate(smaller):
                assert mu[b] + mu[b | (1 << (s - 1))] == p
    mu2 = balanced_marginal(k, 2)
    assert Fraction(comb(n, 2), n) * (mu2[0] + mu2[3]) == complete_relaxation(n, k)


def random_state(n):
    psi = RNG.normal(size=1 << n) + 1j * RNG.normal(size=1 << n)
    return psi / np.linalg.norm(psi)


def check_filter_ratio(n, e, g, h, beta):
    """Check actual all-success diagonal amplitudes and input-independent ratio."""
    psi = random_state(n)
    total = np.ones(1 << n)
    for S, v in g.items():
        values = np.asarray(v, dtype=float)
        assert np.min(values) >= -TOL
        total *= np.exp(-beta * values[local_words(n, S)])
    optimum = np.exp(-beta * (h - e))
    global_amp = np.exp(-beta * (h - float(min(h))))
    np.testing.assert_allclose(total, optimum, atol=TOL, rtol=TOL)
    assert float(np.max(total)) <= 1 + TOL
    ratio = np.linalg.norm(total * psi) ** 2 / np.linalg.norm(global_amp * psi) ** 2
    expected = np.exp(-2 * beta * (float(min(h)) - e))
    assert abs(ratio - expected) < TOL
    # Equality of normalized conditional pure targets for complex input.
    np.testing.assert_allclose(
        total * psi / np.linalg.norm(total * psi),
        global_amp * psi / np.linalg.norm(global_amp * psi), atol=TOL, rtol=TOL)


def check_complete_graphs():
    checks = 0
    for n in range(2, 9):
        edges = list(combinations(range(n), 2))
        terms = edge_terms(n, edges, scale=1 / n)
        h = energies(n, terms)
        exact_h = [Fraction(comb(x.bit_count(), 2) + comb(n - x.bit_count(), 2), n)
                   for x in range(1 << n)]
        assert min(exact_h) == complete_energy(n)
        for k in range(2, n + 1):
            target = complete_relaxation(n, k)
            assert_balanced_primal(n, k)
            p, _ = direct_local_marginal_primal(n, k, terms)
            d, _ = nonnegative_decomposition_dual(n, k, h)
            assert abs(p - float(target)) < TOL and abs(d - float(target)) < TOL
            g = constructive_complete_certificate(n, k)
            # Exact arithmetic checks the constructive certificate pointwise.
            for x, hval in enumerate(exact_h):
                partial = sum(table[sum(((x >> q) & 1) << j
                                        for j, q in enumerate(S))]
                              for S, table in g.items())
                assert target + partial == hval
            gap = min(exact_h) - target
            if n % 2 == 0:
                formula = (Fraction(n - k, 4 * (k - 1)) if k % 2 == 0
                           else Fraction(n - k - 1, 4 * k))
                assert gap == formula
            assert gap >= 0
            for beta in (0., .125, .7, 2.):
                check_filter_ratio(n, float(target), g, h, beta)
            print(f"complete n={n}, k={k}: primal={p:.10f}, dual={d:.10f}, gap={gap}")
            checks += 1
    assert checks == 28
    print(f"PASS: {checks} complete-graph cases; exact balanced primal and constructive certificates; 112 ratio/target checks.")


def check_generic_lps():
    """Additional independent LP comparisons beyond the complete graph."""
    count = 0
    for n, k in ((4, 2), (5, 2), (5, 3)):
        for _ in range(3):
            terms = {}
            for s in range(1, k + 1):
                for S in combinations(range(n), s):
                    if RNG.random() < 0.7:
                        terms[S] = RNG.integers(-2, 4, size=1 << s).astype(float)
            h = energies(n, terms)
            p, _ = direct_local_marginal_primal(n, k, terms)
            d, cert = nonnegative_decomposition_dual(n, k, h)
            assert abs(p - d) < TOL
            assert p <= min(h) + TOL
            check_filter_ratio(n, d, cert, h, .23)
            count += 1
    print(f"PASS: {count} generic signed local Hamiltonians, primal/dual agreement and finite-filter ratio.")


def virtual_weights(mu, probs):
    """Jensen mass exp(sum_a mu(a) log prob(j|a)), omitting mu(a)=0."""
    active = np.asarray(mu) > 0
    assert np.any(active)
    active_probs = np.asarray(probs)[:, active]
    weights = np.zeros(active_probs.shape[0])
    nonzero = (active_probs > 0).all(axis=1)
    weights[nonzero] = np.exp(np.log(active_probs[nonzero]) @ np.asarray(mu)[active])
    return weights


def check_virtual_mass():
    for _ in range(1000):
        mu = RNG.dirichlet(np.ones(8))
        mu[RNG.random(8) < .25] = 0
        if not np.any(mu):
            mu[0] = 1
        mu /= mu.sum()
        probs = RNG.dirichlet(np.ones(5), size=8).T
        # Optional zero-probability outcomes / subnormalized instruments.
        probs[RNG.random(probs.shape) < .15] = 0
        probs *= RNG.uniform(.5, 1, size=8)
        weights = virtual_weights(mu, probs)
        assert weights.sum() <= 1 + 1e-12
        assert weights.sum() <= (probs @ mu).sum() + 1e-12
    # Inconsistent pair marginals on a triangle: every pair is opposite.
    # Check virtual mass for projecting onto all three local cut conditions:
    # their product operator is zero, yet the virtual leaf mass is one.
    mu = np.array([0., .5, .5, 0.])
    cut = np.array([0., 1., 1., 0.])
    probs = np.stack((cut, 1 - cut))
    weights = virtual_weights(mu, probs)
    assert np.array_equal(weights, [1., 0.])
    # A separate explicit zero on positive marginal support has mass zero.
    assert virtual_weights(mu, np.array([[1., 1., 0., 1.]]))[0] == 0
    leaf = np.ones(8)
    for S in combinations(range(3), 2):
        leaf *= cut[local_words(3, S)]
    assert np.array_equal(leaf, np.zeros_like(leaf))
    assert weights[0] ** 3 == 1
    print("PASS: 1000 Jensen checks, including zero probabilities and subnormalized instruments; zero-operator/positive-virtual-mass leaf.")


def check_accumulator(n, edges, scale, beta):
    """Simulate reversible modular count, one flag rotation and uncomputation.

    State layout is [computational basis, count register, flag]. All
    operations preserve coherence; the count register begins at zero.
    """
    m = len(edges)
    # ceil(log2(m+1)) uses zero work bits in the empty-graph case.
    width = m.bit_length()
    q_size = 1 << width
    h = energies(n, edge_terms(n, edges, scale))
    e0 = float(min(h))
    psi = random_state(n)
    state = np.zeros((1 << n, q_size, 2), dtype=complex)
    state[:, 0, 0] = psi
    row = np.arange(1 << n)[:, None]
    q = np.arange(q_size)[None, :]

    shifts = [(local_words(n, S) == 0) | (local_words(n, S) == 3)
              for S in edges]
    for shift in shifts:
        state = state[row, (q - shift[:, None]) % q_size, :]
    # On any count giving an impossible energy below E0 (or outside the
    # counter's valid range), choose identity on the flag; no occupied
    # branch ever visits such a value in the rotation.
    for count in range(q_size):
        if count > m or scale * count < e0 - 1e-12:
            assert np.linalg.norm(state[:, count, :]) < 1e-12
            continue
        amplitude = np.exp(-beta * max(0., scale * count - e0))
        c = np.sqrt(max(0., 1.0 - amplitude**2))
        R = np.array([[amplitude, -c], [c, amplitude]])
        np.testing.assert_allclose(R.T @ R, np.eye(2), atol=1e-12)
        state[:, count, :] = state[:, count, :] @ R.T

    for shift in reversed(shifts):
        state = state[row, (q + shift[:, None]) % q_size, :]
    # Flag zero is success, all work is restored, and no relative phase
    # remains on the success amplitudes.
    assert np.linalg.norm(state[:, 1:, :]) < 1e-12
    np.testing.assert_allclose(np.linalg.norm(state), 1., atol=1e-12)
    np.testing.assert_allclose(state[:, 0, 0], np.exp(-beta * (h - e0)) * psi,
                               atol=1e-12, rtol=1e-12)


def check_coherent_bypass():
    graphs = [
        (3, list(combinations(range(3), 2)), 1.),
        (4, list(combinations(range(4), 2)), .25),
        (5, [(i, (i + 1) % 5) for i in range(5)], 1.),
        (5, [(i, i + 1) for i in range(4)], 1.),
        (2, [], 1.),
    ]
    # Count circuit pays for every edge; no graph symmetry is invoked.
    for n, edges, scale in graphs:
        for beta in (0., .3, 1.7):
            check_accumulator(n, edges, scale, beta)
    print("PASS: 15 coherent count/flag/uncompute cases, with work restored and exact successful amplitudes.")



def check_relative_log_filters():
    """A finite nonzero perturbed local branch and its virtual-mass identity."""
    n, k, beta = 6, 3, .7
    e = float(complete_relaxation(n, k))
    h = energies(n, edge_terms(n, list(combinations(range(n), 2)), 1 / n))
    cert = constructive_complete_certificate(n, k)
    mu = np.array(balanced_marginal(k, k), dtype=float)
    C = (k + 1) * (2 * k)**k
    for _ in range(20):
        total_log = np.zeros(1 << n)
        residual = np.zeros(1 << n)
        virtual_log, log_a, Lr = 0., beta * e, 0.
        for S, table in cert.items():
            r = RNG.uniform(-.03, .03, size=1 << k)
            raw = -beta * np.array(table, dtype=float) + r
            shift = float(max(raw))
            log_kraus = raw - shift
            assert max(log_kraus) <= 1e-12
            words = local_words(n, S)
            total_log += log_kraus[words]
            residual += r[words]
            Lr += float(mu @ r)
            log_a -= shift
            virtual_log += float(2 * mu @ log_kraus)
        delta = max(abs(residual))
        np.testing.assert_allclose(total_log, log_a - beta * h + residual, atol=TOL)
        assert abs(virtual_log - (2 * log_a - 2 * beta * e + 2 * Lr)) < TOL
        assert virtual_log <= TOL
        assert abs(Lr) <= C * delta + TOL
        psi = random_state(n)
        actual = np.linalg.norm(np.exp(total_log) * psi)**2
        ideal_global = np.linalg.norm(np.exp(-beta * (h - min(h))) * psi)**2
        # The sharper L(r)-dependent consequence implies the stated bound.
        assert actual / ideal_global <= np.exp(-2 * beta * (min(h) - e) - 2 * Lr + 2 * delta) + TOL
    print("PASS: 20 branchwise relative-log filters, virtual-mass accounting and probability bound.")


def poly_multiply(a, b):
    c = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            c[i + j] += ai * bj
    return c


def poly_evaluate(coeff, x):
    value = Fraction(0)
    for a in reversed(coeff):
        value = x * value + a
    return value


def check_symmetric_interpolation():
    """Verify the symmetric fixed-width bound's ingredients with rationals."""
    for n, k in ((6, 2), (8, 3), (8, 4), (10, 5)):
        grid = [Fraction(2 * j - n, n) for j in range(n + 1)]
        nodes = [min(grid, key=lambda x: abs(x - Fraction(2 * i - k, k)))
                 for i in range(k + 1)]
        assert len(set(nodes)) == k + 1
        assert min(abs(x-y) for x,y in combinations(nodes, 2)) >= Fraction(1, k)
        basis = []
        for i, ti in enumerate(nodes):
            p = [Fraction(1)]
            for j, tj in enumerate(nodes):
                if i != j:
                    p = poly_multiply(p, [-tj/(ti-tj), 1/(ti-tj)])
            assert sum(abs(a) for a in p) <= (2*k)**k
            assert [poly_evaluate(p, x) for x in nodes] == [int(i == j) for j in range(k+1)]
            basis.append(p)

        # Expand t^d as a parity average over all ordered d-tuples.
        # Mask of terms appearing odd times tracks Walsh degree and allows
        # exact counting without storing the n^d tuples themselves.
        moments = [sum(p * (-1 if a.bit_count() % 2 else 1)
                       for a, p in enumerate(balanced_marginal(k, d)))
                   for d in range(k+1)]
        mask_counts = {0: 1}
        t_moments = [Fraction(1)]
        for d in range(1, k+1):
            expanded = {}
            for mask, count in mask_counts.items():
                for bit in range(n):
                    other = mask ^ (1 << bit)
                    expanded[other] = expanded.get(other, 0) + count
            mask_counts = expanded
            t_moments.append(sum(count * moments[mask.bit_count()]
                                 for mask, count in mask_counts.items()) / n**d)
        assert max(abs(v) for v in t_moments) <= 1

        C = (k + 1) * (2*k)**k
        for _ in range(12):
            coeff = [Fraction(int(x)) for x in RNG.integers(-5, 6, size=k+1)]
            reconstructed = [sum(poly_evaluate(coeff, t) * p[j] for t, p in zip(nodes,basis))
                             for j in range(k+1)]
            assert reconstructed == coeff
            norm = max(abs(poly_evaluate(coeff,x)) for x in grid)
            assert sum(abs(a) for a in coeff) <= C * norm
            assert abs(sum(a*b for a,b in zip(coeff,t_moments))) <= C * norm
    print("PASS: 48 rational symmetric-polynomial cases, grid interpolation and pseudoexpectation bound.")


def check_reversible_dependency():
    """Exact truth-table check of support pullback through small-gate depth."""
    n = 8
    base = assignments(n)
    for depth in range(4):
        for _ in range(25):
            values = base.copy()
            for _ in range(depth):
                pairs = RNG.permutation(n).reshape(-1, 2)
                for a, b in pairs:
                    rule = RNG.permutation(4)
                    inp = ((values >> a) & 1) | (((values >> b) & 1) << 1)
                    out = rule[inp]
                    values = ((values & ~((1 << a) | (1 << b)))
                              | ((out & 1) << a) | (((out >> 1) & 1) << b))
            assert np.array_equal(np.sort(values), base)
            k = int(RNG.integers(1, 4))
            support = sorted(RNG.choice(n, size=k, replace=False))
            pulled_word = sum(((values >> a) & 1) << j for j, a in enumerate(support))
            deps = [i for i in range(n)
                    if np.any(pulled_word != pulled_word[base ^ (1 << i)])]
            assert len(deps) <= min(n, k * 2**depth)
            # All values of a pulled-back factor can be recovered from the
            # exact dependency bits alone.
            table = RNG.random(1 << k)
            reduced_input = base & sum(1 << i for i in deps)
            np.testing.assert_array_equal(table[pulled_word], table[pulled_word[reduced_input]])
    print("PASS: 100 reversible-circuit truth tables, pullback equality and dependency support cap.")


def main():
    check_complete_graphs()
    check_generic_lps()
    check_virtual_mass()
    check_coherent_bypass()
    check_relative_log_filters()
    check_symmetric_interpolation()
    check_reversible_dependency()
    print("All finite locality-filter checks passed.")


if __name__ == "__main__":
    main()
