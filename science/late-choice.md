# One stored reference, two possible uses

A source sends n copies of an unknown pure qubit u. The encoder keeps an unrestricted
classical record and at most D quantum levels on each branch. A shared laboratory
frame is available. There is no prior entanglement or other quantum link. Only after
storage does the receiver learn which of two operations to perform.

- **Return.** Produce n qubits. F is the worst-direction probability that they pass
  the projection onto the original product state.
- **Compare.** Receive one more qubit. A click is forbidden for every identical input.
  The minimum click probability on an orthogonal input is η.

Each score includes every branch. There is no required accuracy for a direction
estimate. The receiver performs just the requested operation.

**Theorem.** As n grows, one encoder attains both F → 1 and 1 − η = O(1/n) exactly
when D − log₂ log₂ n → ∞. In fact the comparison deficit can be asymptotic to
1/(n+1), the full-storage value. Exact equality at finite n still needs n+1 levels.

The difference is in *levels*. [Comparison alone](dimension.md) needs only a bounded
excess over log₂ log₂ n to recover the order. [Whole-block return alone](https://github.com/GoGoKo699/Quantum-Measurement-Retention/blob/c30a07afc6ac9ffb397312b925319da5f56ceecc/science/result.md)
can approach unit fidelity with arbitrarily slowly diverging dimension. Choosing
between them after encoding gives a stronger requirement than either separate bound.

## Two scores for one filter

Use decreasing positive weights λ₁ through λᵣ of sum one, with r at most D and n+1.
Rotate the reference uniformly, keep the rotation in the record and apply the
[Dicke filter](comparison.md) with amplitudes √λᵢ on excitation numbers i−1.
Its Kraus density includes a factor √(n+1). For comparison rotate the test identically
and project onto the inverse-weighted lower-spin directions. For return embed the
coordinates in the Dicke basis and undo the rotation.

The rotation makes both scores independent of u. One can also use a finite weighted
orbit by preserving completeness and the two score operators together by convexity.
The comparison deficit and return fidelity of this protocol are

```math
\begin{aligned}
e(\lambda)&=\lambda_r+\sum_{i=1}^{r-1}
(\lambda_i-\lambda_{i+1})\frac{i\lambda_i}{i\lambda_i+(n+1-i)\lambda_{i+1}},\\
F&=x^\mathsf{T} B x,\qquad x_j=\sqrt{\lambda_{j+1}},\quad 0\le j\lt r .
\end{aligned}
```

Pad x with zeros through index n. The [return matrix](https://github.com/GoGoKo699/Quantum-Measurement-Retention/blob/c30a07afc6ac9ffb397312b925319da5f56ceecc/science/model.md)
has entries Bᵢⱼ equal to n+1 times the integral on [0,1] of pᵢ(t)pⱼ(t), where
pᵢ(t) is the binomial probability of i successes in n trials at probability t.
The integral squares the overlap amplitude of the returned state with the original.
In particular B is symmetric, nonnegative and stochastic.

## Why a bounded excess fails

Suppose the overall deficit is at most C/n, taking C at least one. Work along any
subsequence on which D ≤ log₂ log₂ n + A for a fixed A. Refine the encoder into
individual Kraus maps M, each weighted by its squared Hilbert–Schmidt norm divided
by n+1. The weights sum to one. For each map normalize its input effect M†M to
trace one and take λ to be its nonzero eigenvalues in decreasing order.

The [branch comparison bound](comparison.md) says that the mean of e(λ) is at
most the actual deficit averaged over directions, hence at most C/n. This uses
positivity of all contributions to the forbidden click. At least half the weight
therefore lies on branches with e(λ) ≤ 2C/n. The last weight on each such branch
is at most 2C/n. By the [successive-weight inequality](dimension.md), every earlier
weight satisfies

```math
\lambda_i\le\max\{8C/n,\sqrt{16C\lambda_{i+1}}\}.
```

Induction backward from r gives a uniform envelope for the weights.

```math
\lambda_i\le16C\exp(-2^{i-r}\ln n)
\le16C\exp(-2^{i-A}\ln 2).
```

The last bound has a summable tail independent of n. Choose a fixed M₀ so the
sum beyond M₀ is below 1/2. Each of these branches has λ₁ ≥ 1/(2M₀).

Can the return decoder split a large leading weight into harmless pieces?
For a normalized encoder effect ρ, the normalized effects of its compositions
with the return Kraus maps average to ρ, weighted by their relative traces.
Thus their mean largest eigenvalue is **at least** the largest eigenvalue of ρ.
The decoder outcomes enter only this analysis of return. No such outcome is
available to the comparison apparatus.

Across all refined return branches the mean largest eigenvalue is at least
1/(4M₀). Consequently a fixed positive fraction have largest eigenvalue at
least δ = 1/(8M₀). Replace any leakage outside the symmetric space by a symmetric state before
resolving the decoder outcomes. This can only improve fidelity. For each refined
branch let y be the decreasing vector of square roots of its normalized eigenvalues.
The [ordered return bound](https://github.com/GoGoKo699/Quantum-Measurement-Retention/blob/c30a07afc6ac9ffb397312b925319da5f56ceecc/science/result.md#from-channels-to-short-vectors)
bounds its contribution per unit weight by yᵀBy.

Choose an integer k ≥ 4/δ independent of n. For large n, y₀ ≥ √δ and
yₖ ≤ 1/√(k+1). The stochastic identity gives

```math
\begin{aligned}
1-y^\mathsf{T}By&=\frac12\sum_{i,j}B_{ij}(y_i-y_j)^2\\
&\ge B_{0k}\,\delta/4,\\
B_{0k}&=\frac{n+1}{2n+1}\frac{\binom nk}{\binom{2n}k}
\longrightarrow 2^{-k-1}.
\end{aligned}
```

This forces a positive gap even in average fidelity. The argument works with
integrals over records as well as finite sums. See the [decoder analysis](https://github.com/GoGoKo699/Quantum-Measurement-Retention/blob/main/science/late-choice.md)
for the refinement step and a two-copy example.

## A broad prefix and a short tail suffice

Let T be the ceiling of log₂ log₂ n. Take L = min(D−T, ⌊√n⌋), which now tends
to infinity. For sufficiently large n set r = L+T and normalize the following
weights by their sum W.

```math
w_i=(L+1-i)^2\quad(1\le i\le L),\qquad
w_{L+t}=q_t=2^{-t}\exp(1-2^t)\quad(0\le t\le T).
```

Both formulas give one at the junction. W has order L³. The prefix amplitudes
fall linearly to control return error. The rapidly falling tail controls the
terminal penalty of comparison.

For comparison, discard the positive first term of each denominator to get

```math
e(\lambda)\le\frac{q_T}{W}+\frac{1}{n+1-r}
\sum_{i=1}^{r-1} i(\lambda_i-\lambda_{i+1})\frac{\lambda_i}{\lambda_{i+1}} .
```

Here n q_T is bounded because 2ᵀ ≥ log₂ n. Inside the prefix, split the ratio
as one plus the relative drop. The sum from the ones is at most one by
telescoping. For i below L the squared drop of wᵢ divided by wᵢ₊₁ is at most
nine, so the extra sum is O(L²/W). For the tail starting at i = L use
qₜ²/qₜ₊₁ = exp(1) × 2¹⁻ᵗ. Its contribution is O(L/W) by geometric summation.
Since r = o(n), the upper bound times n tends to at most one. The full-storage
lower bound 1/(n+1) supplies the matching limit.

For return, keep just the first L amplitudes of x in a vector z padded by
zeros. Nonnegative entries imply F ≥ zᵀBz. The omitted squared norm is O(1/W).
The stochastic identity for z now has left side ‖z‖² − zᵀBz. Each squared
difference is at most (i−j)²/W and vanishes if both indices are at least L.

Row i of B draws a beta variable of parameters i+1 and n−i+1, then a binomial
count J with n trials at that probability. Its mean is n(i+1)/(n+2), within
one of i. Its variance is

```math
\frac{n(i+1)(n-i+1)(2n+2)}{(n+2)^2(n+3)}\le 2(i+1).
```

Summing the second moments of J−i over i below L gives O(L²). Therefore the
return loss is O(L²/W) = O(1/L), proving the claim.

## A finite test

With n = 2 and weights 4/5 and 1/5, the same storage gives F = 4/5 and η = 2/5.
The [worked example](../learning/bridge.md#one-filter-two-possible-uses) and
[checks](../verification/README.md#late-choice) use both decoders on this input.

[Overview](../README.md) · [Comparison proof](comparison.md) · [Memory threshold](dimension.md)
