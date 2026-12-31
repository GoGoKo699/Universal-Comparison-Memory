"""Check the two possible uses of one encoder and the large-n trial filters."""
from math import comb, exp, fsum, log2, sqrt

import numpy as np


def two_uses():
    # For a north-oriented filter the relative azimuth cancels in both scores.
    # The orbit density is n+1 = 3. Gauss quadrature is exact for these polynomials.
    points, weights = np.polynomial.legendre.leggauss(6)
    click = np.array([0, 1, -sqrt(2), 0]) / sqrt(3)
    scores = np.zeros(3)
    for t, w in zip((points + 1) / 2, 1.5 * weights):
        u = np.sqrt([1 - t, t])
        v = np.array([-u[1], u[0]])
        block = np.array([1 - t, sqrt(2*t*(1-t)), t])
        stored = block[:2] * np.array([2, 1]) / sqrt(5)
        scores += w * np.square([
            block[:2] @ stored,
            click @ np.kron(stored, u),
            click @ np.kron(stored, v),
        ])
    np.testing.assert_allclose(scores, [4/5, 0, 2/5], rtol=0, atol=1e-12)
    print("two copies: F %.6f, identical %.6f, orthogonal %.6f" % tuple(scores))


def trial(n, length, ramp):
    tail = int(log2(log2(n)))  # n is a power of two with power-of-two exponent
    assert (1 << (1 << tail)) == n
    weights = [(length-i)**2 if ramp else 1 for i in range(length)]
    weights += [exp(1-2**t) / 2**t for t in range(1, tail+1)]
    scale = fsum(weights)
    x = [sqrt(w / scale) for w in weights]
    # Direct factorial kernel, independent of the beta-binomial variance bound.
    f = fsum(a*b*(n+1)/(2*n+1) * (comb(n,i)*comb(n,j)/comb(2*n,i+j))
             for i,a in enumerate(x) for j,b in enumerate(x))
    deficit = (weights[-1] + fsum(
        (a-b)*i*a/(i*a+(n+1-i)*b)
        for i,(a,b) in enumerate(zip(weights,weights[1:]),1))) / scale
    assert 1 <= (n+1)*deficit <= 16 and 0 < f <= 1
    return (n+1)*deficit, f


if __name__ == "__main__":
    two_uses()
    for n, length in [(256, 4), (65536, 16), (2**32, 64)]:
        flat = trial(n, length, False)
        ramp = trial(n, length, True)
        print(n, length, "flat %.6f %.6f" % flat, "ramp %.6f %.6f" % ramp)
