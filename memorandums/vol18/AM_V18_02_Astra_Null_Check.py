"""Algebraic fixtures only. Python 3 + NumPy. No data input, fitting engine or network."""
import numpy as np
from numpy.linalg import cholesky, solve, svd, norm

def conditional_transform(C, D, nf, seed):
    # Gaussian null, fixed positive definite C. F comes before T.
    L = cholesky(C[:nf,:nf])
    B = solve(L, np.column_stack((D[:nf], C[:nf,nf:])))
    U, s, _ = svd(B, full_matrices=True)
    rank = np.count_nonzero(s > max(B.shape)*np.finfo(float).eps*s[0])
    Q = U[:,rank:]
    if Q.shape[1] < 2:
        raise ValueError("Insufficient free dimension for a continuous rotation")
    R, upper = np.linalg.qr(np.random.default_rng(seed).standard_normal((Q.shape[1],)*2))
    R = R * np.where(np.diag(upper)<0, -1., 1.)
    O = np.eye(nf) + Q @ (R-np.eye(len(R))) @ Q.T
    G = np.eye(len(C))
    G[:nf,:nf] = solve(L.T,(L@O).T).T
    return G, Q.shape[1]

def score(y, pred, C):
    # Covariance must be the marginal holdout submatrix after compression.
    e = np.ones(len(y))
    v = solve(C,e)
    d = y - (v@y)/(v@e)
    r = y-pred
    den = d@solve(C,d)
    if den<=0: raise ValueError("undefined score")
    return 1-r@solve(C,r)/den

if __name__ == '__main__':
    C0 = np.array([[1.,0.,.4],[0.,4.,0.],[.4,0.,1.]])
    cholesky(C0)
    P = np.eye(3)[[1,0,2]]
    print("Same-survey swap, covariance before and after", C0, P@C0@P.T, sep="\n")
    assert not np.allclose(P@C0@P.T,C0)
    L = cholesky(C0[:2,:2])
    H = L@P[:2,:2]@solve(L,np.eye(2))
    print("Whiten-permute-recolor applied to a unit constant", H@np.ones(2))
    # A larger synthetic fixture has enough free dimensions for rotations.
    rng = np.random.default_rng(842)
    n, nf = 12, 9
    M = rng.normal(size=(n,4))
    C = M@M.T + np.diag(np.linspace(.5,2,n))
    D = np.eye(2)[np.arange(n)%2]
    y = rng.normal(size=n)
    err = []
    for j in range(100):
        G,k = conditional_transform(C,D,nf,j)
        err.append([norm(G@C@G.T-C),norm(G@D-D),norm((G@y-y)[nf:])])
        assert norm((G@y-y)[:nf])>1e-8
    print("Free dimension", k, "max errors (covariance, means, holdout)", np.max(err,axis=0))
    assert np.max(err)<1e-10
    v = y[nf:]
    t = C[nf:,nf:]
    assert np.isclose(score(v,v,t),1)
    assert np.isclose(score(v,v+1,t),score(v+9,v+10,t))
    print("Fixture checks passed. No evidence about the real covariance or empirical power.")
