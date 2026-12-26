# Checking the partial shuffle

[Overview](../README.md) · [Proofs](../science/README.md)

From the repository root, use Python 3.10 or newer and NumPy.

```sh
python -m pip install -r verification/requirements.txt
python verification/check.py
```

[The script](check.py) uses deterministic matrices and rational arithmetic. The matrix comparisons allow an absolute error of 10⁻⁹ and no relative error. A failed check raises an exception.

## Channel comparison

For each block size from one through four, the script enumerates all permutations of the physical qubits. It constructs the unnormalized Choi matrix J by averaging outer products of vectorized permutation matrices. Separately, it traces out one register of the joint symmetrizer and normalizes the result to obtain the output state of the replacement channel.

The largest generalized eigenvalue against that channel's Choi matrix gives the smallest factor in the completely positive comparison. The trace of J squared checks the distinct second-moment argument for a fixed input.

| Shuffled qubits | Comparison factor | Trace of J squared |
| ---: | ---: | ---: |
| 1 | 4 | 4 |
| 2 | 10 | 10 |
| 3 | 20 | 20 |
| 4 | 35 | 35 |

## Five pairs and two correct positions

The script prepares the full pure state, rewires Bob's qubits, and traces down to one nominal pair for each of the 20 permutations with two fixed positions. It averages the reduced states and applies depolarization with visibility ¾. The filter on Alice rescales the zero component until the 01 and 10 populations agree.

| Smaller Schmidt probability | Least eigenvalue after partial transpose, before filtering | Pass probability | Bell overlap given a pass |
| ---: | ---: | ---: | ---: |
| 0.50 | +0.025000 | 1 | 0.475000000 |
| 0.05 | −0.002375 | 14/59 | 0.505925115 |

The sign change tests the local witness. Ruling out a collective recovery of a positive rate from the Bell inputs requires the separate converse.

## Correlations around a cycle

Consider a five-cycle on the moved positions, for instance alongside four fixed positions in a nine-qubit block. In the noiseless Bell case, a virtual Bell measurement on the five nominal pairs gives equal probabilities to the 256 label strings with bitwise XOR zero. Every proper subset is uniform, even though the fifth label is determined by the other four.

Repeat with the biased input and the same filter and noise as in the table. The indicator of both filter success and the target Bell label has covariance about 0.0000031904 between neighbors on the cycle and zero between nonneighbors. These virtual outcomes let us check the dependency structure. The laboratories never need to perform a joint Bell measurement across the link.

## One conservative rate calculation

For the biased preparation above, the code checks strict margins over a 23% pass fraction and a 0.505 Bell fraction among passes. These are thresholds for the concentration argument. The Bell fraction is a variable in the proof, hidden from the decoder.

On the independent isotropic comparison state for each good type, use 26 recurrence rounds. The code evolves two pairs through bilateral controlled-NOT gates, accepts agreeing target bits and verifies the recurrence formulas. Retwirl the survivors after each round. If the lower fidelity bound gives pass probability p per two inputs, budget 0.49 times p times the number of inputs for the next round, rounding the count down. This leaves a strict margin below the expected survivor count. A shortfall leads to a fixed fallback output and counts as a failure.

Rounding each fidelity bound down to nine decimal places gives a final lower bound of 0.913652865. With an 11% Pauli error cutoff, the entropy bound for hashing is about 0.674262 bits per pair. A hashing yield of one quarter therefore has slack. Including every survival factor gives an asymptotic coefficient about 1.90864 × 10⁻¹⁵, sufficient for **10⁻¹⁵ ebits per transmitted qubit** with vanishing error. Integer count losses in the fixed number of rounds vanish after division by the input size.

This very small rate illustrates positivity. It gives no useful finite block length or estimate of the optimum. The [scientific argument](../science/README.md) explains how the error bound for independent inputs transfers to correlated batches.
