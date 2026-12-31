# Storing a reference for a later qubit comparison

**How much quantum memory is needed to certify that a later qubit differs from an unknown
pure reference without ever making a false accusation?**

The reference consists of $`n`$ identical copies. A classical record of any size can
be retained. The quantum memory has $`D`$ levels on every branch. With $`D`$ fixed,
the optimal deficit in certification efficiency is

```math
1-\eta_*=\Theta_D\big(n^{-1+2^{1-D}}\big).
```

Only $`\log_2\log_2 n+O(1)`$ levels are needed to match the full-storage order $`1/n`$,
and that many are necessary up to an additive constant. Achieving the exact full-storage
optimum takes all $`n+1`$ levels of the symmetric reference space.

| Memory retained | Optimal efficiency |
|---|---:|
| Classical only | 0 |
| One qubit | $`(n+1)/(1+\sqrt n)^2`$ |
| Whole symmetric reference | $`n/(n+1)`$ |

Efficiency means the click probability on an orthogonal test state. For any test, the
probability is multiplied by one minus its squared overlap with the reference.

## How the result works

The allowed click effect must annihilate every identical input. After a memory filter,
the feasible directions form a weighted subspace of lower total spin. A bound on successive
prefixes of its projector is tight at once for an ordered Dicke filter. The resulting
finite optimization determines how much each additional level helps.

## Reading routes

- [Scientific overview](science/README.md) and [principal result](science/comparison.md)
- [The dimension threshold](science/dimension.md)
- [Learning map](learning/README.md) and [worked example](learning/bridge.md)
- [Earlier work](references/README.md) and [bibliography](references/bibliography.md)
- [Question index](llms.txt)

## Reproduce the checks

Use Python 3.11 through 3.13 with the pinned NumPy release, or an existing compatible NumPy installation.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

The script reconstructs the forbidden subspace from the amplitudes of identical inputs
and tests the formula through ten copies. See the [verification guide](verification/README.md)
for the expected results and scope.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
