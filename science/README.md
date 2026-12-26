# When do misrouted pairs still carry entanglement?

Every qubit arrives. Some reach the wrong memory slot, and the laboratories receive no list of errors. Starting with less entanglement can help because a wrong arrival then has a predictable polarization. This changes which surviving correlations can be purified.

## Read the argument

| Question | Where to look |
| --- | --- |
| What exactly is guaranteed? | [Model and theorem](model.md) defines the one-block task and the test for any qubit channel. |
| When does input polarization help? | [Depolarization](depolarization.md) derives both thresholds and a five-position example. |
| How can a lab exploit the signal without identifying a single partner? | [Recovery](recovery.md) controls the error from arbitrary permutation cycles through to the final joint output. |
| Could a collective input or decoder lower either threshold? | [Converse](converse.md) gives two finite upper bounds and the exact-count corollary. |

## Physical interpretation

The threshold compares two effects. Weakening a pair reduces its initial coherence, but also makes the mistaken arrival look more like a known state. Local filtering changes the relative weight of this background. The resulting advantage concerns **which rates are positive**. It need not give the largest yield where several sources work.

A model with fixed points is useful when a routing system guarantees a fraction of correctly assigned channels without revealing the positions. A known residual shift, a source with reusable matching, a routing distribution specified only through its mean, or labeled erasures gives the laboratories different information. None is implicit in this guarantee.

[Repository overview](../README.md) · [Learning route](../learning/README.md) · [Prior work](../references/RELATED_WORK.md) · [Tests](../verification/README.md)
