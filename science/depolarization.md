# Why a weaker pair can survive

[Scientific map](README.md) · [Model and criterion](model.md) · [Protocol](recovery.md)

A Bell pair gives the strongest initial correlation. Its traveling half is also completely unpolarized. When it lands in the wrong slot it looks exactly like white noise. A biased pair makes that background more predictable. A local filter can then suppress the background enough to reveal entanglement.

## The threshold

Let $`f`$ be the minimum fraction in the correct slots. Each arriving qubit independently undergoes depolarization with visibility $`\eta`$ between zero and one.

```math
\mathcal N_\eta(X)=\eta X+(1-\eta)\,\mathrm{Tr}(X)I/2.
```

Write $`s`$ for the traveling marginal. By rotation covariance we can take it diagonal with probabilities $`1-q,q`$, where $`0\lt q\le 1/2`$. Its Bloch length is $`r=1-2q`$. Put $`a=\eta f`$ and $`b=\eta(1-f)r`$. The [effective channel](model.md) transmits with coefficient $`a`$ and adds a diagonal matrix with entries

```math
u=(1-a+b)/2,\qquad v=(1-a-b)/2
```

times the trace of the input. Its normalized Choi state, partially transposed on Bob, has nonnegative corner entries and middle block

```math
\frac12\begin{pmatrix}v&a\\a&u\end{pmatrix}.
```

For a purified input the corresponding block is obtained by diagonal congruence with entries $`\sqrt{2(1-q)},\sqrt{2q}`$. Thus the [single-block theorem](model.md) gives positive rate precisely when

```math
4a^2\gt (1-a)^2-b^2.
```

| Allowed preparation | Condition for positive rate |
| --- | --- |
| Bell pairs | $`3\eta f\gt 1`$ |
| Arbitrary encoding | $`4\eta^2 f^2\gt (1-\eta)(1+\eta-2\eta f)`$ |

For Bell pairs set $`r=0`$. For the second row maximize the strict margin by taking $`r`$ towards one. A strict inequality persists at some full-rank marginal. At equality no choice works, including collective encodings by the [converse](converse.md). The exactly pure marginal cannot carry entanglement.

For $`\eta\gt 1/3`$ the unrestricted critical fraction is

```math
f_*=\frac{\sqrt{(1-\eta)(5+3\eta)}-(1-\eta)}{4\eta}.
```

This follows by solving the quadratic, whose left-minus-right difference increases for positive $`f`$. At visibility one any strictly positive guaranteed fraction suffices with optimized inputs. For visibility at most one third even perfectly ordered transmission has zero rate. At $`f=1`$ the two conditions coincide.

## A five-slot calculation

Fix $`\eta=3/4`$ and $`f=2/5`$. The unrestricted boundary is $`(\sqrt{29}-1)/12`$, about 36.54%. The Bell boundary is $`4/9`$, about 44.44%. Send copies of

```math
\sqrt{19/20}\,|00\rangle+\sqrt{1/20}\,|11\rangle.
```

For the average nominal pair let $`x=(1-q)v`$, $`y=qu`$ and $`z=a\sqrt{q(1-q)}`$. These are the populations on 01 and 10 and the coherence between 00 and 11. The partial transpose determinant on 01 and 10 is $`xy-z^2`$.

| Smaller Schmidt probability | Determinant | Significance |
| --- | ---: | --- |
| 1/2 | 13/1600 | Bell preparation has zero guaranteed rate |
| 1/20 | −25859/64000000 | The biased preparation has positive guaranteed rate |

Alice applies the successful filter $`\mathrm{diag}(\sqrt{y/x},1)`$ for the biased case. The two error populations become equal to $`y`$, and the coherence becomes $`z\sqrt{y/x}\gt y`$. Its average success probability at the promised fraction is $`14/59`$. The successful ensemble has Bell overlap about **0.505925**. Alice's reduced state stays fixed as the correct fraction grows, so the pass probability is constant. The unnormalized Bell advantage is increasing by the affine argument in [recovery](recovery.md). Thus the 23% and 0.505 cutoffs in the rate calculation have uniform slack. The [finite checks](../verification/README.md) reconstruct this result from all 20 permutations of five slots with exactly two fixed positions.

This example checks a marginal and a filter. It takes the [correlated recovery argument](recovery.md) to obtain a positive rate and the two distinct [upper bounds](converse.md) to exclude better thresholds. The arithmetic gives no guarantee of an efficient finite-size yield near the transition.
