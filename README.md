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

## Explore and reproduce

- [Scientific account](science/README.md) connects the model, protocol and two converse arguments.
- [Learning guide](learning/README.md) and [30 milestones](learning/MILESTONES.md) build from one pair to a whole batch.
- [Related work](references/RELATED_WORK.md) separates partial routing from full shuffling and helper advice.
- [Verification](verification/README.md) explains the matrix checks, cycle test and conservative rate calculation.

```sh
python -m pip install -r verification/requirements.txt
python verification/check.py
```

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
