# Checking the weighted comparison

Run the [check script](check.py) from the repository root. Use Python 3.11 through 3.13
with the pinned NumPy release, or an existing compatible NumPy installation. Keep Python
assertions enabled.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

## Independent calculation

Expanding the polynomial of an identical reference and test produces a matrix of forbidden
columns. After the actual encoder, orthogonal projection away from their span determines
the best click without using the prefix argument. The script compares its trace to the
ordered formula for each rank and checks a fixed sample of rotated seeds. Using the
unweighted lower-spin projector after unequal filtering is tested on a superposition.

## Expected output

```text
1 0.5 0.5
2 0.5147186 0.6666667
4 0.5555556 0.8
6 0.5882857 0.8571429
10 0.6349369 0.9090909
unscaled decoder rejected
```

Rows give the number of copies, two-level efficiency and full-storage efficiency. The
rotated-seed checks cannot optimize over every row space. That step and the asymptotic
growth law require the analytic bounds.

[Scientific overview](../science/README.md) · [Learning map](../learning/README.md)
· [Main page](../README.md)

## Late choice

Run the [joint check](check_late_choice.py) with the same environment.

```bash
python3 verification/check_late_choice.py
```

```text
two copies: F 0.800000, identical 0.000000, orthogonal 0.400000
256 4 flat 6.890006 0.792971 ramp 3.258192 0.798577
65536 16 flat 8.774292 0.879124 ramp 1.521320 0.926727
4294967296 64 flat 9.363516 0.934773 ramp 1.107993 0.978956
```

The two-copy test integrates the squared amplitudes of both operations over
rotations. Six Gauss nodes integrate these polynomials exactly in exact arithmetic.
The absolute tolerance of 10⁻¹² allows for double-precision rounding.

Each further row gives n, prefix length and two pairs of numbers. Each pair lists
(n+1) times the comparison deficit and then return fidelity. Both filters have
the same tail. One has constant prefix amplitudes and the other a linear slope.
The script evaluates the factorial return matrix directly. The ceiling of 16 on
the scaled deficit is a diagnostic for these examples. The
[proof](../science/late-choice.md) supplies the asymptotic guarantees.
