# When does the yield grow with batch size?

At **45% hidden pins** and one clean qubit per five positions, the best two-way yield stays between two positive constants as the batch size grows. The same link with **49% hidden pins** allows a linear yield. The change occurs strictly above a critical fraction of about **48.0894%**.

## Model and result

Alice retains the references of local Bell pairs. Each of her $`n`$ travelers is a Bell half or one of at most $`\lfloor n/5\rfloor`$ clean zeros. She may apply one arbitrary unitary on the travelers alone. Choose a uniform set of $`k=\lceil fn\rceil`$ positions to pin. Uniformly permute the remaining $`m=n-k`$, allowing accidental matches. Hide both choices. On each output independently, apply a phase flip with probability $`1/8`$, then replace by $`I/2`$ with probability $`1/5`$. This unflagged noise $`\mathcal N`$ acts on Bloch vectors by $`A=\mathrm{diag}(3/5,3/5,4/5)`$.

Each batch is prepared separately and routed afresh. At fixed $`n`$ the labs process many independent batches by two-way LOCC, aiming for a fixed number of Bell pairs with vanishing joint error. Every batch counts. Write $`D_n(f)`$ for the optimum asymptotic ebits per supplied batch. Only then increase $`n`$.

This uses the hidden-set distribution from the [one-block converse](converse.md) as the actual law. Its polynomial comparison would still allow logarithmically many ebits. The present proof controls the relative entropy to a separable state by a **constant** with all of Alice's reference and all of Bob's systems included.

With binary entropy in bits, define

```math
\begin{aligned}
I(s)&=1-h_2((1+s)/2),\qquad I(s_*)=1/5,\\
g_f(s)&=(1-4f/5)^2-(6f/5)^2\\
&\quad -[4(1-f)s/5]^2 .
\end{aligned}
```

Here $`s_*\simeq0.5139922924`$ is the nonnegative solution. The function $`f\mapsto g_f(s_*)`$ decreases strictly from positive to negative on the unit interval. Its zero is $`f_*\simeq0.4808940482`$. For each fixed fraction,

```math
D_n(f)=
\begin{cases}
\Theta(1), & 0\le f\le f_*,\\
\Theta(n), & f_*\lt f\le1 .
\end{cases}
```

[Shuffled Qubit Purity Threshold](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3759c2d5345c623b812692a3e9c602ce8ed8d14/science/routing.md) proves the polarization and measurement bounds used below. Here we prove the whole-batch entropy bound and remove the cost of conditioning on the pin count. [Anonymous Bell Distillation](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/4cfdf9ceccb75d36d590b3b96a2e0798ec80d46b/science/routing.md) supplies both protocols. The exact yields within these orders remain open.

## Which replacement states break entanglement?

Let $`\tau_u=(I+u\cdot\sigma)/2`$, where $`\sigma`$ is the Pauli triple. Define two channels $`F=\mathcal N`$ and $`G_u(X)=\mathrm{Tr}(X)\mathcal N(\tau_u)`$. Their mixture is

```math
E_u=fF+(1-f)G_u .
```

This is a comparison channel. The physical state generally has correlations even when each nominal pair looks separable. The cutoff on $`u`$ is **before** physical noise.

Rotate around the phase axis to set $`u_y=0`$. Write $`a=3f/5`$, $`b=4f/5`$, $`(x,0,z)=(1-f)Au`$ and $`w=x^2+z^2`$. Four times the normalized Choi state after transposing the reference is

```math
\begin{pmatrix}
1+b+z & x & 0 & 0\\
x & 1-b-z & 2a & 0\\
0 & 2a & 1-b+z & x\\
0 & 0 & x & 1+b-z
\end{pmatrix}.
```

Its determinant is

```math
\begin{aligned}
(1-b^2-w)^2 &-4a^2(1+b)^2\\
&-4(b^2-a^2)z^2.
\end{aligned}
```

