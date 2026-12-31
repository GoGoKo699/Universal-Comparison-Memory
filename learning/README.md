# Learning map

Ten background milestones lead from unknown qubit rays to delayed effects. Twenty further
milestones solve the branch optimization and translate the finite formula into a memory
threshold.

The [textbook bridge](bridge.md) identifies the relevant sections of Watrous and works
through an example. Each entry names its earlier dependencies and the part of the proof
it helps explain.

## Background and preliminaries

### M01 · When do two pure qubits represent the same state?

Use squared overlap to separate ray equality from a choice of phase.

Prerequisites — None · [Textbook bridge](bridge.md)

### M02 · What could a single successful click establish?

Explain why a click rules out equality while silence does not certify equality.

Prerequisites — M01 · [The optimal comparison](../science/comparison.md)

### M03 · Why can the effect have only one support direction?

Use positivity to identify the null ray and its one-dimensional complement.

Prerequisites — M01, M02 · [Textbook bridge](bridge.md)

### M04 · How is the efficiency separated from the input overlap?

Express every pure-test probability through the click on an orthogonal test state.

Prerequisites — M03 · [The optimal comparison](../science/comparison.md)

### M05 · What is compressed by the encoder?

Describe a symmetric reference, a later qubit and the classical and coherent parts of the record.

Prerequisites — M02 · [The optimal comparison](../science/comparison.md)

### M06 · Why are n plus one levels sufficient to keep every copy?

Index the symmetric basis by excitation number and count the possible occupations.

Prerequisites — M05 · [Textbook bridge](bridge.md)

### M07 · How do the forbidden vectors span a subspace?

Expand an identical input as a polynomial and connect its coefficients to the symmetric
basis for one extra qubit.

Prerequisites — M06 · [Textbook bridge](bridge.md)

### M08 · What does conditioning on an instrument branch do?

Represent the branch by a rectangular Kraus map and relate its rank to the memory limit.

Prerequisites — M05 · [Textbook bridge](bridge.md)

### M09 · How is a late effect tested on early data?

Pull the operator back through the encoder and compare it to the branch normalization.

Prerequisites — M03, M08 · [Textbook bridge](bridge.md)

### M10 · What is the complete branch problem?

Combine the support constraint with the rank and positivity constraints and identify
the quantity to maximize.

Prerequisites — M04, M07, M09 · [The optimal comparison](../science/comparison.md)

## Narrative and innovation

### M11 · Why can the no-error condition be imposed branch by branch?

Use nonnegative probabilities and continuity to handle refined and continuous records.

Prerequisites — M07, M08, M10 · [The optimal comparison](../science/comparison.md)

### M12 · Which subspace survives a singular filter?

Intersect the lower-spin space with the retained support before applying an inverse weight.

Prerequisites — M09, M11 · [The optimal comparison](../science/comparison.md)

### M13 · What is the largest feasible click?

Conjugate by an inverse square root and recognize the projection onto the allowed transformed space.

Prerequisites — M12 · [The optimal comparison](../science/comparison.md)

### M14 · How does one get a uniform input guarantee?

Rotate a single encoding seed and test together so averaging removes dependence on the
reference direction.

Prerequisites — M04, M13 · [The optimal comparison](../science/comparison.md)

### M15 · Which trace is the efficiency?

Track the dimension of the lower-spin space and the projection of an orthogonal test
to check the normalization.

Prerequisites — M06, M14 · [The optimal comparison](../science/comparison.md)

### M16 · Why order the eigenvalues of the branch operator?

Express the objective as a sum of nonnegative weight differences times successive projected traces.

Prerequisites — M13, M15 · [The optimal comparison](../science/comparison.md)

### M17 · How much of a vector remains in a prefix?

Compare prefix and outside weight amplification under inverse square-root scaling.

Prerequisites — M12, M16 · [The optimal comparison](../science/comparison.md)

### M18 · How does a vector inequality control a projector trace?

Transport subspaces through an invertible map on the retained support and apply the min-max principle.

Prerequisites — M17 · [The optimal comparison](../science/comparison.md)

### M19 · Why is there a deficit at each prefix?

Use the partial trace of the lower-spin projector to bound the sum of compression eigenvalues.

Prerequisites — M07, M18 · [The optimal comparison](../science/comparison.md)

### M20 · How does convexity determine the extremal list?

Concentrate a bounded spectrum into ones and one fractional eigenvalue to maximize the transformed sum.

Prerequisites — M18, M19 · [The optimal comparison](../science/comparison.md)

### M21 · What changes at the final prefix?

Use integrality of rank to force a whole missing dimension and the terminal weight penalty.

Prerequisites — M19, M20 · [The optimal comparison](../science/comparison.md)

### M22 · Which basis attains all bounds together?

Inspect the adjacent Dicke pairs and identify the unique vector crossing each proper prefix.

Prerequisites — M06, M17, M21 · [The optimal comparison](../science/comparison.md)

### M23 · How can the optimal late test fail if weights are ignored?

Compare an unscaled projector to the actual filtered identical state on a superposition.

Prerequisites — M13, M22 · [Finite checks](../verification/README.md)

### M24 · What does a single stored qubit buy?

Optimize the two weights and compare the result with a classical record and full coherent storage.

Prerequisites — M15, M22 · [The optimal comparison](../science/comparison.md)

### M25 · Why does a small deficit prevent steep weight drops?

Rearrange one term of the exact formula into a lower bound for the next weight.

Prerequisites — M16, M21 · [The dimension threshold](../science/dimension.md)

### M26 · Where do powers of two enter the exponent?

Iterate the quadratic recurrence until the first small weight to obtain the fixed-dimension lower bound.

Prerequisites — M25 · [The dimension threshold](../science/dimension.md)

### M27 · Which filter matches the fixed-dimension exponent?

Balance the terminal weight against the sum of all preceding costs using a repeated squaring construction.

Prerequisites — M25, M26 · [The dimension threshold](../science/dimension.md)

### M28 · How does a growing register affect the converse?

Start from a weight at least as large as its geometric reference and bound the number of necessary steps.

Prerequisites — M26 · [The dimension threshold](../science/dimension.md)

### M29 · When can one reach the full order?

Use the double exponential tail of the trial weights to make the final cost at most inverse linear.

Prerequisites — M27, M28 · [The dimension threshold](../science/dimension.md)

### M30 · Why do exact equality and equal order use different memory?

Combine the terminal strictness, finite formula and growing threshold to distinguish
levels from qubits and rates from exact optima.

Apply this distinction to a [choice after storage](../science/late-choice.md).
Use M25 to work backward from the last weight and explain why the largest one
cannot vanish at fixed excess dimension. Then try the [two-copy example](bridge.md#one-filter-two-possible-uses).

Prerequisites — M21, M24, M29 · [The dimension threshold](../science/dimension.md)

[Proof route](../science/README.md) · [Main page](../README.md)
