# Compressing a reference for an error-free comparison

A laboratory receives $`n\ge1`$ identical copies of an unknown pure qubit $`|u\rangle`$.
Before a test qubit arrives, it can retain an arbitrary classical record and a quantum
system of dimension at most $`D`$ on each branch. No other quantum information crosses
this delay. The test asks if a pure qubit $`|v\rangle`$ differs from $`|u\rangle`$.
A click certifies a difference. A click on $`v=u`$ is forbidden for every $`u`$. No
click makes no assertion.

The click effect on the test qubit must have the form $`\eta(u)(I-|u\rangle\langle u|)`$
by positivity. Thus on any pure test its probability is $`\eta(u)(1-|\langle u|v\rangle|^2)`$.
We maximize $`\eta=\inf_u\eta(u)`$ over all encoders and late measurements. The late
decoder may depend on the classical record. All copies and all branches count.

## Finite optimization

Write $`d=\min(D,n+1)`$. The optimum deficit is

```math
\begin{aligned}
1-\eta_*&=\min_{\lambda}
\left[\lambda_d+
\sum_{m=1}^{d-1}(\lambda_m-\lambda_{m+1})b_m\right],\\
b_m&=\frac{m\lambda_m}{m\lambda_m+(n+1-m)\lambda_{m+1}} .
\end{aligned}
```

The minimum ranges over decreasing nonnegative lists of sum one. Terms with two zeros
are zero. The optimum therefore needs only $`d`$ real numbers. For classical storage
alone there is no click. For one qubit of storage the optimum is $`(n+1)/(1+\sqrt n)^2`$,
by minimizing over two weights in ratio $`\sqrt n:1`$. Full storage gives $`n/(n+1)`$.

## A single branch and its best late effect

The reference occupies $`S=\mathrm{Sym}^n(\mathbb C^2)`$ of dimension $`n+1`$. In $`S\otimes\mathbb C^2`$
let $`K`$ be the orthogonal complement of the fully symmetric space. The two spin sectors
have dimensions $`n`$ and $`n+2`$. The forbidden vectors $`u^{\otimes(n+1)}`$ span the
latter sector. The effect of a successful branch must be supported on $`K`$. This follows
by positivity even after refining the encoder to individual Kraus operators. For continuous
records take densities relative to the trace measure of the instrument and first impose
the null condition on a countable dense set of $`u`$.

Normalize each nonzero encoding Kraus map $`A`$ so that $`\rho=A^*A`$ has trace one.
Its statistical weight in the argument is the original squared Hilbert–Schmidt norm
divided by $`n+1`$, and these weights sum to one. Its pulled-back click effect $`F`$
satisfies $`0\le F\le\rho\otimes I`$ and is supported on $`K`$. Conversely these inequalities
suffice by applying the pseudoinverse of $`A`$ on its support to construct the late
effect. Set $`R=\mathrm{ran}\rho`$, $`K'=K\cap(R\otimes\mathbb C^2)`$, and $`L=(\rho^{-1/2}\otimes I)K'`$
using the inverse on $`R`$. The largest feasible $`F`$ is

```math
F=(\sqrt\rho\otimes I)\Pi_L(\sqrt\rho\otimes I).
```

Indeed conjugation by the inverse square root gives an effect bounded by the identity
and supported on $`L`$.

Averaging the original click operator over simultaneous rotations produces a scalar
times $`\Pi_K`$ because $`K`$ is irreducible. The scalar equals the total trace divided
by $`n`$. On $`u^{\otimes n}\otimes u^\perp`$ the expectation of $`\Pi_K`$ is $`n/(n+1)`$
by symmetrization. Consequently the mean efficiency is the weighted mean of the normalized
branch traces $`\mathrm{Tr}F`$. Conversely every single normalized seed gives this constant
efficiency after applying the Haar orbit of the encoder with Kraus density $`\sqrt{n+1}A U^{\otimes n}`$
and rotating the test by the same $`U`$. The first-stage completeness relation follows
by irreducibility on $`S`$. A finite orbit sample with positive weights suffices by
convexifying the two averaged operators, completeness and click, in finite dimension.
Hence it suffices to maximize the single-branch trace.

## Why the Dicke basis attains every prefix bound

Use positive eigenvalues $`\lambda_1\ge\cdots\ge\lambda_r`$ of $`\rho`$ and write $`P_m`$
for the projection onto its first $`m`$ eigenvectors tensored with the identity on the
test. Let $`W_m=\mathrm{Tr}(P_m\Pi_L)`$. For $`m\lt r`$ put $`b=\lambda_m/\lambda_{m+1}\ge1`$.
If a unit vector in $`K'`$ has squared projection $`x`$ onto $`P_m`$, its image under
$`\rho^{-1/2}\otimes I`$, after normalization, has squared projection at most

```math
h_b(x)=\frac{x}{x+b(1-x)} .
```

Indeed the prefix squared norm can grow by at most $`1/\lambda_m`$, and the outside
squared norm grows by at least $`1/\lambda_{m+1}`$. The min-max characterization of
eigenvalues, transporting subspaces by the invertible map between $`K'`$ and $`L`$,
bounds each eigenvalue of the compression of $`P_m`$ to $`L`$ by $`h_b`$ applied to
the corresponding eigenvalue on $`K'`$.

The latter eigenvalues lie in $`[0,1]`$ and sum to at most $`mn/(n+1)`$, since tracing
out the test in $`\Pi_K`$ gives $`nI_S/(n+1)`$. The function $`h_b`$ is increasing and
convex, so the sum of the transformed eigenvalues is largest with $`m-1`$ ones and a
single remainder $`1-m/(n+1)`$, padding with zeros if needed. Therefore

```math
m-W_m\ge\frac{m\lambda_m}{m\lambda_m+(n+1-m)\lambda_{m+1}}.
```

Also $`W_r=\dim K'\le r-1`$ by integrality of the dimension and the same trace bound.
Summing by parts in $`1-\mathrm{Tr}F`$ gives the displayed lower bound on the deficit.

Choose the eigenvectors as the first $`r`$ Dicke states $`|0\rangle,\ldots,|r-1\rangle`$
of the reference, indexed by excitation count. The space $`K'`$ has orthonormal basis indexed by $`1\le m\le r-1`$

```math
\frac{\sqrt{n+1-m}\,|m-1\rangle|1\rangle-
\sqrt m\,|m\rangle|0\rangle}{\sqrt{n+1}} .
```

The inverse scaling preserves orthogonality. Exactly one vector crosses each proper
prefix, attaining the ratio bound simultaneously at every $`m`$. This gives a concrete
decoder by projecting onto the scaled vectors after encoding in the retained Dicke coordinates.
Vanishing tail weights in the displayed minimum reproduce the lower-rank cases. Finally,
using the fully symmetric complement without compression upper-bounds every strategy,
proving the claimed full-storage endpoint.

[Memory scales](dimension.md) · [Background](../references/related-work.md) · [Finite checks](../verification/check.py)
