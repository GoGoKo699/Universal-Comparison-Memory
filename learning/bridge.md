# From identical copies to a forbidden click

The educational source is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/),
Cambridge University Press, 2018. Section numbers and page numbers below follow the
author's [standard-layout manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf).

## Where to start

- [§2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) (p. 77) gives Kraus descriptions
  for channels and maps.
- [§2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) (p. 100) identifies effects
  as positive operators determining classical outcome probabilities.
- [§7.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) (p. 391) develops the subspace
  fixed by all permutations.
- [§7.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) (p. 408) supplies the common-rotation
  measure used in the encoder.

## From the textbook to the experiment

Write $`S`$ for the symmetric space of the early qubits and $`K`$ for the lower-spin
complement in $`S\otimes\mathbb C^2`$. A nonzero click on an identical input violates
the experiment, so its operator must be supported on $`K`$. One encoder branch is a
map $`A`$ of rank at most $`D`$. Pulling a late effect back through that branch bounds
it above by $`A^*A\otimes I`$. The [prefix argument](../science/comparison.md) solves
both constraints simultaneously.

## Worked example

At $`n=4`$ a two-level filter has optimal weights $`2/3,1/3`$. Before weighting, the
lower-spin direction on the first two coordinates has coefficients $`2,-1`$ on $`|0\rangle|1\rangle`$
and $`|1\rangle|0\rangle`$. The filtered identical-input amplitudes are proportional
to $`\sqrt{2/3},2\sqrt{1/3}`$ for an equal superposition. Their inner product with the
unweighted direction is nonzero. Inverse square-root scaling of the direction cancels
the two terms exactly. The resulting efficiency is $`5/9`$, above keeping just one bare
qubit, whose antisymmetric test gives $`1/2`$.

## One filter, two possible uses

Use Watrous §§2.2.2 and 2.3.1 for the distinction between an instrument and a
later effect. With two reference copies take the Dicke amplitudes 2, 1, 0 divided
by √5. Rotate the filter with uniform measure as in §§7.1.1 and 7.2.1 and record
the rotation. The Kraus normalization contributes a further factor √3.

For comparison, the two coordinates with one total excitation need the relative
amplitudes 1 and −√2 in the click vector. Check that identical inputs cannot click.
For return, embed the stored coordinates in the first two Dicke levels and undo the
rotation. Keeping the relative phase is essential for both operations. Derive the
orthogonal click probability 2/5 and the whole-block overlap 4/5, then check them
against the [finite calculation](../verification/check_late_choice.py).

[Learning map](README.md) · [Full argument](../science/comparison.md) · [Earlier work](../references/README.md)
