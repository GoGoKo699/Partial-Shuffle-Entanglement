# Checking the partial shuffle

[Overview](../README.md) · [Proofs](../science/README.md)

From the repository root, use Python 3.10 or newer and NumPy.

```sh
python -m pip install -r verification/requirements.txt
python verification/check.py
python verification/check_routing.py
```

Both scripts use deterministic inputs. Matrix comparisons allow an absolute error of 10⁻⁹ and no relative error. A failed check raises an exception.

## Hidden pins and a clean-slot budget

[The routing checks](check_routing.py) apply the phase flip and replacement directly to a Bell half. At 45% pinning they compare the partial-transpose determinant with the directional formula on a grid of vectors rescaled to radius ¾, plus the origin. The least eigenvalue of the normalized partially transposed Choi matrix is **0.001787327**. Moving the radius constraint to the output side gives a negative eigenvalue along the phase axis. Bisection using the entropy and the axial matrix gives a radius of 0.5139922924 at a 20% clean budget and a routing boundary of 0.4808940482.

To test conditioning, the script averages the normalized Choi matrices over all choices of two pins. It computes the full generalized spectrum against independent pinning and compares each eigenvalue with the probability of two successes from independent coins with different biases, divided by the binomial probability of two pins. The replacement enters the physical noise with Bloch vector (¼, −¼, ½).

| Slots | Largest ratio | Reciprocal binomial probability |
| ---: | ---: | ---: |
| 3 | 1.67260867 | 2.99289188 |
| 4 | 1.45575129 | 2.72081080 |

The entropy check entangles a reference qubit with two symmetric five-qubit states of weights one and two. At each of the first three arrivals the side information includes the reference and all previous survivors. The script reconstructs the joint state from the collective Pauli operators, checks each Schur complement on support and sums the conditional costs. Even at the exact one-site mean, the three costs are **0.5858291, 0.8240285 and 0.9995173 bits**.

As a control, the uniform mixture of balanced strings has total collective variance twice the reciprocal of its length. Its relative entropy to the maximally mixed product grows from 1.678072 bits at six sites to 5.309001 bits at a thousand sites. This tests why the proof must account for the portion of the shuffle hidden by replacements. The script checks the six-site matrix directly and uses the exact count for larger sizes. These finite tests do not establish a uniform asymptotic bound.

## Channel comparison

For each block size from one through four, [the original checks](check.py) enumerate all permutations of the physical qubits. The script constructs the unnormalized Choi matrix J by averaging outer products of vectorized permutation matrices. Separately, it traces out one register of the joint symmetrizer and normalizes the result to obtain the output state of the replacement channel.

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

## The hidden-count comparison

Run `python verification/check_visibility.py`. It counts Pauli identities with rational probabilities for 2, 3, 7 and 12 sites at three visibilities. The first difference checks a single hidden replacement. The second checks the cancellation used in [the proof](../science/visibility.md#hide-the-count). Three Bell pairs give a separate density-matrix check with all references retained. At visibility 1/5 and one pin the trace distance to independent visibility 1/15 is about 0.094161. The three-spin parity test detects an erroneous exact substitution even without any reference.
