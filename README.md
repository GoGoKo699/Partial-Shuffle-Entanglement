# Partial Shuffle Entanglement

**How many qubits must reach the right positions to distribute entanglement at a positive rate?**

Suppose every qubit arrives, 40% or more reach the right slots, and each qubit independently retains 75% of its Bloch vector. Nobody tells the receiver which slots are right. Perfect Bell pairs cannot guarantee a positive rate. Pairs with Schmidt probabilities **95% and 5%** can.

The reason lies in the wrong arrivals. The traveling half of a Bell pair looks completely random on its own. The less entangled source gives a wrong arrival a preferred direction, which a local filter can exploit.

## Two sharp thresholds

Alice transmits one block of $`n`$ qubits. A hidden permutation fixes at least a fraction $`f`$ of the slots, and independent depolarization has visibility $`\eta`$. Alice and Bob may process their local registers jointly within each lab and exchange classical messages both ways after delivery. They start without shared entanglement. A positive rate requires a linear number of Bell pairs with joint error tending to zero for every allowed permutation.

| Preparation at transmission | Positive rate exactly when | At 75% visibility |
| --- | --- | --- |
| Identical Bell pairs | $`3\eta f\gt1`$ | Above 44.44% |
| Arbitrary encoding | $`4\eta^2f^2\gt(1-\eta)(1+\eta-2\eta f)`$ | Above 36.54% |

The percentages are rounded. Equality at either **exact** boundary gives zero rate. For any fixed positive target rate there, the worst-case joint Bell overlap falls exponentially with block size.

[Derive the thresholds](science/depolarization.md) · [Read the theorem for general qubit noise](science/model.md)

## How to recover the pairs

1. Prepare identical partially entangled pairs and send one half of each. For the example above use $`\sqrt{19/20}|00\rangle+\sqrt{1/20}|11\rangle`$.
2. Filter each nominal pair locally. At exactly 40% correct routing the example keeps about 23.7% on average, with Bell overlap about 0.505925 among passes.
3. Randomize the surviving labels and positions, use two-way recurrence, then correct the remaining errors using stabilizer checks.

The [recovery proof](science/recovery.md) handles correlations around arbitrary permutation cycles. The [upper bounds](science/converse.md) include arbitrary joint decoding. No matching record, extra transmission or successful-trials-only accounting enters the result.

The exact best rate above threshold remains open. The explicit rate certificate for this example is very small. It proves positivity and gives no practical block size.

## When is the yield bounded per batch?

Suppose Alice has a clean zero for at most one in five travelers, otherwise Bell halves, and a unitary on the travelers alone. Each batch has fresh uniform hidden pins and a uniform shuffle elsewhere. Each wire suffers a phase flip with probability 1/8 followed by unflagged replacement with probability 1/5. Distill across many independent batches at each fixed size.

With **45% pinned**, the yield stays between positive constants in ebits per supplied batch. At **49%** it grows linearly. The [whole-batch bound](science/routing.md) puts equality on the bounded side of a **48.0894%** transition (rounded). This task uses different noise and a different source constraint from the one-block example above.

[Shuffled Qubit Purity Threshold](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3759c2d5345c623b812692a3e9c602ce8ed8d14/science/routing.md) controls collective polarization with the reference intact. [Anonymous Bell Distillation](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/4cfdf9ceccb75d36d590b3b96a2e0798ec80d46b/science/routing.md) gives the two protocols. Here a relative entropy bound excludes even logarithmic growth below and at the transition.

## What if only one bit must survive?

Suppose every pair of traveling qubits is maximally mixed for each message. Hide a uniform set of pins, shuffle the rest uniformly and include accidental matches. With independent depolarization of small visibility $`r`$, the [whole output](science/visibility.md) differs by at most $`O(r)`$ in trace distance from ordinary independent depolarization at the pinned fraction times $`r`$. This includes any untouched reference.

[Locally Thermal Memory](https://github.com/GoGoKo699/Locally-Thermal-Memory/blob/931aeca4347a7deaa3708bf14fae429b6e6c3cd3/science/pins.md) turns this estimate into an optimal readout law **without** a reference. With half the slots pinned, the 75% point moves to $`r\sqrt n/2\simeq\sqrt{2\ln n}`$. This comparison concerns one bit in growing noise. The entanglement thresholds above use fixed noise.

## Explore and reproduce

- [Scientific account](science/README.md) connects the model, protocol and two converse arguments.
- [Learning guide](learning/README.md) and [30 milestones](learning/MILESTONES.md) build from one pair to a whole batch.
- [Related work](references/RELATED_WORK.md) separates partial routing from full shuffling and helper advice.
- [Verification](verification/README.md) explains the matrix checks, cycle test and conservative rate calculation.

```sh
python -m pip install -r verification/requirements.txt
python verification/check.py
python verification/check_visibility.py
python verification/check_routing.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
