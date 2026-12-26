# Why collective processing cannot move the boundary

[Theorem and definitions](model.md) · [Recovery](recovery.md) · [Finite checks](../verification/README.md)

An individual pair with positive partial transpose would be insufficient evidence. The other slots might collectively reveal its partner. Here the upper bounds act on the whole received state and include the reference and the final two-way decoder.

## A hard distribution supported on the promise

Pin a uniformly random set of $`k=\lceil fn\rceil`$ positions. Uniformly shuffle the other $`m=n-k`$ positions, allowing additional fixed points. Hide both choices. Every permutation realized this way is allowed, so the worst overlap is at most this average. Write

```math
C_m=\binom{m+3}{3},\qquad
p_k=\Pr[\mathrm{Bin}(n,f)=k].
```

The endpoints have $`p_k=1`$. For fixed interior $`f`$, Stirling's formula gives $`p_k=\Theta_f(n^{-1/2})`$ since the rounding error is bounded by one. We will compare hiding this subset with independently pinning each slot with probability $`f`$. Conditioning the latter on exactly $`k`$ pins leaves a uniform subset. Dropping all other counts costs at most a factor $`1/p_k`$ for any positive test.

We prove the following bounds on the hard distribution's mean overlap with a maximally entangled target of dimension $`M`$.

| Hypothesis | Upper bound |
| --- | --- |
| Every effective channel is entanglement breaking, arbitrary input | $`C_m/(p_k M)`$ |
| The effective channel at the prescribed marginal is entanglement breaking, identical purified inputs | $`\sqrt{C_m/(p_k M)}`$ |

Both give exponential decay at every positive rate. More quantitatively, a fixed positive lower bound on worst-case overlap implies at most logarithmically many output ebits under the corresponding hypothesis.

For the uniform prior with **exactly** $`k`$ fixed points, condition the shuffle on the remaining positions having no fixed points. This event depends only on that shuffle. Its probability is $`\sum_{i=0}^m(-1)^i/i!`$ by inclusion-exclusion, at least one third for $`m\ge2`$. Each feasible permutation then has one choice of the fixed subset, so this is the desired uniform law. Multiply either bound by at most three, using nonnegativity of overlap. The case $`m=0`$ is deterministic and $`m=1`$ is infeasible for this exact-count prior.

## An arbitrary input

Write $`\mathcal T_m`$ for the full uniform permutation twirl. Let $`\mu`$ be the distribution of a qubit state obtained by tracing one qubit out of a Haar random pure two-qubit state. Define

```math
\Omega_m=\int s^{\otimes m}\,d\mu(s).
```

We need the completely positive order inequality

```math
\mathcal T_m\preceq_{\mathrm{CP}} C_m\mathcal R_{\Omega_m}.
```

The difference of the right and left sides is completely positive. This strength lets the pinned qubits and Alice's reference stay entangled with the shuffled inputs. The particular mixture of tensor powers will matter when we hide the pin locations.

### Proof of the comparison

Use the Schur decomposition of $`m`$ qubits into spin spaces $`U_j`$ of dimension $`d_j=2j+1`$ and permutation irreducibles $`V_j`$ of dimension $`h_j`$. The Hilbert space is the direct sum of $`U_j\otimes V_j`$. The symmetric group acts on the second factors by inequivalent irreducibles. We use a conjugate basis for reference spaces.

By Schur's lemma the twirl discards off-diagonal sectors, acts identically on spin and replaces the multiplicity by $`I_{V_j}/h_j`$. Use an **unnormalized** Choi matrix $`J_m`$, built from the vector $`\sum_x |x\rangle|x\rangle`$. Only equal input and output spin sectors occur. Within sector $`j`$, up to reordering factors, the block is

```math
|\Gamma_j\rangle\langle\Gamma_j|
\otimes I_{V_j^{\mathrm{in}}}
\otimes I_{V_j^{\mathrm{out}}}/h_j,
```

where $`\Gamma_j`$ is the unnormalized entangled vector of the two spin factors. Its squared norm is $`d_j`$, so the block norm is $`d_j/h_j`$.

Now take two copies of the register, called B and E, and project onto simultaneous permutation invariants. This is the symmetric projector on $`m`$ copies of a four-dimensional pair. It has rank $`C_m`$ and equals $`C_m`$ times the Haar average of a pure pair raised to the $`m`$th tensor power. This last identity follows by unitary invariance on the irreducible symmetric space and normalization by its trace. Tracing E gives $`C_m\Omega_m`$.

