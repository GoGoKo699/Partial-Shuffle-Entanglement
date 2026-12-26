# When hidden routing acts like weaker depolarization

A qubit that arrives at the wrong address can still be correlated with other outputs. Yet under a two-site condition, independent noise approximates **the whole experiment** with an error bound independent of register size.

## A uniform comparison

Take a state on a reference and $`n\ge2`$ qubits. Each qubit pair has marginal $`I/4`$. Let $`\mathcal D_r`$ retain a qubit with probability $`r`$ and otherwise replace it by $`\tau=I/2`$. Pin a uniform $`k`$-subset and uniformly permute its complement, **including accidental fixed points**. Average over both choices. Call this channel $`S_k`$ and put $`p=k/n`$. Identical independent noise commutes with routing.

Use trace distance $`D`$ (half the trace norm of the difference). Both channels leave the reference untouched. For $`0\le r\lt1`$,

```math
\begin{aligned}
D\big(S_k\mathcal D_r^{\otimes n}(\rho),
         \mathcal D_{pr}^{\otimes n}(\rho)\big)
&\le r\sqrt{\frac{3}{2(1-r)}}\\
&\quad+\frac{3r^2}{8(1-r)} .
\end{aligned}
```

Thus the error is uniformly $`O(r)`$ as $`r\to0`$, even if the reference grows. The first term pays for replacing the shuffled complement. The second pays for forgetting the exact number of pins. Only the first needs the pair condition.

