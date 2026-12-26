# How much of the pairing must survive?

[Tutorial](README.md) · [Scientific map](../science/README.md) · [Finite checks](../verification/README.md)

The first 12 milestones build the tools for asking what two laboratories can recover from one batch. The next 18 follow a candidate signal from one pair through a decoder, then ask whether any other encoding can move the boundary. Each entry names the earlier ideas it uses.

Section numbers refer to John Watrous, *The Theory of Quantum Information*, 2018 prepublication manuscript. The [tutorial](README.md) connects the book's notation to the proofs here.

For the [single-bit comparison](README.md#can-one-hide-the-pin-count-from-a-measurement), revisit M09, M24, M26 and M30 in that order.

## Background and preliminaries

### M01 · What does each lab hold?

Start with one pure pair. Trace out each half in turn and identify the two Schmidt probabilities in both reduced states. This gives a physical meaning to the state of a traveler that arrives at the wrong address.

Watrous §6.1 · [The traveling marginal](../science/model.md#why-the-test-involves-the-input)

### M02 · What does a Bell pair hide locally?

Using M01, compare the local populations of a Bell pair with those of a pair split 95% to 5%. Both pure pairs carry entanglement, but only the second leaves a preferred direction on a single qubit. This distinction will change the background seen by a filter.

Watrous §6.1 · [Two preparations](../science/depolarization.md#a-five-slot-calculation)

### M03 · How can a channel erase a correlation?

Using M01, apply a trace-and-prepare channel to one half of a pair. The untouched half keeps its marginal and the two halves become independent. Explain how mixing this operation with ideal transmission describes a noisy qubit.

Watrous §2.2.2 · [The replacement map](../science/model.md#the-one-qubit-test)

### M04 · What does a Choi matrix measure?

Using M02 and M03, feed half of a Bell pair into a channel. Relate the resulting state to the Choi matrix built with an unnormalized entangled vector. Keep track of the input dimension when moving between a physical state and an operator inequality.

Watrous §2.2.2 · [Choi state](../science/model.md#the-one-qubit-test) · [Unnormalized matrix](../science/converse.md#proof-of-the-comparison)

### M05 · How does a two-qubit test detect entanglement?

Using M04, transpose only Bob's indices. Explain why a negative eigenvalue rules out separability and why positivity is sufficient for separability in this dimension. Connect the Choi test to whether a channel breaks entanglement with every reference.

Watrous §§6.1, 6.2.3 · [Channel test](../science/model.md#the-one-qubit-test)

### M06 · What can a successful local filter change?

Using M02 and M05, rescale one of Alice's basis amplitudes. Compare the probability of passing with the Bell overlap conditioned on passing. An improvement on the retained pairs matters only alongside a bound on how many remain.

Watrous §§6.1, 6.2.2 · [Filter example](../science/depolarization.md#a-five-slot-calculation)

### M07 · How can two distant observers agree on an error description?

Using M06, describe how coordinated random local gates erase coherences between Bell labels and equalize the three unwanted labels. Distinguish a label used to analyze the state from an outcome the laboratories can observe.

Watrous §§6.1, 6.2.2 · [Bilateral randomization](../science/recovery.md#2-concentration-without-independent-pairs)

### M08 · How do noisy pairs become reliable pairs?

Using M07, track the bit and phase labels through one bilateral controlled-NOT. Explain why agreement on the measured pair can improve the survivor and why a later syndrome measurement can process many survivors together.

Watrous §6.2.2 · [Recurrence and syndromes](../science/recovery.md#4-one-decoder-for-all-good-counts)

### M09 · What survives a complete shuffle?

Using M03 and M04, split the qubit register into spin sectors. Identify the spin factor left intact and the multiplicity factor randomized by permutation averaging. This tells us where correlations with Alice might persist.

Watrous §7.1 · [The permutation twirl](../science/converse.md#proof-of-the-comparison)

### M10 · Why introduce a second register?

Using M09, group a traveler and its auxiliary qubit into one four-level site. Permuting these sites together defines a symmetric subspace. Count its basis states by the occupations of the four levels and explain why the count grows only cubically.

Watrous §7.1 · [Simultaneous permutation invariants](../science/converse.md#proof-of-the-comparison)

### M11 · How can one random state describe a whole register?

Using M10, draw one random pure state on two qubits and repeat it across sites. Relate its average projector to the symmetric projector, then trace out the auxiliary qubits. Reusing the same draw leaves correlations that independent draws would erase.

Watrous §7.2 · [Mixture of tensor powers](../science/converse.md#an-arbitrary-input)

### M12 · What would count as recovery?

Combine M05, M08 and M11. Describe the allowed local operations and classical communication, the prescribed number of Bell outputs and the joint overlap including failures. Explain why a good average pair and a bound on the entire output answer different questions.

Watrous §§6.1, 6.2.2 · [Operational score](../science/model.md#what-the-laboratories-know)

## Narrative and innovation

### M13 · What is the promise on the wiring?

Using M12, distinguish the guaranteed fraction f from the actual fraction g of fixed positions. Construct two allowed permutations with different cycle lengths. The decoder knows the lower bound and must work for both wirings without receiving a list of correct slots.

[Routing model](../science/model.md#what-the-laboratories-know)

### M14 · What lands beside Alice's reference?

Using M01, M03 and M13, trace the arrival in one wrong slot back to a different source pair. Average the correct and incorrect nominal pairs to obtain the effective channel at g. Explain why changing the input state changes the replacement term.

[Average nominal state](../science/model.md#why-the-test-involves-the-input)

### M15 · Why can a pure state witness a useful channel?

Using M04, M05 and M14, follow convexity from a useful mixed replacement state to a pure constituent. Then perturb the witness into the full-rank region and purify it. Explain why sending the exact pure traveling state would lose the entanglement.

[Existence test and preparation](../science/model.md#why-the-test-involves-the-input)

### M16 · Where does the weaker pair win?

Using M02, M05 and M14, evaluate the middle block of the partial transpose at 75% visibility and 40% correct routing. Check how the determinant changes sign between the Bell and biased sources. This identifies a candidate advantage before considering collective recovery.

[Five-slot calculation](../science/depolarization.md#a-five-slot-calculation) · [Direct enumeration](../verification/README.md#five-pairs-and-two-correct-positions)

### M17 · Can one filter serve every permitted wiring?

Using M06, M13 and M16, subtract half the pass probability from the unnormalized target weight. This difference is affine in g and nonpositive at zero. Explain why a strict advantage at f supplies uniform lower bounds on pass probability and conditional overlap.

[Uniform filter](../science/recovery.md#1-one-filter-for-every-allowed-fraction)

### M18 · How does a cycle couple the outcomes?

Using M07 and M14, compare the joint Bell probability after a two-slot swap with the product of the marginals. Trace a five-cycle to see how the last label can be determined by the other four even though every proper subset is uniform.

[Swap example](../science/model.md#from-the-test-to-the-theorem) · [Cycle test](../verification/README.md#correlations-around-a-cycle)

### M19 · How can counts concentrate on an unknown cycle?

Using M17 and M18, draw an edge between nominal slots that use a common original pair. Split this graph into at most three classes, with independence within each class and bound deviations in each. Explain why the proof can use the colors even though the decoder cannot see them.

[Concentration proof](../science/recovery.md#2-concentration-without-independent-pairs)

### M20 · What does reordering the survivors buy?

Using M07 and M19, condition on a survivor length and a hidden target count. Randomly reordering the survivors makes all placements of the target labels equally likely. Show where the same distribution appears in an independent Bell ensemble.

[Conditional state](../science/recovery.md#3-the-price-of-fixing-the-label-count)

### M21 · How much can conditioning amplify error?

Using M12 and M20, choose the product ensemble whose target probability equals the hidden fraction of target labels. Its modal count has probability at least 1/(L + 1) for L survivors. Explain how positivity transfers an exponentially small decoder error through this polynomial penalty.

[Comparison by count](../science/recovery.md#3-the-price-of-fixing-the-label-count)

### M22 · How can the decoder work without the target count?

Using M08, M17 and M21, design recurrence rounds from a lower bound on overlap. Budget fewer successes than the expected number at each step. Show why a fixed number of rounds leaves a linear supply for error correction.

[Uniform recurrence](../science/recovery.md#4-one-decoder-for-all-good-counts)

### M23 · Can every failure be charged to one output budget?

Using M12 and M22, compare the number of plausible Pauli errors with the number of syndromes. Combine the collision, shortage and bad-count probabilities, including a fallback output. Interpret the conservative rate as an existence guarantee with potentially substantial decoding costs.

[Fixed output](../science/recovery.md#5-a-fixed-output) · [Rate calculation](../verification/README.md#one-conservative-rate-calculation)

### M24 · Which allowed shuffles are enough for an upper bound?

Using M12 and M13, pin a uniformly chosen subset of the promised size and freely shuffle the rest. Extra correct positions are allowed. Explain why the average overlap for this distribution bounds the worst case from above, and what conditioning removes those extra matches.

[Choice of distribution](../science/converse.md#a-hard-distribution-supported-on-the-promise)

### M25 · How can a bound include every entangled input?

Using M04, M09 and M11, compare the Choi matrix of the full twirl with the replacement matrix sector by sector. Match their largest block eigenvalues after multiplying by the symmetric-space dimension. Explain why complete positivity keeps the comparison valid with a reference.

[Channel comparison](../science/converse.md#proof-of-the-comparison) · [Small matrices](../verification/README.md#channel-comparison)

### M26 · What happens when the pinned subset is hidden?

Using M14, M24 and M25, expand independent pinning and isolate the term with the required number of pins. The reciprocal probability of this count grows only polynomially. Connect that cost to the bound for arbitrary encodings when every effective channel breaks entanglement.

[Average over subsets](../science/converse.md#hiding-the-pinned-subset)

For a [fixed number of noisy positions](../science/visibility.md#hide-the-count), expand a second difference with two signed Pauli factors. Explain why matching the mean count cancels the linear term.

### M27 · Why does a fixed source need another proof?

Using M02, M16 and M26, explain why a mixture ranging over every replacement state is inconclusive when only the Bell source fails. Build a comparison state with the actual traveling marginal and track how inverse fourth roots cancel the Schmidt amplitudes.

[Keeping the prescribed marginal](../science/converse.md#a-fixed-input)

### M28 · Can a decoder learn the matching from sacrificed slots?

Using M12, M24 and M27, pull the entire decoder back to one positive effect. Apply the second-moment bound and average over pinned sets. Explain why even a decoder that sacrifices some links to learn the wiring faces an exponentially small overlap at positive rate on the forbidden side.

[Fixed-source upper bound](../science/converse.md#a-fixed-input)

### M29 · Where are the two sharp boundaries?

Using M15, M23, M26 and M28, solve the depolarizing inequality for an unpolarized traveler and then optimize over the polarization. Locate 40% correct routing between the two thresholds at 75% visibility. Explain why equality gives zero rate in each case.

[Threshold formulas](../science/depolarization.md#the-threshold)

### M30 · Can a sublinear yield still grow?

Combine M23, M24 and M29. Explain how source polarization, uniform recovery and two separate upper bounds establish a positive-rate criterion for one batch. Distinguish a guaranteed fraction from a promise only in expectation. State what remains unknown about the best yield above the transition.

Now use the same hidden distribution with a 20% clean budget and fresh batches. Explain why M26 could allow logarithmic growth. Keep the reference in the entropy chain, bound the expected harmonic sum after replacements and cancel the binomial cost by normalizing the Choi matrices. Compare 45% with 49% and distinguish the many-batch limit from M23.

Under [pair uniformity](../science/visibility.md), replace the entropy radius by the exact second moment of a Pauli mean. Use M26 to decide why the uniform trace bound now vanishes with the visibility. Identify where the assumption of a reader without a reference enters the memory application.

[Repeated experiment](../science/routing.md) · [Watrous §§5.2.3, 6.2.2](README.md#why-counting-ebits-per-batch-takes-a-stronger-proof) · [The theorem](../science/model.md#the-one-qubit-test) · [Scope and limits](../science/model.md#from-the-test-to-the-theorem)
