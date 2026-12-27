"""Chapter 24. Deterministic checks and reproducible sample calculations.

The two intensity nodes integrate powers through degree three under the
exponential density. Each cell also averages over four equally weighted
phases. In a four-corner product the nonconstant phase exponents have
absolute value at most two. The phase average removes all of them, also
after multiplying by total intensity. This finite quadrature checks both
Gaussian pairing formulas using the actual matrix in each draw.

Rounding tolerances in near() cover floating-point arithmetic. The looser
integral and simulation tolerances below are numerical diagnostics. The
proofs and the experimental standard deviations do not rely on them.
"""
from itertools import product
from math import e, exp, factorial, fsum, isclose, log, sqrt, gamma as Gamma
from random import Random

def near(x,y,tol=2e-12):
    assert isclose(x,y,rel_tol=tol,abs_tol=tol),(x,y)

def entropy(p):
    return -sum(x*log(x) for x in p if x)

def cut(p,t):
    return sum(x*log((x+t)/(2*x+t)) for x in p)

p=(3/4,1/4)
near(cut(p,.25),-.5210781179786083)
near(cut(p,0),-log(2))
near(sum(x*x/(2*x) for x in p),.5)
for n in range(1,100):
    prob=[2**(-j) for j in range(1,n+1)]+[2**(-n)]
    for small in (.00001,.01,.1):
        for L in (1,4,n):
            diff=cut(prob,2*small)-cut(prob,small)
            assert diff<=2*L*small+sqrt(2*sum(prob[L:]))

# The rule integrates powers through degree three against exp(-x).
rule=[(2-z*sqrt(2),(2+z*sqrt(2))/4) for z in (1,-1)]
for k in range(4):
    near(sum(w*x**k for x,w in rule),factorial(k))
phases=(1,1j,-1,-1j)
def gram4(M):
    return sum(abs(sum(x.conjugate()*y for x,y in zip(u,v)))**2
               for u in M for v in M)

def moments(F):
    p,q=list(map(sum,F)),list(map(sum,zip(*F)))
    cells=[(i,j) for i,row in enumerate(F) for j,f in enumerate(row) if f]
    v=[[f/sqrt(p[i]+q[j]) for j,f in enumerate(row)] for i,row in enumerate(F)]
    expected=weighted=0
    for a,b in zip([*v,*zip(*v)],[*F,*zip(*F)]):
        expected+=sum(a)**2
        weighted+=sum(a)**2+2*sum(a)*sum(u*w for u,w in zip(a,b))
    raw=mixed=mean=cf=bf=second=0
    points=[(x,z,w/4) for x,w in rule for z in phases]
    for draw in product(points,repeat=len(cells)):
        H=[[0j]*len(q) for _ in p]
        N=cost=minimum=0
        weight=1
        for (i,j),(x,z,w) in zip(cells,draw):
            weight*=w
            H[i][j]=sqrt(x*v[i][j])*z
            amount=x*F[i][j]
            N+=amount
            cost-=amount*log(p[i]+q[j])
            minimum-=amount*log(max(p[i],q[j]))
        T=gram4(H)
        mean+=N*weight
        second+=N*N*weight
        raw+=T*weight
        mixed+=N*T*weight
        cf+=cost*weight
        bf+=minimum*weight
    near(mean,1)
    near(second,1+sum(f*f for row in F for f in row))
    near(cf,-sum(F[i][j]*log(p[i]+q[j]) for i,j in cells))
    near(bf,-sum(F[i][j]*log(max(p[i],q[j])) for i,j in cells))
    near(raw,expected)
    near(mixed,weighted)
    assert raw<=1+1e-12 and mixed<=1+2*max(map(max,F))+1e-12
    return raw,mixed

for a,b in zip(moments([[1]]),(1,3)):
    near(a,b)
near(moments([[.75,0],[0,.25]])[0],1)
for a,b in zip(moments([[.5,.25],[0,.25]]),(.9957661115402473,1.743649167310371)):
    near(a,b)
moments([[.1,.2],[.3,.4]])
n=100000
gamma=fsum(1/j for j in range(1,n+1))-log(n)-.5/n+1/(12*n*n)
near(6*log(2)+2*gamma,5.313314413162737)
# Experimental inputs from Mika et al., Fig. 2 and accompanying text.
raw,corrected,sd=1.98,2.00,.01
near((corrected-raw)/sd,2)
near(corrected,factorial(2))
# Independent numerical integration of the diagonal entropy.
near(fsum(entropy((j/n,1-j/n)) for j in range(1,n))/n,.5,1e-8)

def page(k,q):
    B=sum(x*min(log(k),-log(x)) for x in q if x)
    near(B,log(k)-sum(x*log(k*x) for x in q if x>1/k))
    C=-sum(x*log(1/k+x) for x in q)
    assert B-log(2)-1e-13<=C<=B+1e-13
    loss=log(2)+log(k)*sqrt(sum(x*x for x in q)/k)/2
    assert loss<=log(2)+1/e
    return B,C,loss

q=[.5]+[.125]*4
for j,multiple in enumerate([0,1,1.5,2,2]):
    near(page(2**j,q)[0],multiple*log(2))
for a,b in zip(page(4,q),(1.0397207708399179,.6342556627317535,.8868877073279902)):
    near(a,b)
near(log(2)+1/e,1.0610266217313877)
for k in range(1,73):
    near(page(k,[1])[0],0)
    near(page(k,[.25]*4)[0],min(log(k),log(4)))

# Gaussian states on a two-level radiation space, explicit eigenvalues.
rng=Random(24006)
def z():
    return complex(rng.gauss(0,.5),rng.gauss(0,.5))
