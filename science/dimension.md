# How many memory levels recover the full order?

For the [comparison task](comparison.md), a fixed quantum dimension $`D`$ gives

```math
1-\eta_*=\Theta_D\left(n^{-1+2^{1-D}}\right).
```

The exponent is zero, one half, three quarters and seven eighths for one through four
levels. A deficit of order $`1/n`$ is possible with $`\log_2\log_2 n+O(1)`$ levels.
Conversely, for every constant $`C`$, deficit at most $`C/n`$ requires at least $`\log_2\log_2 n-O_C(1)`$
levels. This counts dimension. The number of qubits is the ceiling of its base-two logarithm.
Attaining the order concerns a bounded factor of the full-storage deficit. Exact equality
to the full-storage efficiency requires all $`n+1`$ levels, as follows from the terminal
term below.

## Lower bound by iterating a ratio

Write $`e`$ for the attained deficit of an optimal seed of positive rank $`r\le D`$.
The [finite expression](comparison.md) implies $`\lambda_r\le e`$ and $`(n+1)e\ge1`$.
Whenever $`\lambda_m\ge4e`$, necessarily $`m\lt r`$, and

```math
\lambda_{m+1}\ge\frac{\lambda_m^2}{4(n+1)e}.
```

This follows immediately for $`\lambda_{m+1}\ge\lambda_m/2`$. Otherwise the $`m`$th
nonnegative term is at least $`m\lambda_m^2/[2(m\lambda_m+(n+1-m)\lambda_{m+1})]`$.
Rearranging proves the inequality.

Take the first $`k`$ with $`\lambda_k\le4e`$. Iteration with $`\lambda_1\ge1/D`$ yields

```math
[4D(n+1)e]^{2^{k-1}}\ge n+1.
```

This proves the fixed-dimension lower bound. For exact equality to the full-storage
value, each ratio in a proper term is at least $`m/(n+1)`$. The terminal coefficient
one is strictly larger than $`r/(n+1)`$ if $`r\lt n+1`$. Summing by parts gives a strict
deficit above $`1/(n+1)`$ in that case.

For $`e\le C/n`$, the weight bound $`1/D`$ in the first step can be avoided by starting
later in the list. Since $`\sum\lambda_m=1`$, some $`j`$ satisfies $`\lambda_j\ge 2^{-j}`$,
otherwise the sum would be strictly below one. If $`j\ge\log_2\log_2 n`$ the threshold
follows. Otherwise $`\lambda_j\gt 4e`$ for large $`n`$, and iterating from $`j`$ gives

```math
\log(n+1)\le 2^{k-j}\log(8C\,2^j).
```

The right side is at most a constant depending only on $`C`$ times $`2^k`$, proving
the claimed lower bound.

## Matching seeds

For a chosen length $`D\le n+1`$, put $`x_1=1`$ and $`x_{m+1}=m2^m x_m^2/B`$. Take $`\lambda_m=x_m/\sum_i x_i`$.
Iteration gives

```math
\begin{aligned}
\log x_m&=\sum_{j=1}^{m-1}2^{m-1-j}\log(j2^j)\\
&\quad-(2^{m-1}-1)\log B.
\end{aligned}
```

Choose a sufficiently large absolute $`B_0`$ so that for $`B\ge B_0`$ the sequence decreases
and $`x_m\le \exp(-2^{m-1})(B_0/B)^{2^{m-1}-1}`$ for $`m\ge2`$. Indeed the series $`\sum_{j\ge1}2^{-j}\log(j2^j)`$
converges. Increasing $`B_0`$ further ensures $`m2^m x_m/B\lt 1`$ for all $`m`$ by this
bound and the initial value.

For $`D\le n/2`$ the nonterminal terms sum to at most $`\sum_{m\lt D}2m\lambda_m^2/(n\lambda_{m+1})\le2B/n`$.
The last term is at most $`x_D`$. For fixed $`D\ge2`$ take $`B=B_0 n^{1/2^{D-1}}`$ to
obtain the fixed-dimension upper bound. For the threshold choose $`B=B_0`$ and take
$`D`$ large enough that $`2^{D-1}\ge\ln n`$, which gives the required order.

[Exact comparison](comparison.md)
