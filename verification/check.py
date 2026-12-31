"""Compute the click kernel from the actual identical-input columns. Requires NumPy."""
from math import comb, sqrt
import numpy as np


def matrix(n):
    # Expand u^n tensor u as a polynomial in the two amplitudes.
    x = np.zeros((2*(n+1),n+2))
    for j in range(n+1):
        for bit in (0,1):
            x[2*j+bit,j+bit] = sqrt(comb(n,j))
    return x


def branch(A):
    V = np.kron(A,np.eye(2))
    x = V @ matrix(A.shape[1]-1)
    effect = np.eye(len(V))-x@np.linalg.pinv(x)
    F = V.conj().T @ effect @ V
    np.testing.assert_allclose(F @ matrix(A.shape[1]-1),0,atol=1e-11)
    return np.trace(F).real


def score(n,weights):
    loss = weights[-1]
    for m,(a,b) in enumerate(zip(weights,weights[1:]),1):
        loss += (a-b)*m*a/(m*a+(n+1-m)*b)
    return 1-loss


rng = np.random.default_rng(123)
for n in [1,2,4,6,10]:
    for d in range(1,n+2):
        w = np.arange(d,0,-1,dtype=float)
        w /= w.sum()
        A = np.diag(np.sqrt(w)) @ np.eye(d,n+1)
        ideal = score(n,w)
        np.testing.assert_allclose(branch(A),ideal,atol=1e-11)
        for _ in range(4):
            R = rng.normal(size=(n+1,n+1))+1j*rng.normal(size=(n+1,n+1))
            Q,_ = np.linalg.qr(R)
            assert branch(A@Q) < ideal+1e-10
    t = sqrt(n)/(sqrt(n)+1)
    A = np.diag(np.sqrt([t,1-t])) @ np.eye(2,n+1)
    np.testing.assert_allclose(branch(A),(n+1)/(1+sqrt(n))**2)
    np.testing.assert_allclose(branch(np.eye(n+1)/sqrt(n+1)),n/(n+1))
    print(n,round(branch(A),7),round(n/(n+1),7))
# If the unscaled lower-spin projector is used after unequal weighting, a
# forbidden identical state can click. Check a non-axis input explicitly.
u = np.array([1,1])/sqrt(2)
spin = np.sqrt([comb(4,j) for j in range(5)])/4
test = np.kron(np.sqrt([2/3,1/3])*spin[:2],u)
wrong = np.array([0,2,-1,0])/sqrt(5)
assert abs(wrong@test)**2>1e-4
print("unscaled decoder rejected")