On $`|u|\le s\le1`$, both $`w`$ and $`z^2`$ are maximized at an axial pole. Since $`1-b^2-w\gt0`$ and $`b\ge a`$, the determinant is smallest there. At the pole the two outer entries are positive and the middle block has positive trace and determinant $`g_f(s)`$. Strict positivity gives a positive definite matrix throughout the connected ball, as no eigenvalue can cross zero. Equality follows by continuity from smaller $`f`$. Negative determinant at the pole gives a witness in the other direction. By the [two-qubit Choi criterion](model.md#the-one-qubit-test), the entire ball gives entanglement-breaking channels exactly when $`g_f(s)\ge0`$.

At 45% the proposed radius $`3/4`$ works. The worst middle determinant in the scaled axial test is

```math
0.64^2-0.54^2-0.33^2=0.0091.
```

A pure axial replacement instead gives $`-0.0756`$. So testing all possible input states without charging the purity budget would lose the conclusion.

## One estimate for all possible pin sets

The traveling state is a projector divided by its rank, which is at least $`2^{n-\lfloor n/5\rfloor}`$. For any given complement its marginal is bounded by $`2^{\lfloor n/5\rfloor-m}I`$. The dimension of a spin sector and the binomial entropy bound give

```math
\Pr(2j/m\gt s)
\le (m+1)^2 2^{\lfloor n/5\rfloor-mI(s)} .
```

At $`f=9/20,s=3/4`$ the exponent is negative and linear in $`n`$. The complement twirl separates the spin sectors even on matrix entries against the reference and pins. This limits the total weight of high spin. It neither bounds every labeled input nor turns the other sectors into products.

We use the stronger [polarization estimate](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3759c2d5345c623b812692a3e9c602ce8ed8d14/science/routing.md#a-common-estimate-before-the-pins-are-chosen) in the following form. Before choosing the pins, introduce three auxiliary Gaussian measurements of the global Pauli means, each with variance $`1/n`$. Call their outcomes $`t`$, the conditional joint input $`\eta_t`$ and the projection of $`t`$ onto the ball of radius $`s_*`$ the vector $`u(t)`$. These are proof variables. No record goes to either laboratory.

* For a uniform $`L`$-subset $`T`$ of all inputs independent of the measurements, write $`S_{a,T}`$ for the mean Pauli in direction $`a`$ on that subset. With a constant independent of the encoder,

```math
\mathbb E_{t,T}\sum_{a=x,y,z}
\mathrm{Tr}\,\eta_t(S_{a,T}-u_a I)^2
\le C/L.
```

* The delivered state $`\Omega`$ averaged over these measurements satisfies $`\Omega\ge p\omega`$ for the true delivered state $`\omega`$ and a fixed $`p\gt0`$ independent of size and encoder.

For the first bound, later measurements average to small collective rotations, so the total squared residual of the three means is at most $`15/n`$. The full-register spin tail controls clipping at the exact entropy radius. Sampling a uniform subset adds at most $`3/L`$. The second bound uses the full rank of the local noise Choi matrix. After normalization by its inverse square root, opposite small rotations have canceling linear terms. Pairing angles of order $`1/\sqrt n`$ gives a constant lower bound even after tensoring. This [return to the physical channel](https://github.com/GoGoKo699/Shuffled-Qubit-Purity-Threshold/blob/d3759c2d5345c623b812692a3e9c602ce8ed8d14/science/routing.md#returning-to-the-actual-channel) is needed because a measurement can destroy entanglement.

The estimate is made independently of the pin set. In particular, a product comparison using this estimate will not inadvertently encode the pin locations.

## The relative entropy of the shuffled outputs

Fix the outcomes and the set of pins. Write $`R`$ for Alice's reference together with the **unprocessed pinned travelers**. Twirl only the other $`m`$ sites. Call this state $`\rho`$. It is permutation invariant on those sites even with $`R`$ present. Compare it to

```math
\rho_R\otimes\tau_u^{\otimes m},
\qquad u=u(t).
```

Apply the same physical noise to both states, including the pins. We will bound their relative entropy averaged over pin sets and outcomes. Use base-two logarithms.

### One survivor with all previous survivors retained

For joint convexity, expand the replacement part of the noise on the complement in both states using the same random mask. The phase flips commute with replacement, so one can first discard the replaced sites and later insert white qubits. By data processing, it suffices to compare the surviving sites and $`R`$ **before** phase flips and pin noise. Mask and pin set are averaged out in the final comparison.

For $`l`$ survivors in any fixed order, write $`B^i=B_1\cdots B_i`$. Expanding the logarithm of a tensor product and telescoping the entropies gives

```math
\begin{aligned}
&D(\rho_{RB^l}\Vert \rho_R\otimes\tau_u^{\otimes l})\\
&\quad=\sum_{i=1}^l
D(\rho_{HB_i}\Vert\rho_H\otimes\tau_u),
\end{aligned}
```

where $`H=RB^{i-1}`$ in term $`i`$. In the underlying state keep all $`L=m-i+1`$ remaining systems, including the ones that will be discarded. Denote this remaining register by $`T`$. Its permutation symmetry, with $`H`$ fixed, is the key. Define

```math
\begin{aligned}
O_a&=S_{a,T}-u_a I,\qquad
X_a=\mathrm{Tr}_T[(I_H\otimes O_a)\rho],\\
Q&=\rho_{HB_i},\qquad W=\rho_H\otimes\tau_u,\\
\Delta&=Q-W=\tfrac12\sum_a X_a\otimes\sigma_a .
\end{aligned}
```

The last equality uses the Pauli expansion. In the partial trace we may replace a single Pauli on the next site by the mean over all remaining sites. The off-diagonal blocks of the following positive matrix are equal by cyclicity on the traced register. Suppressing identities on $`H`$, we have

```math
\mathrm{Tr}_T
\left[
\begin{pmatrix}I\\O_a\end{pmatrix}\rho
\begin{pmatrix} I&O_a\end{pmatrix}
\right]
=
\begin{pmatrix}
\rho_H&X_a\\
X_a&\mathrm{Tr}_T(O_a\rho O_a)
\end{pmatrix}.
```

Taking the Schur complement on the support of $`\rho_H`$ gives

```math
\mathrm{Tr}(X_a\rho_H^{-1}X_a)
\le\mathrm{Tr}(\rho O_a^2).
```

To bound the entropy increment, use

```math
\begin{aligned}
D(Q\Vert W)
&\le\log_2\mathrm{Tr}(Q^2W^{-1})\\
&\le\mathrm{Tr}(\Delta W^{-1}\Delta)/\ln 2\\
&\le\frac4{\ln 2}\sum_a\mathrm{Tr}(\rho O_a^2).
\end{aligned}
```

Indeed, for eigenpairs $`(q_i,v_i)`$ and $`(w_j,z_j)`$ of the two states, apply scalar Jensen to $`\log_2(q_i/w_j)`$ with weights $`q_i|\langle v_i,z_j\rangle|^2`$. The inverse is on support, since $`Q`$ is supported on the support of $`\rho_H`$ tensored with a qubit and $`\tau_u\ge I/8`$. The second step uses $`\mathrm{Tr}\,\Delta=0`$ and $`\ln(1+x)\le x`$. The third uses $`\tau_u^{-1}\le8I`$, Pauli orthogonality and the Schur bound. No commutation between side information and the deviation operators is assumed.

### Why the sum stays bounded

After averaging the uniform pin set and the shuffle, the sites entering the final second moment are a uniform $`L`$-subset of all inputs, independently of the readings. Earlier sites drop out of that moment by the trace. Thus the averaged increment costs at most $`4C/(L\ln 2)`$.

If $`d=m-l`$ is the number of replacements in the complement, the sum over survivors costs a constant times $`H_m-H_d`$, where $`H_j`$ is the harmonic number and $`H_0=0`$. Since $`d`$ is binomial with parameters $`m,1/5`$,

```math
\begin{aligned}
\mathbb E(H_m-H_d)
&=\int_0^1\frac{(4/5+x/5)^m-x^m}{1-x}\,dx\\
&=\sum_{j=1}^m\frac{(4/5)^j}{j}\le\ln 5 .
\end{aligned}
```

The second identity follows by subtracting the two integrals of $`1-x^m`$ divided by $`1-x`$ after a linear substitution. Without replacements this argument costs $`H_m`$. For example, the uniform classical mixture of balanced strings on even $`m`$ has total collective variance $`2/m`$, but its relative entropy to white product is $`m-\log_2\binom{m}{m/2}`$, which grows logarithmically.

## Hiding the exact number of pins

For fixed $`t`$ the noisy comparison averaged over the pin set is the output on $`\eta_t`$ of a channel $`C_{k,u}`$. It applies $`F`$ on a uniform set of $`k`$ positions and $`G_u`$ elsewhere. The reference is untouched. Write $`\Sigma`$ for this comparison averaged over $`t`$. The preceding argument and joint convexity give $`D(\Omega\Vert\Sigma)=O(1)`$. We still need a separable comparison. Revealing the actual pinned positions would spoil that step.

For $`0\lt f\le f_*`$ we prove, in completely positive order,

```math
C_{k,u}\preceq_{\mathrm{CP}} B_f E_u^{\otimes n}
```

with $`B_f`$ independent of $`n`$ and $`u`$. For $`f=0`$ equality holds with factor one. Use consistent normalized Choi matrices $`J`$ and put

```math
M=J(E_u),\qquad
P=M^{-1/2} fJ(F) M^{-1/2}.
```

The other weighted branch gives $`I-P`$. Both are positive definite because replacement gives full-rank outputs and the noise has positive definite Choi matrix. Compactness of the closed ball puts every eigenvalue of $`P`$ in $`[\epsilon,1-\epsilon]`$ for some $`\epsilon\gt0`$ at fixed interior $`f`$. This step concerns the original Choi matrix, which stays invertible even when its partial transpose is singular.

Normalize the independent-pin expansion by $`(M^{-1/2})^{\otimes n}`$ on both sides. In a product eigenbasis of $`P`$ the term for exactly $`k`$ pins now has eigenvalues equal to point probabilities of sums of independent Bernoulli variables with parameters $`p_i`$ from that interval. Each probability is at most

```math
\begin{aligned}
&\frac1{2\pi}\int_{-\pi}^{\pi}
\prod_i|1-p_i+p_i e^{ix}|\,dx\\
&\le\frac1{2\pi}\int_{-\pi}^{\pi}
e^{-2n\epsilon(1-\epsilon)\sin^2(x/2)}\,dx
=O(n^{-1/2}).
\end{aligned}
```

Use Fourier inversion and $`\sin(|x|/2)\ge |x|/\pi`$ on this interval. Before normalization the term was $`J(C_{k,u})`$ multiplied by the binomial mass at $`k`$ for parameter $`f`$. That mass is $`\Theta_f(n^{-1/2})`$ by Stirling since the rounding error is less than one. Dividing and reversing the congruence proves the claimed constant comparison. Keeping the independent parameter at $`f`$ avoids shifting the entanglement-breaking test at equality.

## From one batch to an arbitrary joint decoder

Apply $`E_{u(t)}^{\otimes n}`$ to the travelers of $`\eta_t`$ and average over the measurement results to get $`\zeta`$. It is separable across Alice and Bob since each channel breaks entanglement. The comparison gives $`\Sigma\le B_f\zeta`$. Operator monotonicity of the logarithm, with a vanishing positive regularization if needed, yields

```math
D(\Omega\Vert\zeta)
\le D(\Omega\Vert\Sigma)+\log_2 B_f=O(1).
```

Write $`\Omega=p\omega+(1-p)\xi`$ using the Gaussian comparison. The entropy gain from mixing is at most $`h_2(p)`$, so

```math
pD(\omega\Vert\zeta)
\le D(\Omega\Vert\zeta)+h_2(p).
```

This controls the actual delivered state uniformly over encoders. For $`b`$ independent batches the product comparison costs at most $`b`$ times this uniform constant after division by $`p`$. Two-way LOCC preserves separability. Test the output against the target of $`q`$ Bell pairs. The comparison passes with probability at most $`2^{-q}`$, by the maximal product overlap. If the real protocol passes with probability $`v`$, data processing for the binary test gives

```math
vq-h_2(v)\le bD(\omega\Vert\zeta)
```

for identical preparations, or the corresponding sum for different independent preparations. Taking $`v\to1`$ at fixed batch size proves the constant upper bound.

## Two ways to use the channel

A fresh independent shuffle at Bob makes the routing uniform even conditional on the first permutation. Encoding a Bell qubit into two adjacent levels at equatorial spin fraction $`0.513`$ costs $`I(0.513)\lt1/5`$. The [counted recovery](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/4cfdf9ceccb75d36d590b3b96a2e0798ec80d46b/science/routing.md#deliberately-reshuffling) gives about **0.000020155 ebits per supplied batch**, including all failures. The fully shuffled optimum stays bounded. At 45% retaining positions can at most change the constant.

For $`f\gt f_*`$ reserve a small fixed fraction $`\alpha`$ of Bell pairs as probes. Map the remaining occupied basis into a computational weight class with axial bias $`s`$ slightly below $`s_*`$. The entropy inequality $`I(s)\lt1/5`$ leaves enough strings even after reserving probes. A probe receives its own qubit with probability $`(k+1)/n`$ when $`k\lt n`$, including accidental matches, and certainly when $`k=n`$. A wrong arrival has limiting bias $`(1-\alpha)s`$ in the averaged marginal. Choose the constants so $`g_f((1-\alpha)s)\lt0`$. Each probe then admits a filter with a fixed fidelity advantage.

[Distill each probe list](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/blob/4cfdf9ceccb75d36d590b3b96a2e0798ec80d46b/science/routing.md#distilling-correlated-probes) across independent batches. Even if lists are correlated, at fixed $`n`$ a union bound for the commuting target projectors gives vanishing joint error. This gives linear yield, matching the dimension bound. A reused permutation, a flag for correct positions or pooling clean inputs across preparations changes the experiment.

[Scientific overview](README.md) · [Matrix checks](../verification/README.md#hidden-pins-and-a-clean-slot-budget) · [Learning guide](../learning/README.md)