for prob in ([1], [.5,.5], q, [.94,.04,.02]):
    B,C,bound=page(2,prob)
    S=NS=norm=0
    draws=20000
    for _ in range(draws):
        rows=[[sqrt(f)*z() for f in prob] for i in range(2)]
        x,y=[sum(abs(t)**2 for t in row) for row in rows]
        link=sum(u*v.conjugate() for u,v in zip(*rows))
        N=x+y
        t=min(1,sqrt((x-y)**2+4*abs(link)**2)/N)
        value=entropy(((1-t)/2,(1+t)/2))
        norm+=N/draws
        S+=value/draws
        NS+=N*value/draws
    assert abs(norm-1)<.03
    assert abs(S-B)<=bound
    assert C-.03<=NS<=C+log(2)+.03

near(abs(2**(0.5-1.5)*Gamma(1.5-.5))**2,.25)
near(round(1/e,3),.368)
near((0**2+2**2)/2/((0+2)/2)**2,2)
for a,b in ((.5,1.5),(1,3)):
    near(a/(a+b),.25)
    near((a/a+0/b)/2,.5)
near(sum(x*x for x in q),5/16)
for d in (1,2,3,10):
    H=[[1/d*(d/2)**.25]*d for i in range(d)]
    near(gram4(H)*factorial(2),d)
    tail=[.5]+[.5/d]*d
    near(entropy(tail),log(2)+log(d)/2)
near(2*((.5*(1/2)**2+.5*(1/4)**2)-(.5*3/4)**2),1/32)

# Chapter opening, cutoffs and the exercise on a uniform fraction.
pred=[min(log(k),log(8)) for k in (4,8,16)]
near(pred[1]-pred[0],log(2))
near(pred[2]-pred[1],0)
near(log(2)-.5,.1931471805599453)
near(.001+sqrt(.0002),.01514213562373095)
assert 100*1e-5+sqrt(2e-4)<.016
for i in (2,3,16,100,1000):
    t=1/(i*log(i)**2)
    for eps in (.1,.001,.00001):
        ratio=(t+eps)/(2*t+eps)
        near(ratio-.5,eps/(2*(2*t+eps)))
        near(1-ratio,t/(2*t+eps))
        assert .5<ratio<1
near(4/5+3/20+3/12+7/20+3/(4*sqrt(15)),1.743649167310371)
near(1/4/(1/4+1/4)/2,1/4)
near(1/4/(1/4)/2,1/2)
near((.5+.25)/2,3/8)
near((.5**2+.25**2)-2*(3/8)**2,1/32)

# Normalization matters. Test the two-sided deterministic inequalities
# on random two-by-two tables. Compute S directly from the determinant.
def check_draws(F):
    p,q=list(map(sum,F)),list(map(sum,zip(*F)))
    for _ in range(50):
        M=[[sqrt(f)*complex(rng.gauss(0,1),rng.gauss(0,1))/sqrt(2)
            for f in row] for row in F]
        N=fsum(abs(v)**2 for row in M for v in row)
        D=[[v/sqrt(N) for v in row] for row in M]
        det=abs(D[0][0]*D[1][1]-D[0][1]*D[1][0])**2
        root=sqrt(max(0,1-4*det))
        eig=[(1-root)/2,(1+root)/2]
        S=entropy(eig)
        C=B=0
        H=[[0j,0j],[0j,0j]]
        for i,j in product(range(2),repeat=2):
            w=abs(D[i][j])**2
            C-=w*log(p[i]+q[j])
            B-=w*log(max(p[i],q[j]))
            H[i][j]=D[i][j]/(p[i]+q[j])**.25
        assert C-S>=-log(2)-1e-12
        assert C<=B+1e-12
        assert B-S<=log(gram4(H))+6*log(2)+1e-12
for _ in range(400):
    a=[rng.expovariate(1) for j in range(4)]
    norm=fsum(a)
    check_draws([[a[i]/norm for i in (0,1)],[a[i]/norm for i in (2,3)]])

# Conditional levels with a common realization of the first columns.
# The geometric weights sum to one. A normalized partial sum models a
# separate finite probability law. The original squared sum is 1/3.
weights=[2.0**(-a) for a in range(1,51)]
cols=[(z(),z()) for f in weights]
def spectrum_window(n):
    b=fsum(weights[:n])
    qn=[x/b for x in weights[:n]]
    x=y=0.0
    link=0j
    for w,(a,c) in zip(qn,cols):
        x+=w*abs(a)**2
        y+=w*abs(c)**2
        link+=w*a*c.conjugate()
    N=x+y
    t=min(1,sqrt((x-y)**2+4*abs(link)**2)/N)
    return b,N,entropy(((1-t)/2,(1+t)/2)),page(2,qn)[0],fsum(f*f for f in qn)
last=spectrum_window(50)
near(last[3],log(2))
near(last[4],1/3)
for n in (2,4,8,16,32,48):
    b,N,S,B,V=spectrum_window(n)
    near(b,1-2.0**(-n))
    assert b*N<=last[0]*last[1]+1e-12
    if n==48:
        near(N,last[1])
        near(S,last[2])
        near(B,last[3])
        near(V,last[4])

# Diagonal group in the limit of many weak entries. Direct integration
# uses a midpoint sum on [0,40], omitting a tail at most exp(-40).
step=.0001
limit=fsum(exp(-x)/(1+x)*step for x in
           ((i+.5)*step for i in range(round(40/step))))
assert limit>.5
near(limit,.5963473623231941,1e-8)
for x in (.001,.1,1,3,20):
    near(1/(1+x)-(.5-(x-1)/4),(x-1)**2/(4*(x+1)))
print("Cutoffs, quadrature, 20,000 normalized draws and Page examples checked.")
