# Recovering Bell pairs from a single shuffled batch

[Model](model.md) · [Upper bounds](converse.md) · [Numerical witness](depolarization.md)

The protocol does not infer the permutation. It extracts an advantage from the correct pairs, then randomizes the order of the survivors. The proof has to handle two different dependencies. Outcomes can be correlated along a cycle, and the accepted pairs can remain correlated even after randomization.

## 1. One filter for every allowed fraction

Use the full-rank source selected in the [theorem](model.md). Write $`\Phi=\Phi_2`$ for the target projector on $`(|00\rangle+|11\rangle)/\sqrt2`$. Since $`\omega_f`$ has a negative partial transpose, there is a product contraction $`K=A\otimes B`$ with

```math
d(f)=\mathrm{Tr}[(\Phi-I/2)K\omega_f K^\dagger]\gt0.
```

Indeed the partial transpose of $`I/2-\Phi`$ is the antisymmetric projector on two qubits. A negative vector of the transposed state can be obtained from the singlet by a local matrix on Alice alone, since the singlet has full Schmidt rank. Choose this matrix as $`A^\dagger`$, rescale to a contraction, and set $`B=I`$. Transposing Bob back proves the claim. This is the two-qubit [filtering argument](../references/RELATED_WORK.md).

Let $`p(g)=\mathrm{Tr}(K\omega_g K^\dagger)`$ and define $`d(g)`$ by the same trace as above. Both are affine. Since $`\omega_0`$ is separable, $`d(0)\le0`$. Thus for the unknown actual fraction $`g\ge f`$,

```math
d(g)\ge d(f),\qquad p(g)\ge 2d(f).
```

Choose constants $`p_0\gt0`$ and $`F_0\gt1/2`$ strictly below every $`p(g)`$ and $`1/2+d(g)/p(g)`$, respectively. Such constants exist since $`p(g)\le1`$. They may be chosen using the two endpoints of the interval, since the fractional linear function has no interior strict minimum.

## 2. Concentration without independent pairs

Apply the filter separately at each nominal position and keep only successes. On each survivor independently use a bilateral twirl preserving $`\Phi`$. Alice applies a uniformly random single-qubit Clifford and Bob applies its entrywise complex conjugate in the agreed basis. The Pauli subgroup dephases in the Bell basis and the remaining Clifford action uniformly permutes the three other labels. Forget the random choices. These operations are local. A virtual measurement of the resulting Bell labels is only a description of this diagonal ensemble.

Let $`S_i`$ indicate success and $`G_i`$ indicate success with target label. For a fixed permutation, outcome $`i`$ uses only original links $`i`$ and $`\pi^{-1}(i)`$ together with independent local noise and coins. A collection of sites using mutually disjoint sets of original links has a product outcome distribution. This follows by tracing out all other instruments, which are trace preserving when their outcomes are ignored.

The dependency graph consists of isolated vertices and permutation cycles, with a two-cycle giving one edge. It has a proper coloring with at most three colors. The proof uses the coloring, while the laboratories need no knowledge of it.

Write $`S=\sum_i S_i`$ and $`G=\sum_i G_i`$. The means of $`S`$ and $`G-F_0 S`$ exceed $`p_0 n`$ and zero, respectively, by uniform positive multiples of $`n`$. A downward deviation of size $`\epsilon n`$ requires a deviation of at least $`\epsilon n/3`$ in one color. Both summands have range of length at most one. Hoeffding's inequality within each color and a union bound give a failure probability at most $`3\exp(-2\epsilon^2 n/9)`$ per sum. In particular

```math
\Pr[S\lt p_0n\ \text{or}\ G\lt F_0 S]\le e^{-c n}
```

for some positive $`c`$ and all sufficiently large sizes, uniformly in the permutation. The labs can check the length. They never have to know $`G`$.

## 3. The price of fixing the label count

Randomly reorder the surviving pairs together, forgetting the old positions. Conditional on a length $`L`$ and target count $`h`$, the state $`\xi_{L,h}`$ is uniform over target placements with independent uniform nontarget labels elsewhere. This uses the independent twirls, including the randomization of all three nontarget labels. Put $`t=h/L`$ and

```math
W_t=t\Phi+(1-t)(I-\Phi)/3.
```