The same projector can be evaluated in Schur coordinates. Permutation matrices are real, so one can use a conjugate decomposition on E. Invariants occur only for matching sectors. The spin factors are unrestricted, and the two multiplicity factors share a single normalized invariant maximally entangled vector, by Schur's lemma. Tracing E therefore gives the following block on B.

```math
(C_m\Omega_m)_j=(d_j/h_j)\,I_{U_j\otimes V_j}.
```

Thus $`J_m\le I_{\mathrm{in}}\otimes C_m\Omega_m`$, which is precisely the claimed completely positive comparison by the Choi criterion. For zero sites both sides are the scalar identity. The constant is exact for this comparator since the largest block eigenvalues agree.

### Hiding the pinned subset

Apply the comparison on the complement of each subset, leave its pinned inputs intact, and apply the physical noise. Average over subsets. At each fixed $`s`$ in the integral, the resulting channel apart from $`C_m`$ is the term conditioned on exactly $`k`$ pins in the expansion of $`\mathcal E_{f,s}^{\otimes n}`$. All terms are completely positive. Hence for the noisy channel averaged over the hard distribution,

```math
\overline{\mathcal C}
\preceq_{\mathrm{CP}}
\frac{C_m}{p_k}\int\mathcal E_{f,s}^{\otimes n}\,d\mu(s).
```

If all the effective channels break entanglement, the normalized mixture on the right does so even for an entangled input across all positions. LOCC preserves separability. A separable state has overlap at most $`1/M`$ with the target, by Cauchy–Schwarz on each pure product component. This proves the first bound. The common state $`s`$ inside each tensor power is essential. Replacing every wrong qubit by white noise would miss polarized preparations.

## A fixed input

To distinguish the Bell threshold, we must keep the actual traveling marginal $`s`$ instead of ranging over all states. Choose Schmidt bases and assume full rank as in the theorem. A change of basis can be absorbed into the physical noise. On the shuffled complement let $`\rho`$ be the full twirl of the purified links on Bob and put $`\sigma=(s^{\mathsf T}\otimes s)^{\otimes m}`$ with factors grouped by lab.

Sandwiching each permuted pure vector by $`\sigma^{-1/4}`$ removes its Schmidt coefficients. Indeed the two inverse fourth roots multiply to the inverse square root of each string probability because permuting a string preserves that probability. Hence

```math
\sigma^{-1/4}\rho\,\sigma^{-1/4}=J_m,\qquad
\mathrm{Tr}(J_m^2)=C_m.
```

The trace identity follows by summing $`d_j^2`$ from the Choi blocks and using the invariant-space rank above. Alternatively, the squared inner product of two vectorized permutations is four to the number of cycles of their relative permutation. Its mean is $`4\cdot5\cdots(m+3)/m!`$ by inserting each new symbol into an existing cycle or starting a new one.

For a particular subset, tensor both states with the same pure pairs on its pinned positions. Denote the results by $`\rho_S,\sigma_S`$. The same squared norm holds, taking inverses on support. Pull the target overlap back through noise and the entire decoder to an effect $`0\le H\le I`$. By Hilbert–Schmidt Cauchy–Schwarz,

```math
\begin{aligned}
(\mathrm{Tr}\,H\rho_S)^2
&\le C_m\,\mathrm{Tr}
  (H\sigma_S^{1/2}H\sigma_S^{1/2})\\
&\le C_m\,\mathrm{Tr}(H\sigma_S).
\end{aligned}
```

For the second step use $`\sigma_S^{1/2}H\sigma_S^{1/2}\le\sigma_S`$. Averaging and applying scalar Cauchy–Schwarz bounds the square of the mean score by $`C_m`$ times the mean reference score. Under independent pinning the reference after noise is exactly $`\omega_f^{\otimes n}`$. If the test at this $`s`$ is PPT it is separable, so conditioning on the pin count bounds the mean reference score by $`1/(p_k M)`$. Taking a square root proves the second bound.

This is the step that excludes recovery of a positive Bell-input rate by learning hidden correlations collectively. It applies even if the decoder sacrifices some slots to diagnose the permutation.
