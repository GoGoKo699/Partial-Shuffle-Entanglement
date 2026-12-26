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
