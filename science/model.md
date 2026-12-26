# A test for positive rate

[Scientific map](README.md) · [Depolarizing example](depolarization.md) · [Recovery](recovery.md) · [Converse](converse.md)

## What the laboratories know

Alice has a local reference and $`n`$ traveling qubits. She can prepare their joint state arbitrarily. Bob has no prior entanglement with her. A classical permutation routes the travelers once. At least $`k=\lceil fn\rceil`$ of the slots are correct, with $`0\le f\le1`$. Nobody learns which ones. Each output passes independently through the same known completely positive trace-preserving qubit channel $`\mathcal N`$. Identical noise commutes with routing. The two laboratories agree on bases and nominal slot numbers.

After receipt, arbitrary local operations and two-way classical communication (LOCC) are allowed, including local ancillas, fresh randomness and measurements. The permutation is fixed independently of that randomness. There are no helper messages about it, spare transmissions, or repeated batches with a reused permutation. All failed trials count.

For output dimension $`M=2^{\lfloor Rn\rfloor}`$, let $`\Phi_M`$ denote the normalized maximally entangled projector in agreed bases. The score on permutation $`\pi`$ is the **unconditional joint overlap**

```math
F_\pi=\mathrm{Tr}(\Phi_M\,\rho_{\mathrm{out},\pi}).
```

A positive rate means some constant $`R\gt0`$ and a sequence of protocols with $`\inf_\pi F_\pi\to1`$ over the promised set. We fix the noise and the fraction before taking the limit. A vanishing rate can still allow a growing sublinear number of ebits.

## The one-qubit test

For a state $`s`$ of one traveler define the replacement map and the effective channel

```math
\begin{aligned}
\mathcal R_s(X)&=\mathrm{Tr}(X)s,\\
\mathcal E_{f,s}&=\mathcal N\circ
   [f\,\mathrm{id}+(1-f)\mathcal R_s].
\end{aligned}
```

An entanglement-breaking channel gives a separable state with every reference. For qubit input and output this is equivalent to positivity under partial transpose (PPT) of its normalized Choi state $`(\mathrm{id}\otimes\mathcal E_{f,s})(\Phi_2)`$. We call failure of this matrix test NPT. See the [channel and distillation references](../references/RELATED_WORK.md).

**Theorem.** The following statements hold for one block.

1. With arbitrary preparation a positive rate is possible exactly when some $`s`$ makes $`\mathcal E_{f,s}`$ non-entanglement-breaking. It suffices to test pure $`s`$ for existence.
2. With input fixed to identical copies of a purification of a given full-rank $`s`$, a positive rate is possible exactly when that same $`s`$ passes the test. Local processing of the reference and all received qubits remains unrestricted. The Bell case has $`s=I/2`$.
3. In either positive case there is a protocol with exponentially small joint error, at a possibly very small fixed rate. In either negative case the worst-case overlap goes to zero exponentially for every fixed positive rate. The same dichotomy holds for the mean overlap under the uniform distribution with **exactly** $`k`$ fixed positions whenever that set exists.

The Bell restriction fixes the state at transmission. Allowing an arbitrary preparation step on the travelers changes the question. A unitary on all traveling halves of maximally entangled pairs alone can be moved to the reference by transposition and cannot change the Bell conclusion.

## Why the test involves the input

Take the canonical purification $`|\psi_s\rangle=(I\otimes\sqrt{s})\sum_{i=0}^1 |ii\rangle`$ and write $`\psi_s`$ for its projector. With a fraction $`g`$ of actual fixed slots, the average of the nominal one-pair marginals is

```math
\begin{aligned}
\omega_g&=g\,(\mathrm{id}\otimes\mathcal N)(\psi_s)\\
&\quad +(1-g)\,s^{\mathsf T}\otimes\mathcal N(s)\\
&=(\mathrm{id}\otimes\mathcal E_{g,s})(\psi_s).
\end{aligned}
```

An incorrect arrival comes from a different independent source pair. Consequently the density matrix of a wrong arrival depends on what Alice sends. For full-rank $`s`$, the last state is an invertible local filtering of the normalized Choi state, using $`\sqrt{2s^{\mathsf T}}`$ on Alice. Their partial transposes have the same inertia.

Because the entanglement-breaking set is convex and the test map is affine in $`s`$, a violating mixed state requires a violating pure constituent. Conversely a strict negative eigenvalue at a pure witness persists after adding a small amount of white noise to that witness. Send purifications of this **full-rank** state. A pure traveling marginal itself would be useless.

## From the test to the theorem

The [recovery proof](recovery.md) turns this one-pair signal into many output pairs for every allowed routing. It uses the cycle dependence of measurement outcomes. The [upper bounds](converse.md) use a hard distribution of permutations. A comparison valid for every input requires a mixture over replacement states. A separate second-moment inequality keeps the specified marginal for a fixed source. Each argument controls a complete block.

One cannot simply treat the physical channel as independent uses of its one-pair test. With two noiseless Bell pairs and a swap, both nominal marginals are maximally mixed. The squared overlap with two correctly ordered Bell pairs is $`1/4`$, since the amplitude is the trace of SWAP divided by four. The product of the two marginal overlaps is only $`1/16`$.

The theorem decides positivity. It does not identify the optimum rate above the boundary. A promise on the expected number of correct positions alone is different. For example, mixing an identity routing with a complete uniform shuffle can meet a positive mean guarantee while retaining a constant probability of the complete shuffle, which has zero linear yield by the converse at $`f=0`$.
