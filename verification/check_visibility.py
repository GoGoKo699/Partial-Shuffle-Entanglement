"""Hidden-pin comparison. Exact Pauli probabilities and small density matrices."""

from fractions import Fraction as F
from functools import reduce
from itertools import combinations, permutations
from math import comb, factorial

import numpy as np


def binomial(n, p):
    return np.array([comb(n, j)*p**j*(1-p)**(n-j) for j in range(n+1)], dtype=object)


def tv_norm(v):
    return sum(map(abs, v))/2


def check_counts(n, r):
    # Uniform within each identity-count class, including the three Pauli colors.
    c = np.array([np.convolve(binomial(j, (1+3*r)/4), binomial(n-j, F(1, 4)))
                  for j in range(n+1)], dtype=object)
    assert all(sum(row) == 1 for row in c)
    first_sq = 3*r**2*(1-r**n)/(4*n*(1-r))
    second_sq = 9*r**4/(2*n*(n-1)*(1-r)**2)
    assert all(tv_norm(d)**2 <= first_sq for d in np.diff(c, axis=0))
    assert all(tv_norm(d)**2 <= second_sq for d in np.diff(c, n=2, axis=0))
    distances = []
    for k in range(n+1):
        p = F(k, n)
        iid = binomial(n, (1+3*p*r)/4)
        assert np.array_equal(binomial(n, p) @ c, iid)
        d = tv_norm(c[k]-iid)
        var = n*p*(1-p)
        assert d**2 <= var*first_sq
        assert d**2 <= var**2*second_sq/4
        distances.append(d)
    return distances


def distance(a, b):
    return np.abs(np.linalg.eigvalsh(a-b)).sum()/2


def entropy(a):
    vals = np.linalg.eigvalsh(a)
    assert vals.min() > -1e-12 and abs(vals.sum()-1) < 1e-12
    vals = vals[vals > 1e-13]
    return -vals @ np.log(vals)


def bell_outputs(visibilities):
    # Interleaved reference and traveler. A white traveler erases its correlation.
    bell = np.outer([1, 0, 0, 1], [1, 0, 0, 1])/2
    return reduce(np.kron, [v*bell+(1-v)*np.eye(4)/4 for v in visibilities])


def twirl(a, free):
    # Permute only travelers, on rows and columns. Include all accidental matches.
    out = np.zeros_like(a)
    for perm in permutations(free):
        order = np.arange(6)
        for i, j in zip(free, perm):
            order[2*i+1] = 2*j+1
        axes = np.r_[order, order+6]
        out += a.reshape((2,)*12).transpose(axes).reshape(a.shape)
    return out / factorial(len(free))


def check_reference():
    r = F(1, 5)
    counts = check_counts(3, r)
    r = float(r)
    noisy = bell_outputs([r]*3)
    for k in range(3):
        m = 3-k
        fixed, actual = np.zeros_like(noisy), np.zeros_like(noisy)
        for free in combinations(range(3), m):
            # First leave the pins intact. Relative entropy to the state with
            # free travelers replaced by white is the entropy increase.
            a = twirl(bell_outputs([r if i in free else 1 for i in range(3)]), free)
            b = bell_outputs([0 if i in free else 1 for i in range(3)])
            rel = entropy(b)-entropy(a)
            assert 0 < 2*distance(a, b)**2 <= rel+1e-12
            assert rel <= 3*r*r*(1-r**m)/(1-r)+1e-12
            actual += twirl(noisy, free)/comb(3, m)
            fixed += bell_outputs([0 if i in free else r for i in range(3)])/comb(3, m)
        ideal = bell_outputs([k*r/3]*3)
        # X on the first Bell pair detects the extra accidental match in mean.
        x = np.array([[0, 1], [1, 0]])
        xx = reduce(np.kron, [x, x, np.eye(16)])
        assert abs(np.trace(xx @ (actual-ideal))-r/3) < 1e-12
        # Orthogonal Bell outputs make the Pauli count distance exact here.
        assert abs(distance(fixed, ideal)-float(counts[k])) < 1e-12
        gap = distance(actual, ideal)
        assert 0 < gap <= np.sqrt(rel/2)+float(counts[k])+1e-12
        print(f"Three Bell pairs, k={k}, relative entropy {rel:.9f} nats, gap {gap:.9f}")


def check_parity():
    # The uniform even-parity input is pair-mixed and invariant under all wirings.
    def output(v):
        site = np.array([[1+v, 1-v], [1-v, 1+v]])/2
        return reduce(np.kron, [site]*3) @ (np.array([1, 0, 0, 1, 0, 1, 1, 0])/4)

    r = 0.75
    gap = tv_norm(output(r)-output(r/3))
    assert abs(gap-13*r**3/27) < 1e-12 and gap > 0
    print(f"Three-spin parity, k=1, gap {gap:.9f}")


if __name__ == "__main__":
    for n in (2, 3, 7, 12):
        for r in (F(1, 20), F(1, 5), F(3, 4)):
            check_counts(n, r)
    print("Pauli first and second differences and fixed-to-iid bounds passed")
    check_reference()
    check_parity()
