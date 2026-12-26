"""Small direct matrix checks and a conservative asymptotic rate calculation."""

from fractions import Fraction
from itertools import permutations
from math import comb, factorial, floor, log2, sqrt

import numpy as np


TOL = 1e-9
BELL = np.array([[1, 0, 0, 1], [1, 0, 0, -1],
                 [0, 1, 1, 0], [0, 1, -1, 0]]) / sqrt(2)
PHI = BELL[0]


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=TOL, rtol=0)


def check_twirl(m):
    """Build the unnormalized Choi matrix directly from permutation matrices."""
    d = 2**m
    choi = np.zeros((d * d, d * d))
    omega = np.zeros((d, d))
    for order in permutations(range(m)):
        axes = order + (m,)
        u = np.eye(d).reshape((2,) * m + (d,)).transpose(axes).reshape(d, d)
        v = u.T.ravel()  # reference index first
        choi += np.outer(v, v) / factorial(m)
        # Trace the second register of the joint symmetrizer, term by term.
        omega += u * np.trace(u) / factorial(m)
    omega /= np.trace(omega)
    close(np.trace(choi), d)
    w, vectors = np.linalg.eigh(omega)
    if min(w) <= 0:
        raise ValueError("Singular output comparator")
    inverse_root = np.kron(np.eye(d), (vectors / np.sqrt(w)) @ vectors.T)
    factor = np.linalg.eigvalsh(inverse_root @ choi @ inverse_root)[-1]
    purity = np.vdot(choi, choi)
    close(factor, comb(m + 3, 3))
    close(purity, comb(m + 3, 3))
    print(f"m={m}  CP factor={factor:.0f}  trace(J^2)={purity:.0f}")


def route(q, order):
    """Product of Schmidt pairs in nominal (Alice i, Bob order[i]) coordinates."""
    n = len(order)
    amplitudes = [
        sqrt(q**x.bit_count() * (1 - q)**(n - x.bit_count()))
        for x in range(2**n)
    ]
    state = np.diag(amplitudes).reshape((2,) * (2 * n))
    axes = tuple(j for i, source in enumerate(order) for j in (i, n + source))
    return state.transpose(axes).reshape((4,) * n)


def check_five_pairs(q, expected_min, expected_keep, expected_overlap):
    """Trace out four nominal pairs, then apply the channel on Bob's qubit."""
    reduced = []
    for order in permutations(range(5)):
        if sum(source == i for i, source in enumerate(order)) == 2:
            state = route(q, order).reshape(4, -1)
            reduced.append(state @ state.T)
    close(len(reduced), 20)
    avg = np.mean(reduced, axis=0)
    alice = np.trace(avg.reshape(2, 2, 2, 2), axis1=1, axis2=3)
    rho = 0.75 * avg + 0.25 * np.kron(alice, np.eye(2) / 2)
    pt = rho.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
    smallest = np.linalg.eigvalsh(pt)[0]
    scale = sqrt(rho[2, 2] / rho[1, 1])
    filt = np.diag([scale, scale, 1, 1])
    post = filt @ rho @ filt
    keep = np.trace(post)
    overlap = PHI @ post @ PHI / keep
    close([smallest, keep, overlap], [expected_min, expected_keep, expected_overlap])
    print(f"q={q:.2f}  min PT={smallest:+.6f}  keep={keep:.9f}  F={overlap:.9f}")
    return filt


def check_cycle(filt):
    """Probe the correlations of a five-cycle inside a longer block."""
    order = (1, 2, 3, 4, 0)
    # Bell inputs, noiseless routing. Transform all nominal pairs to Bell labels.
    state = route(0.5, order)
    for _ in order:
        state = np.tensordot(state, BELL, axes=(0, 1))
    labels = np.indices(state.shape)
    even = np.bitwise_xor.reduce(labels, axis=0) == 0
    close(state**2, even / 4**4)
    # Biased inputs and visibility 3/4. Pull success AND a virtual Phi+
    # result back through the local filter and the adjoint noise map.
    state = route(0.05, order)
    effect = filt @ (0.75 * np.outer(PHI, PHI) + np.eye(4) / 16) @ filt
    applied = [
        np.moveaxis(np.tensordot(effect, state, axes=(1, i)), 0, i)
        for i in range(5)
    ]
    mean = np.vdot(state, applied[0])
    covariance = [np.vdot(applied[0], y) - mean**2 for y in applied[1:]]
    close(covariance, [3.1904221129e-6, 0, 0, 3.1904221129e-6])
    print(f"five-cycle  supported Bell strings={even.sum()}  "
          f"adjacent covariance={covariance[0]:.10f}")


def bilateral_step(fidelity):
    """Evolve a product of two isotropic pairs by a bilateral controlled-NOT."""
    probs = [fidelity] + [(1 - fidelity) / 3] * 3
    rho = BELL.T @ np.diag(probs) @ BELL
    # Each party flips its target iff its control is one.
    indices = [x ^ (x >> 2) for x in range(16)]
    after = np.kron(rho, rho)[np.ix_(indices, indices)]
    # Keep the control when the measured target bits agree (00 or 11).
    kept = after[0::4, 0::4] + after[3::4, 3::4]
    return np.trace(kept), (PHI @ kept @ PHI) / np.trace(kept)


def check_rate():
    """Round fidelity down each step. Retain a little less than the mean."""
    fidelity = Fraction(505, 1000)
    fraction = Fraction(23, 100)
    # For the biased input, the filter balances the two error populations.
    q = Fraction(1, 20)
    b = (1 - q) * (Fraction(1, 8) + Fraction(9, 20) * q)
    c = q * (Fraction(1, 8) + Fraction(9, 20) * (1 - q))
    passed = (1 - q) * c / b + q
    coherence_sq = (c / b) * Fraction(3, 10)**2 * q * (1 - q)
    required = c + (fidelity - Fraction(1, 2)) * passed
    if passed <= fraction or coherence_sq <= required**2:
        raise ValueError("Insufficient initial filter margin")
    for _ in range(26):
        den = 8 * fidelity**2 - 4 * fidelity + 5
        fraction *= Fraction(49, 100) * den / 9
        updated = (10 * fidelity**2 - 2 * fidelity + 1) / den
        close(bilateral_step(float(fidelity)), [float(den / 9), float(updated)])
        fidelity = Fraction(floor(updated * 10**9), 10**9)
    cutoff = 0.11
    entropy = -(1 - cutoff) * log2(1 - cutoff) - cutoff * log2(cutoff / 3)
    rate = fraction / 4
    # Exact check of 200 times the entropy being below 135.
    entropy_ok = (100**100 * 3**11)**2 < 2**135 * (89**89 * 11**11)**2
    if not (fidelity > Fraction(91, 100) and entropy_ok and rate > Fraction(1, 10**15)):
        raise ValueError("Insufficient slack for the stated rate")
    print(f"26 rounds  F floor={float(fidelity):.9f}  "
          f"hashing entropy={entropy:.6f}  rate coefficient={float(rate):.6g}")


if __name__ == "__main__":
    for size in range(1, 5):
        check_twirl(size)
    check_five_pairs(0.50, 0.025, 1, 0.475)
    biased_filter = check_five_pairs(0.05, -0.002375, 14 / 59, 0.505925115084987)
    check_cycle(biased_filter)
    check_rate()
