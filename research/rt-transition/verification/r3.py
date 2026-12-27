import numpy as np
rng=np.random.default_rng(3); lo=9;hi=-9;n=0
for k in range(40000):
    a,b=rng.integers(1,7,2); r=rng.integers(1,min(a,b)+1)
    M=(rng.normal(size=(a,r))+1j*rng.normal(size=(a,r)))@(rng.normal(size=(r,b))+1j*rng.normal(size=(r,b)))
    if k%2: M=M*(rng.random((a,b))<.6)
    if np.linalg.norm(M)<1e-9: continue
    M/=np.linalg.norm(M); sc=rng.uniform(0,5)
    p=np.exp(sc*rng.normal(size=a)); p/=p.sum(); q=np.exp(sc*rng.normal(size=b)); q/=q.sum()
    s=np.linalg.svd(M,compute_uv=False)**2; s=s[s>1e-14]; W=abs(M)**2
    D=(s*np.log(s)).sum()-(W.sum(1)*np.log(p)).sum()
    E=D+(W*np.log(p[:,None]/(p[:,None]+q))).sum()
    H=M/(p[:,None]+q)**.25; T=np.linalg.norm(H.conj().T@H)**2
    lo=min(lo,E+np.log(2)); hi=max(hi,E-np.log(T)); n+=1
print(n,'min E+log2',lo,'max E-logT',hi,'allowed',6*np.log(2))
