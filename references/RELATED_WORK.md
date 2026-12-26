# What partial information about order changes

[Scientific account](../science/README.md) · [Bibliography](sources.bib)

A minimum fraction of a single transmission arrives at the right addresses, but nobody says which addresses. The [model](../science/model.md) separates that promise from full permutation averaging, advice about the matching and symmetric encoding on a memoryless channel.

## Lost order and positional uncertainty

[Eisert, Felbinger, Papadopoulos, Plenio and Wilkens](https://arxiv.org/abs/quant-ph/9907021) determine distillable entanglement after complete loss of order on one side of identical pure links. Their Eqs. (17)–(19) in the preprint give the spin-sector yield for even numbers of qubit Bell pairs. [Jones and coauthors](https://arxiv.org/abs/quant-ph/0608056) discuss entanglement available under symmetry restrictions and the role of a reference frame. These results explain why collective entanglement can survive even when individual addresses look useless. The [converse](../science/converse.md) uses the same spin and multiplicity separation on a hidden complement. It must also hide the correct positions without giving the receiver flags.

[Diebra and coauthors](https://arxiv.org/abs/2605.28945) count distinguishable messages in zero-error communication and storage for group actions. Permutations with a lower bound on their number of fixed positions generally do not form a group. We ask for a linear number of entangled qubits with vanishing joint error. [Baghali Khanian, Leung and Smith](https://arxiv.org/abs/2610.02176) address permutation-invariant inputs to memoryless channels. Even a permutation-invariant input marginal can lose its correlations with the reference when only the traveling halves are reordered.

## Which ingredients are inherited?

- [Horodecki, Shor and Ruskai](https://arxiv.org/abs/quant-ph/0302031), Theorem 4, connect entanglement breaking with Choi separability. The [two-qubit separability criterion](https://arxiv.org/abs/quant-ph/9605038) and the [two-qubit distillation proof](https://arxiv.org/abs/quant-ph/9607009) give the partial-transpose test and the route to a local filter. The restriction to qubit input and output matters.
- [Bennett, DiVincenzo, Smolin and Wootters](https://arxiv.org/abs/quant-ph/9604024), especially Sections 3.2.1 and 3.2.3, develop recurrence and hashing. [Gottesman](https://arxiv.org/abs/quant-ph/9705052) gives the stabilizer formalism. We include the collision bound because joint error must remain small after conditioning on a Bell count.
- [Boche and Janßen](https://arxiv.org/abs/1404.6891) develop robust coding under source uncertainty. Their varying product inputs differ from the correlated state of a rewired batch. The [protocol](../science/recovery.md) proves concentration on cycles before reducing to a type comparison.
- [Christandl, König and Renner](https://arxiv.org/abs/0809.3019) use the paired symmetric subspace and its polynomial dimension in a postselection argument. Here a direct block calculation gives a completely positive comparison for the shuffle itself. The normalized partial trace of that projector is a mixture of tensor powers, allowing independent pinning with one common replacement state.

## Related calculations in other repositories

| Related account | Shared tool and operational difference |
| --- | --- |
| [Quantum Permutation Noise Limits](https://github.com/GoGoKo699/Quantum-Permutation-Noise-Limits/blob/1ae12780408c9b120a90a6dd55b1ea1fe74d62cd/science/replacement_noise.md) | Complete shuffling with replacement noise admits a constant entanglement-breaking comparison. Handling a hidden subset of correct addresses requires controlling the form of the replacement mixture. |
| [Entanglement Matching Metadata](https://github.com/GoGoKo699/Entanglement-Matching-Metadata/blob/8a6a9f7236902dcf9b8150da342ef7ae09b62140/science/refinements.md) | Relative permutations give cycle moments. For exactly k fixed positions the prior density overhead against uniform is of order k! when the remaining length grows. A prior penalty of this size leaves room for linear yield at fixed positive fractions. No helper sends a message here. |
| [Anonymous Bell Distillation](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/5edafc4700a29580f87958a2e389642909b26087/science/README.md) and [Shuffled Qubit Purity Threshold](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/018ec675298e26dccbbb1adc54b077cedcf9bcf0/science/unflagged.md) | Complete shuffling, phase and replacement noise, and a clean-input allowance lead to a question about a nonvanishing yield per batch. The one-block test allows unrestricted inputs and asks about positive yield per transmitted qubit. |

## Contribution and scope

A universal mixture rules out every preparation if all effective channels break entanglement. A second moment keeps the actual marginal when the source is fixed. Together with recovery on arbitrary cycles they give a sharp separation between Bell inputs and biased pairs for partial shuffling. This comparison leaves open the optimal positive rate and other permutation priors.

## Repeated batches with hidden pins

[König and Renner](https://arxiv.org/abs/quant-ph/0410229) study product approximation conditional on measurements of symmetric systems. Here [one estimate before the pins are drawn](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3759c2d5345c623b812692a3e9c602ce8ed8d14/science/routing.md) must work with a reference, and the [entropy chain](../science/routing.md) sums only over sites left by independent replacement. It gives a constant relative entropy bound through equality. [Anonymous Bell Distillation](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/4cfdf9ceccb75d36d590b3b96a2e0798ec80d46b/science/routing.md) supplies the biased reservoir construction and the deliberately reshuffled lower bound. These statements use fresh hidden routing on each preparation.

## Vanishing visibility

[Tang and Polyanskiy](https://arxiv.org/abs/2111.00559) bound entropy for noisy classical type classes in a complete shuffle. Here the [comparison](../science/visibility.md) keeps a quantum reference, conditions on a subset of positions and controls the additive error in trace distance. The underlying [entropy chain](../science/routing.md) was used for fixed noise. The pair constraint and noise on the current output make the entropy cost vanish. The [intact memory profile](https://github.com/GoGoKo699/Locally-Thermal-Memory/blob/bc2c6a536529711b467744f70be5c5f23fd45c6a/science/profile.md) supplies the separate all-encoder converse for one bit.
