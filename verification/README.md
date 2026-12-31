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