The tensor power $`W_t^{\otimes L}`$ contains exactly this conditional state at weight $`\Pr[\mathrm{Bin}(L,t)=h]`$. The count is a mode, so its mass is at least $`1/(L+1)`$, also at the endpoints. Therefore

```math
\xi_{L,h}\le(L+1)W_t^{\otimes L}.
```

Any fixed protocol's joint infidelity is a positive linear functional on input states, including all fallback outputs. It suffices to make this error exponentially small for every product comparator with $`t\ge F_0`$, using the **same** protocol at each length. The polynomial loss is then harmless. The comparator is an analysis tool, with no independence claim about the actual survivors.

## 4. One decoder for all good counts

On the product comparator, pair up survivors and run the [bilateral recurrence](../references/RELATED_WORK.md). Both parties apply controlled-NOT from the first pair to the second and measure their target qubits in the computational basis. Keep the control pair upon agreement, then twirl it again. For Bell labels given by a bit flip and a phase flip, agreement means the two bit flips coincide. The retained phase flip is their exclusive OR. Writing $`w=(1-t)/3`$ gives success probability and new overlap

```math
\begin{aligned}
P(t)&=(t+w)^2+4w^2,\\
T(t)&=(t^2+w^2)/P(t).
\end{aligned}
```

Both functions are increasing on $`[1/2,1]`$ by differentiation, and

```math
T(t)-t=\frac{(1-t)(2t-1)(4t-1)}{9P(t)}.
```

Iterate the lower bound starting at $`F_0`$ until the overlap exceeds 0.91. This takes finitely many rounds independent of block size. At lower bound $`t_i`$ and length $`L_i`$, retain the first $`\lfloor0.49 P(t_i)L_i\rfloor`$ successes or use the fallback if short. The expected count from disjoint pairs exceeds that budget by a linear margin for large lengths. A binomial tail bounds shortage exponentially. Conditional on the success pattern the kept pairs are independent copies of the updated state. Each of the finitely many lengths stays proportional to the starting length.

For the last $`l`$ pairs, use a random stabilizer syndrome with $`b=\lfloor l/4\rfloor`$ output qubits. Measure commuting stabilizer checks locally on Bob's register and their transposes on Alice's. Comparing signs reveals the Pauli error syndrome. Correct a representative of weight at most $`0.11l`$ if one exists. Map the two matched syndrome spaces to the logical bases, using conjugate bases on Alice. Correct identification leaves a maximally entangled logical state, since each syndrome subspace has dimension $`2^b`$.

For clarity, draw the checks by conjugating a fixed stabilizer by a uniform Clifford. Two distinct errors modulo phase have the same syndrome only if their difference belongs to the normalizer. The Clifford group acts transitively on nonzero Pauli labels. Thus the collision probability is

```math
\frac{2^{l+b}-1}{4^l-1}\le2^{-(l-b)}.
```

The number of candidate errors is bounded by $`2^{l[h_2(0.11)+0.11\log_2 3]}`$ by the binomial volume bound, with binary entropy $`h_2`$. The exponent per pair is below 0.675. Union bounding collisions for the actual error leaves exponential slack against 0.75. Exceeding the cutoff is exponentially unlikely for the product state since its error probability is below 0.09. Randomness is fresh and included in the overlap. Degenerate errors can only help this bound.

## 5. A fixed output

Budget the output using the smallest good initial length $`\lceil p_0 n\rceil`$. Discard excess logical pairs and supply a fixed separable output whenever a length check fails. The positive limiting coefficient before the final rate rounding is

```math
\frac{p_0}{4}\prod_i 0.49 P(t_i).
```

Choose any strictly smaller positive rate. Integer rounding costs only a constant for a fixed number of rounds. Combining the bad-count tail, the type bound and the uniform product error proves exponential joint reliability, including arbitrary long cycles. The [worked check](../verification/README.md) shows just how conservative the achievable coefficient can be.

The construction uses one reference qubit per traveler, ideal local quantum processing of at most a linear number of retained pairs at once, classical coordination and fresh randomness. Stabilizer processing may use sequential local syndrome ancillas. Enumerating candidate errors can take exponential classical time. The rate theorem counts transmissions and gives no efficient-decoding or finite-device claim.
