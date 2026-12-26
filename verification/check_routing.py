"""Deterministic matrix tests for the noisy hidden-pin model."""

from functools import reduce
from itertools import combinations, product
from math import comb, log2, sqrt

import numpy as np


I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
BELL = np.outer(I.ravel(), I.ravel()) / 2
F = 9 / 20


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-9)


def noise(a):
    return 0.8 * (7 * a + Z @ a @ Z) / 8 + 0.2 * np.trace(a) * I / 2


def state(v):
    return (I + v[0] * X + v[1] * Y + v[2] * Z) / 2


def choi():
    blocks = BELL.reshape(2, 2, 2, 2)
    return np.block([[noise(blocks[i, :, j, :]) for j in range(2)] for i in range(2)])


def pt4(j):
    return 4 * j.reshape(2, 2, 2, 2).transpose(2, 1, 0, 3).reshape(4, 4)


def check_axes():
    """Apply the actual channel to a Bell half and compare with the determinant."""
    a, b = 0.6 * F, 0.8 * F
    u, v = 1 + b, 1 - b
    worst = 1
    for direction in product(range(-2, 3), repeat=3):
        r = 0.75 * np.array(direction) / max(1, np.linalg.norm(direction))
        j = F * choi() + (1 - F) * np.kron(I / 2, noise(state(r)))
        d = (1 - F) * np.array([0.6, 0.6, 0.8]) * r
        det = (u * v - d @ d)**2 - 4 * a**2 * u**2 - 4 * (b**2 - a**2) * d[2]**2
        close(np.linalg.det(pt4(j)), det)
        worst = min(worst, np.linalg.eigvalsh(pt4(j))[0])
    close(worst, v - sqrt(4 * a**2 + 0.33**2))
    # Moving the same radius to the output side changes the answer.
    wrong = F * choi() + (1 - F) * np.kron(I / 2, state([0, 0, 0.75]))
    if not np.linalg.eigvalsh(pt4(wrong))[0] < 0 < worst:
        raise ValueError("The pre-noise and post-noise tests must disagree")
    print(f"least normalized PT eigenvalue at radius 3/4 = {worst / 4:.9f}")


def whiten(a):
    eig, vec = np.linalg.eigh(a)
    return (vec / np.sqrt(eig)) @ vec.conj().T


def check_boundary():
    """Solve for the axial zero from the noisy matrix, independently of the formula."""
    def zero(fn):
        lo, hi = 0, 1
        for _ in range(48):
            mid = (lo + hi) / 2
            if fn(mid) > 0:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2

    radius = zero(lambda s: entropy(state([0, 0, s])) - 0.8)
    reset = np.kron(I / 2, noise(state([0, 0, radius])))
    f = zero(lambda p: np.linalg.eigvalsh(pt4(p * choi() + (1 - p) * reset))[0])
    close([radius, f], [0.513992292382, 0.480894048248])
    print(f"entropy radius={radius:.10f}  routing boundary={f:.10f}")


def check_count(n, k):
    """Compare a direct fixed-size Choi average to a Poisson-binomial atom."""
    pin = choi()
    reset = np.kron(I / 2, noise(state([0.25, -0.25, 0.5])))
    iid = F * pin + (1 - F) * reset
    exact = np.mean([
        reduce(np.kron, [pin if i in subset else reset for i in range(n)])
        for subset in combinations(range(n), k)
    ], axis=0)
    w = whiten(reduce(np.kron, [iid] * n))
    observed = np.linalg.eigvalsh(w @ exact @ w)
    local = whiten(iid)
    probs = np.linalg.eigvalsh(local @ (F * pin) @ local)
    mass = comb(n, k) * F**k * (1 - F)**(n - k)
    predicted = []
    for values in product(probs, repeat=n):
        weights = reduce(np.convolve, ([1 - p, p] for p in values))
        predicted.append(weights[k] / mass)
    close(observed, sorted(predicted))
    if not 1 < observed[-1] < 1 / mass:
        raise ValueError("Incorrect conditioning cost")
    print(f"n={n}  pins={k}  CP factor={observed[-1]:.8f}  crude={1 / mass:.8f}")


def entropy(rho):
    w = np.linalg.eigvalsh(rho)
    w = w[w > 1e-13]
    return -w @ np.log2(w)


def collective(a, m):
    return sum(reduce(np.kron, [a if i == j else I for i in range(m)])
               for j in range(m)) / m


def check_survivors():
    """Keep a coherent reference and the preceding survivors at every step."""
    m = 5
    weight = np.array([i.bit_count() for i in range(2**m)])
    dicke = [(weight == k) / sqrt(comb(m, k)) for k in (1, 2)]
    psi = np.concatenate([dicke[0], 1j * dicke[1]]) / sqrt(2)
    s = [0, 0, 0.4]  # The exact one-site mean, so the entropy cost is mutual information.
    costs = []
    for previous in range(3):
        left = m - previous
        coeff = psi.reshape(-1, 2**left)
        side = coeff @ coeff.conj().T
        joint = psi.reshape(-1, 2**(left - 1))
        joint = joint @ joint.conj().T
        close(np.trace(joint.reshape(len(side), 2, len(side), 2), axis1=0, axis2=2),
              state(s))
        inverse = np.linalg.pinv(side, hermitian=True)
        terms = 0
        reconstructed = np.kron(side, state(s))
        for a, mean in zip((X, Y, Z), s):
            centered = collective(a, left) - mean * np.eye(2**left)
            shifted = coeff @ centered.T
            cross = shifted @ coeff.conj().T
            second = shifted @ shifted.conj().T
            quad = cross @ inverse @ cross
            if np.linalg.eigvalsh(second - quad)[0] < -1e-9:
                raise ValueError("Negative Schur complement")
            reconstructed += np.kron(cross, a) / 2
            terms += np.trace(quad).real
        close(reconstructed, joint)
        cost = entropy(side) + entropy(state(s)) - entropy(joint)
        if not 0 < cost <= 4 * terms / np.log(2) + 1e-9:
            raise ValueError("Reference-sensitive entropy bound failed")
        costs.append(cost)
    close(sum(costs), 1 + 3 * entropy(state(s)) - entropy(joint))
    print("conditional costs in bits =", np.round(costs, 7))


def check_fixed_weight():
    """Matching the mean with small collective variance need not bound the full cost."""
    m = 6
    weights = [i.bit_count() == m // 2 for i in range(2**m)]
    rho = np.diag(weights) / sum(weights)
    close(sum(np.trace(rho @ np.linalg.matrix_power(collective(a, m), 2))
              for a in (X, Y, Z)), 2 / m)
    close(m - entropy(rho), m - np.log2(comb(m, m // 2)))
    for m in (6, 100, 1000):
        print(f"weight={m // 2}/{m}  variance={2/m:.6f}  "
              f"cost={m - log2(comb(m, m // 2)):.6f} bits")


if __name__ == "__main__":
    check_axes()
    check_boundary()
    check_count(3, 2)
    check_count(4, 2)
    check_survivors()
    check_fixed_weight()
