# Read a shuffled batch one pair at a time

[30 milestones](MILESTONES.md) · [Scientific map](../science/README.md) · [Finite checks](../verification/README.md)

Begin with two original Bell pairs and exchange the traveling halves. Looking at either nominal pair now gives the maximally mixed two-qubit state. Yet if the laboratories knew the exchange, they could undo it and recover both pairs exactly. This is why the local calculation below will need a separate global argument.

## From Watrous to the problem

Use John Watrous, *The Theory of Quantum Information* (Cambridge University Press, 2018). The section numbers refer to the author's [2018 prepublication manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), available from the [book page](https://cs.uwaterloo.ca/~watrous/TQI/).

| Read | Bring forward | Apply it here |
| --- | --- | --- |
| Section 2.2.2 | The Choi representation tests complete positivity using an untouched reference. | [Model](../science/model.md) orders the reference first and divides the Choi matrix by two for a normalized qubit state. The [channel bound](../science/converse.md) instead uses an unnormalized Choi matrix with trace equal to input dimension. |
| Sections 6.1 and 6.2.2–3, Exercise 6.1 | Local operations preserve separability. A channel breaks entanglement exactly when its Choi state is separable. | Use the two-qubit partial transpose to decide separability. A negative direction supplies a [local filter](../science/recovery.md). The overlap here is squared fidelity with the pure target. |
| Sections 7.1 and 7.2 | Permutation invariance, symmetric projectors and the uniform measure on pure vectors | Pair each traveler with a second copy. Project onto the subspace invariant under simultaneous permutations. Tracing out the copy builds the [common replacement mixture](../science/converse.md#proof-of-the-comparison). |

The text supplies these tools. The new steps are to condition on a hidden set of correct positions, to distinguish the two source assumptions and to prove that a single correlated batch supplies enough reliable output.

## Work through the reversal

**M01–M12.** Write the probabilities of the traveling qubit as 95% and 5%. At visibility 75%, the probability that a qubit from the wrong pair reads one is 0.75 × 0.05 + 0.25 × 0.5 = **0.1625**. A misrouted Bell half gives 0.5. This is the local evidence the sender can control.

**M13–M17.** At exactly 40% correct positions, the population of 01 is 0.95 × (0.4 × 0.125 + 0.6 × 0.1625) = **0.140125**. The population of 10 is **0.027625**. Scale Alice's zero amplitude by the square root of the smaller population divided by the larger. Both errors now weigh 0.027625 before normalization. Check in the [five-slot calculation](../science/depolarization.md#a-five-slot-calculation) why the remaining coherence exceeds that number. That excess is what raises the successful Bell overlap above half.

**M18–M23.** Draw a cycle of five wrong positions. Color consecutive sites red, blue, red, blue, green. Sites of the same color use disjoint source pairs. The labs cannot see these colors, but the proof can bound each color's total fluctuation. Now compare a deck with exactly three target cards in five positions to five independent draws with target probability 3/5. The independent experiment gives this count with probability 0.3456. Conditioning costs a factor less than three here. The [recovery argument](../science/recovery.md) explains why the corresponding cost remains polynomial for any count when the comparison probability matches it.

**M24–M30.** Imagine a referee who secretly protects the promised number of positions and shuffles all remaining ones. The referee can accidentally leave extra slots correct. A protocol that works for every permitted wiring must succeed on this experiment. Follow [the upper bounds](../science/converse.md) first with arbitrary input, then with Bell inputs. The first comparison ranges over possible replacement states. The second must preserve the specific traveling marginal, or it would lose the distinction seen in the filter.

To check your interpretation, change the promise to a known cyclic shift. The shift can be inverted locally on Bob's register. A count of fixed positions alone limits the worst case over the stated uncertainty set, without describing the difficulty of every individual wiring.

## Why counting ebits per batch takes a stronger proof

In [the repeated experiment](../science/routing.md), give the sender one clean input per five slots and apply the specified phase and replacement noise. Suppose a proof only bounds the number of ebits by the logarithm of the batch size. Doubling that size could still buy another ebit. To rule this out, return to Watrous ``5.2.2–3 on quantum relative entropy, `6.2.2 on distillation and `7.1 on permutation symmetry.

1. Start with six classical bits, uniformly distributed over the twenty balanced strings. Each bit looks fair. Compare the joint distribution with six fair coins. The log ratio on its support is about 1.68 bits. The [same calculation at larger sizes](../verification/README.md#hidden-pins-and-a-clean-slot-budget) shows why a small variance alone is insufficient.
2. In the [survivor argument](../science/routing.md#one-survivor-with-all-previous-survivors-retained), keep every earlier arrival as quantum side information. If five shuffled sites include two replacements, the three increments use denominators 5, 4 and 3. Explain why the discarded sites still help the estimate even though their identities are hidden.
3. In the [pin-count argument](../science/routing.md#hiding-the-exact-number-of-pins), compare the chance of exactly two successes for three fair coins with that for coins of different biases. Identify where both probabilities supply the same inverse square-root scale for large batches. Finish with the binary target test. Its separable success probability decreases by a factor of two for each extra ebit requested.

## Can one hide the pin count from a measurement?

Revisit M09, M24 and M26 with Watrous [`7.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) and [`5.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf). Average over permutations of the unpinned systems while leaving all reference systems in place. If three travelers each have a Bell partner, one deliberate pin gives a specified traveler a return probability of 2/3. One third comes from being pinned and one third from being left alone by the two-site shuffle.

Try the [entropy estimate](../science/visibility.md#replace-the-shuffled-complement) on the other two travelers. For the first output the residual mean square along X is 1/2. For the next it is one if the first survived and 1/2 otherwise. Why keep the current noisy spin hidden from the survival record? Its correlation amplitude contributes twice in the squared bound.

Now use [`3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) and M30. Every binary test changes by at most trace distance. Verify that the [count estimate](../science/visibility.md#hide-the-count) vanishes faster than the complement cost. A reader who knew the pin set could discard the entire complement. The hidden-count argument would no longer describe that reader.
