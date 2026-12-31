"""Synthetic-only stress test of AM-FRAME-01 v0.3 §2. No target data."""
import numpy as np
rng = np.random.default_rng(20261231)
def ratios(g):
    a,b=g[:,:-1],g[:,1:]
    return np.minimum(a,b)/np.maximum(a,b)
def off(x,width):
    return (np.abs(x[:,None]-[.3863,.5307,.5996])>width).all(axis=1)
def ks(x,y):
    n,m=x.shape[1],y.shape[1]
    i=np.argsort(np.hstack((x,y)),axis=1)
    return np.abs(np.cumsum(np.where(i<n,m,-n),axis=1)).max(axis=1)/(n*m)
for model in ('Poisson','unrelated'):
    counts=np.zeros(5,dtype=int)
    for _ in range(100):
        def gaps(n,side):
            u=rng.random((200,n))
            if model=='Poisson': return -np.log(u)
            return u**3 if side=='A' else np.exp(6*(u-1))
        a=ratios(gaps(168,'A'))
        # 127 four-planet hosts and 96 three-planet hosts. No boundary crossings.
        g=gaps(127*3+96*2,'B')
        b=ratios(g)[:,np.r_[np.tile([True,True,False],127),np.tile([True,False],96)[:-1]]]
        assert b.shape==(200,350)
        x,y=a.mean(axis=1),b.mean(axis=1)
        d=ks(a,b)
        close=(abs(x-y)<=.0867)&(d<=.1878)
        both=off(x,[.063,.061,.056])&off(y,[.044,.043,.039])
        counts+=np.array([close,both,close&both,close&both&(x<.3233)&(y<.3423), (abs(x-y)<=.0777)&(d<=.1721)&both]).sum(axis=1)
    print(model,'of 20000: agree, both off, joint, joint low, joint 101',counts)
