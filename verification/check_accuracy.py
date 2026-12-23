"""Finite checks for conditional accuracy under measured local filters."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod

import numpy as np


def check_moments(k):
    # Integrate Lagrange polynomials against the actual balanced k-bit law.
    full = [x for x in product((-1, 1), repeat=k) if abs(sum(x)) <= 1]
    moment = [Q(sum(prod(x[:j]) for x in full), len(full)) for j in range(k + 1)]
    den = 1 << (k - 1).bit_length()
    means = [Q(i, den) for i in range(k + 1)]
    weights = []
    for t in means:
        poly = [Q(1)]
        for other in means:
            if other == t:
                continue
            poly = [(a - other * b) / (t - other)
                    for a, b in zip([0] + poly, poly + [0])]
        weights.append(sum(a * b for a, b in zip(poly, moment)))
    # Direct probabilities on every cylinder, including the impossible patterns.
    for d in range(k + 1):
        for s in product((-1, 1), repeat=d):
            actual = Q(sum(x[:d] == s for x in full), len(full))
            signed = sum(w * prod((1 + t * bit) / 2 for bit in s)
                         for t, w in zip(means, weights))
            assert signed == actual


def close(a, b):
    np.testing.assert_allclose(a, b, atol=2e-12, rtol=0)


def density(v):
    return np.outer(v, v.conj()) / np.vdot(v, v)


def distance(a, b):
    return np.abs(np.linalg.eigvalsh(a - b)).sum() / 2


def test_graph(n, k, eps):
    bits = np.array(list(product((0, 1), repeat=n)))
    h = sum((bits[:, i] == bits[:, j]).astype(float)
            for i, j in combinations(range(n), 2)) / n
    beta = 0.8
    delta = 2 * np.arctanh(eps) / np.ptp(h)
    assert 0 < delta < beta
    minimum = comb(k, 2) - (k * k // 4)
    relaxed = minimum * comb(n, 2) / (comb(k, 2) * n)

    def apply(time):
        v = np.ones(len(h))
        for subset in combinations(range(n), k):
            ones = bits[:, subset].sum(axis=1)
            excess = comb(k, 2) - ones * (k - ones) - minimum
            v *= np.exp(-time * excess / (n * comb(n - 2, k - 2)))
        return v

    exact, short = apply(beta), apply(beta - delta)
    gain = (short / exact) ** 2
    close(gain, np.exp(2 * delta * (h - relaxed)))
    close(min(gain), np.exp(2 * delta * (min(h) - relaxed)))

    # The extremal target has its larger probability on the smaller eigenvalue.
    idx = [h.argmin(), h.argmax()]
    target = np.sqrt(short[idx][::-1] / exact[idx][::-1])
    source = target / exact[idx]
    close(distance(density(exact[idx] * source),
                   density(short[idx] * source)), eps)


def singular_branch():
    # After the exact filter, accept I or a projector with classical mixing.
    # Prepare the inverse-filtered input for which the ideal target is |+>.
    f = np.exp(-0.8 * np.array([3.0, 1.0]))
    source = 1.0 / f
    for q in (0.0001, 0.01, 0.2):
        outputs = [np.sqrt(1-q) * f * source,
                   np.sqrt(q) * np.array([1, 0]) * f * source]
        success = sum(np.outer(x, x) for x in outputs)
        conditional = success / np.trace(success)
        # The accepted projector has posterior weight q/(2-q).
        close(distance(conditional, density(f * source)), q / ((2-q)*np.sqrt(2)))
        close(conditional[0, 0], 1 / (2-q))
        close(np.array([1, -1]) @ conditional @ np.array([1, -1]) / 2,
              q / (2 * (2-q)))


if __name__ == "__main__":
    for width in range(2, 8):
        check_moments(width)
    count = 0
    for size in range(3, 10):
        for width in range(2, size + 1):
            for tolerance in (0.0001, 0.01, 0.05):
                test_graph(size, width, tolerance)
                count += 1
    singular_branch()
    print(f"Passed signed moments at widths 2–7, {count} graph cases and 3 singular cases.")
