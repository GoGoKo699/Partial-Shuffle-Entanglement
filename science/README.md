# When do misrouted pairs still carry entanglement?

Every qubit arrives. Some reach the wrong memory slot, and the laboratories receive no list of errors. Starting with less entanglement can help because a wrong arrival then has a predictable polarization. This changes which surviving correlations can be purified.

## Read the argument

| Question | Where to look |
| --- | --- |
| What exactly is guaranteed? | [Model and theorem](model.md) defines the one-block task and the test for any qubit channel. |
| When does input polarization help? | [Depolarization](depolarization.md) derives both thresholds and a five-position example. |
| How can a lab exploit the signal without identifying a single partner? | [Recovery](recovery.md) controls the error from arbitrary permutation cycles through to the final joint output. |
| Could a collective input or decoder lower either threshold? | [Converse](converse.md) gives two finite upper bounds and the exact-count corollary. |

## A second experiment with many independent batches

Start from the same hidden-set experiment as the upper bound, now with one clean qubit per five travelers and a fresh shuffle on every use. The [routing theorem](routing.md) distinguishes constant from linear ebits per supplied batch under phase flips and unflagged replacement. At 45% the effective channel breaks entanglement for every replacement vector of length at most ¾ before noise. To pass from a one-wire test to a constant bound on the whole batch, keep the reference and the earlier outputs in a chain of relative entropy inequalities. A second estimate controls the exact count without revealing the pins.

## Physical interpretation

The threshold compares two effects. Weakening a pair reduces its initial coherence, but also makes the mistaken arrival look more like a known state. Local filtering changes the relative weight of this background. The resulting advantage concerns **which rates are positive**. It need not give the largest yield where several sources work.

A model with fixed points is useful when a routing system guarantees a fraction of correctly assigned channels without revealing the positions. A known residual shift, a source with reusable matching, a routing distribution specified only through its mean, or labeled erasures gives the laboratories different information. None is implicit in this guarantee.

[Repository overview](../README.md) · [Learning route](../learning/README.md) · [Prior work](../references/RELATED_WORK.md) · [Tests](../verification/README.md)

## A bit carried by correlations

[Weaker visibility under hidden routing](visibility.md) uses the same uniform pins as [the batch problem](routing.md) with a new local constraint. Trace distance controls every readout. The proof bounds the cost of shuffling with a quantum reference and then removes the exact pin count using second differences of Pauli probabilities.