This sharpens a step in the [batch entropy argument](routing.md#the-relative-entropy-of-the-shuffled-outputs) for a different input constraint and noise law. A constant entropy bound or a multiplicative channel comparison would leave constant uncertainty in a binary decision probability.

## Replace the shuffled complement

Fix the pin set temporarily. Keep the pins noiseless together with the reference in $`R`$. Uniformly shuffle the remaining $`m=n-k`$ qubits. If $`m=0`$ this step costs zero. Otherwise apply noise to them, giving $`B_1,\ldots,B_m`$. Denote the resulting state by $`\omega`$. In nats, its relative entropy from $`\omega_R\otimes\tau^{\otimes m}`$ is a sum of terms

```math
D_{\rm rel}(\omega_{G B_i}\Vert\omega_G\otimes\tau),
\qquad G=R B_1\cdots B_{i-1}.
```

This follows by expanding the entropies and telescoping. To bound term $`i`$, expose independent survival choices **only for earlier outputs**. Keep the surviving set $`J`$ of earlier qubits perfectly, with $`H=RJ`$. Inserting white states for the others and forgetting the choices produces the original comparison. Joint convexity bounds the term by the average conditional cost.

### One term with quantum side information

Work just before the noise, with all $`L=m-|J|`$ sites outside $`J`$ in the complement still present as $`T`$, including those due for replacement. Call the state $`\eta`$. The selection of $`J`$ is independent of this state. The sites in $`T`$ remain interchangeable even with $`H`$ retained. For each Pauli axis $`a`$ define

```math
M_a=L^{-1}\sum_{s\in T}\sigma_a^{(s)},\qquad
X_a=\mathrm{Tr}_T[(I_H\otimes M_a)\eta].
```

For the joint state $`Q`$ of $`H`$ and the current noisy output, put $`W=\eta_H\otimes\tau`$. Interchangeability gives

```math
Q-W=\Delta=\frac r2\sum_a X_a\otimes\sigma_a.
```

Sandwich $`\eta`$ with the block column $`(I,M_a)^{\mathsf T}`$ and its adjoint and trace out $`T`$. Positivity gives the Schur complement bound

```math
\mathrm{Tr}(X_a\eta_H^{-1}X_a)
\le\mathrm{Tr}(\eta M_a^2)=1/L .
```

Inverses act on support. The equality uses the pair condition. The $`L`$ squares are identities and all cross terms have zero expectation. No pair condition given a measurement of $`H`$ is needed.

As in the [one-survivor estimate](routing.md#one-survivor-with-all-previous-survivors-retained), scalar Jensen in the two eigenbases gives $`D_{\rm rel}(Q\Vert W)\le\ln\mathrm{Tr}(Q^2 W^{-1})`$. Use $`\ln(1+t)\le t`$, the zero trace of $`\Delta`$ and Pauli orthogonality to get

```math
\begin{aligned}
D_{\rm rel}(Q\Vert W)
&\le\mathrm{Tr}(\Delta W^{-1}\Delta)\\
&=r^2\sum_a\mathrm{Tr}(X_a\eta_H^{-1}X_a)
\le 3r^2/L.
\end{aligned}
```

Keeping the current noise inside $`Q`$ yields a square in $`r`$.

### Sum the terms

The number of earlier survivors is dominated by a binomial with $`m-1`$ trials and probability $`r`$. Thus $`L`$ dominates $`1+\mathrm{Bin}(m-1,1-r)`$. Integrating gives

```math
\mathbb E(1/L)\le \int_0^1(r+(1-r)t)^{m-1}\,dt
=\frac{1-r^m}{m(1-r)}.
```

Summing costs at most $`3r^2/(1-r)`$ nats. Pinsker gives the first trace-distance term. Apply the noise on the pins and forget their positions on both sides. The comparison channel now applies $`\mathcal D_r`$ to exactly $`k`$ uniformly chosen sites and $`\mathcal D_0`$ elsewhere.

## Hide the count

Realize $`\mathcal D_0`$ by a uniform Pauli law $`U`$ on $`I,X,Y,Z`$, and $`\mathcal D_r`$ by $`V=(1-r)U+r\delta_I`$. Let $`C_j`$ be the symmetrized product law with $`j`$ factors $`V`$ and $`n-j`$ factors $`U`$. The resulting trace distance, even with a reference, is bounded by the total variation distance of the Pauli laws. For $`K\sim\mathrm{Bin}(n,p)`$, the average $`\mathbb E C_K`$ implements independent noise of visibility $`pr`$.

The second difference $`C_{j+2}-2C_{j+1}+C_j`$ has two signed factors $`V-U`$, with $`j`$ other factors $`V`$ and $`n-j-2`$ other factors $`U`$, all uniformly reordered. Mark each of the other $`n-2`$ slots independently with probability $`r`$. At a marked slot draw identity for a $`V`$ factor and a fresh uniform Pauli for a $`U`$ factor. All unmarked ordinary slots use $`U`$. Expose only the marked factors, their positions and draws. The two special slots are now uniform among

```math
d=2+\mathrm{Bin}(n-2,1-r)
```

remaining places. On these places the signed density relative to independent uniform Paulis is

```math
\frac{r^2}{d(d-1)}\sum_{a\ne b}Z_aZ_b,\qquad
Z_a=4\mathbf{1}_{\{P_a=I\}}-1.
```

The independent scores have mean zero and variance three. Only identical and reversed pairs survive in the square, giving second moment $`18r^4/[d(d-1)]`$. Also

```math
\mathbb E\frac1{d(d-1)}
=\frac{\Pr\{\mathrm{Bin}(n,1-r)\ge2\}}{n(n-1)(1-r)^2}
```

by shifting the binomial sum by two. Cauchy–Schwarz bounds every second difference in half the absolute sum norm by $`3r^2/[\sqrt{2n(n-1)}(1-r)]`$.

For $`k\lt n`$, subtract $`C_k+(K-k)(C_{k+1}-C_k)`$ from $`C_K`$. Telescoping the first differences in either direction bounds the remainder by the preceding norm bound times $`(K-k)(K-k-1)/2`$. The linear term averages to zero. The expected multiplier is $`np(1-p)/2\le n/8`$. Since $`n\ge2`$, the distance is at most $`3r^2/[8(1-r)]`$. For $`k=n`$ the laws agree. This proves the comparison.

## What a reader can infer

For a fair bit, impose the pair condition separately on each message and give the reader only the routed qubits. Each test changes its success by at most the comparison error. This bound is uniform, so optimization over tests and both encodings preserves it. [Locally Thermal Memory](https://github.com/GoGoKo699/Locally-Thermal-Memory/blob/bc2c6a536529711b467744f70be5c5f23fd45c6a/science/model.md#the-cutoff-theorem) supplies the intact-label theorem. Whenever $`r\to0`$ and $`pr\sqrt n-\sqrt{2\ln n}\to x`$, success tends to $`(1+\Phi(x))/2`$, where $`\Phi`$ is the standard normal CDF. This says nothing about Bell yield at fixed visibility.

Three checks locate the boundary.

- For $`n=3,k=1`$ the pair-uniform state $`(I+Z^{\otimes3})/8`$ is shuffle invariant. Its two outputs have distance $`13r^3/27`$. The comparison is approximate.
- Single-site uniformity permits an equal mixture of all up and all down. At $`r=1/\sqrt n`$ the total Z readout divided by $`\sqrt n`$ tends to an equal mixture of unit-variance Gaussians centered at $`\pm1`$. At half pinning the product comparison gives centers $`\pm1/2`$.
- A reference can store a copy of independent fair input signs. Then the mean correlation of one output with its reference sign at $`k\lt n`$ is $`r(k+1)/n`$ instead of $`rk/n`$. Linear order in $`r`$ is necessary for the reference-inclusive bound even at fixed size. The memory reader has no such record.

[Proof map](README.md) · [Finite checks](../verification/README.md)
