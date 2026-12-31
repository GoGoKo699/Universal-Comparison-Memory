# Storing a reference for a later qubit comparison

The task has two stages. Encode the unknown reference first, then compare the retained
system with a new test qubit. An inconclusive result is permitted. The objective counts
every branch and minimizes the efficiency over unknown directions.

## Proof route

1. [The optimal comparison](comparison.md) — Optimize the late click on each branch
   and exhibit one ordered filter attaining every prefix inequality.
2. [The dimension threshold](dimension.md) — Iterate the weight inequalities to derive
   the fixed-dimension exponents and the growing-memory law.
3. [A late choice between comparison and return](late-choice.md) — Keep a broad set
   of amplitudes for recovery while controlling the last comparison weights.

## Scope

The result assumes pure independent copies, an exact zero on identical inputs and free
classical records. It measures the dimension crossing the delay. Storing quantum information
for later reconstruction of the whole reference is a different task.

[Worked example](../learning/bridge.md) · [Earlier work](../references/README.md) ·
[Finite checks](../verification/README.md) · [Overview](../README.md)
