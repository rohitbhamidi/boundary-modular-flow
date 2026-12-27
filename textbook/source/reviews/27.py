"""Chapter 27. Finite checks for the one-cut, label and link calculations."""
from itertools import permutations
from math import exp, log, sqrt, isclose, comb, fsum, lgamma, pi

def H(p):
    return -sum(x*log(x) for x in p if x)

def H2(p):
    return -log(sum(x*x for x in p))

def near(x,y):
    assert isclose(x,y,rel_tol=1e-9,abs_tol=1e-10),(x,y)

ell=128*log(2)
failure=1/sqrt(2)-exp((ell-125)/2)
assert failure>.70710676
p=[4/5,1/5]
near(H(p),.5004024235381879)
near(2*(H(p)+p[0]*log(2))+log(p[0]**2/4+p[1]**2),H(p))
near(2*H(p)-H2(p),.6151423662643912)
near(2*H([1/3,2/3])-log(9/4),2*log(2)/3)
for e in (.1,.2,.5,.8,.9,.99,1):
    assert 2**(-4.5/e**2)<=e/16
    assert sqrt(2)*(e/sqrt(3)+e/16)<e
for n in range(1,12):
    w=[.75,.25]
    probs=[w[0]**(n-i)*w[1]**i for i in range(n+1) for _ in range(comb(n,i))]
    near(sum(probs),1)
    near(H(probs)-H2(probs),n*(H(w)-H2(w)))
    assert H([comb(n,i)*w[0]**(n-i)*w[1]**i for i in range(n+1)])<=log(n+1)+1e-10

# The canonical W state of a three-qubit single excitation.
a,b=1/sqrt(3),1/sqrt(6)
W=[[a,0,0,0],[0,b,b,0],[0,b,b,0],[0,0,0,0]]
def realign(X):
    return [[X[(i//2)*2+j//2][(i%2)*2+j%2] for j in range(4)] for i in range(4)]
def purity(M):
    return fsum(abs(sum(x*y.conjugate() for x,y in zip(r,s)))**2 for r in M for s in M)
near(purity(realign(W)),4/9)
for measured,excess in ((.74,.24),(.72,.22)):
    near(measured-(.5*.5+.5*.5),excess)
for r in range(1,11):
    # Difference in the two costs when a shared record is appended.
    p=[1/r]*r
    f=[.25,.75]
    near(2*H(p)-H2(p),log(r))
    product=[x*y for x in p for y in f]
    near(2*H(product)-H2(product),log(r)+2*H(f)-H2(f))

# Check the four-copy contraction against realignment on a complex example.
from itertools import product
X=[[complex(i+1,j-2) for j in range(4)] for i in range(4)]
W=[[sum(a*b.conjugate() for a,b in zip(row,col)) for col in X] for row in X]
norm=sqrt(fsum(abs(a)**2 for row in W for a in row))
W=[[a/norm for a in row] for row in W]
I=(0,1,2,3)
alpha=(3,2,1,0)
beta=(1,0,3,2)
def permtrace(W):
    t=0
    for labels in product(range(4),repeat=4):
        factor=1
        for i,j in enumerate(labels):
            col=2*(labels[alpha[i]]//2)+labels[beta[i]]%2
            factor*=W[j][col]
        t+=factor
    return t
near(permtrace(W).real,purity(realign(W)))
near(permtrace(W).imag,0)
def cycles(p):
    seen=set()
    count=0
    for i in range(4):
        if i in seen:
            continue
        count+=1
        while i not in seen:
            seen.add(i)
            i=p[i]
    return count
def pair(p,s):
    return cycles([s[p[i]] for i in I])
for m,n in ((4,5),(11,11),(31,120)):
    N=m*n
    count=0
    for p in permutations(I):
        x,y=pair(p,alpha),pair(p,beta)
        f=m**x*n**y
        assert (x-y)%2==0
        if p in (I,alpha,beta):
            assert f==N**2*{I:1,alpha:m**2,beta:n**2}[p]
        elif x==y==3:
            count+=1
            assert cycles(p)==1 and f==N**3
        else:
            assert f<=N*(m*m+n*n)
    assert count==2
near(log(3)-1,.0986122886681098)

# Equality, flags, sharp records and spectator tests.
w=(.75,.25)
near(2*(H(w)-H2(w)),.18466303074614543)
for p,D in ((.25,64),(.5,4),(.01,200)):
    e=sqrt(p)/4
    near(D*(1-2*e/sqrt(p))**2,D/4)
    marginal=[1-p]+[p/D]*D
    near(H(marginal),H([1-p,p])+p*log(D))
    if p==.5:
        near(2*H(marginal)+log(.25+.25/(D*D)),log(D+1/D))
record=[1/14,4/14,9/14]
near(sum(x*x/(j*j) for j,x in enumerate(record,1)),1/14)
near(2*(H(record)+sum(x*log(j) for j,x in enumerate(record,1)))-log(14),H(record))
threshold=128*log(2)-2*log(1/sqrt(2)-.5)
near(threshold,91.87188064683197)
near(exp(ell-threshold),(1/sqrt(2)-.5)**2)
for n,want in ((2,118/256),(3,385/1024)):
    weights=[comb(n,j)*.75**(n-j)*.25**j for j in range(n+1)]
    near(sum(x*x for x in weights),want)
near(2*(H([.75,.25])-H2([.75,.25]))*2,.36932606149229086)

# Band clipping uses aggregate type masses, with logs for small amplitudes.
def clip(n,e):
    sigma=sqrt(.75*.25)*log(3)
    L=2*sigma*sqrt(n)/e
    selected=[j for j in range(n+1) if abs(j-.25*n)*log(3)<=L]
    logs=[(n-j)*log(.75)+j*log(.25) for j in selected]
    masses=[exp(lgamma(n+1)-lgamma(j+1)-lgamma(n-j+1)+z)
            for j,z in zip(selected,logs)]
    b=fsum(masses)
    assert 1-e*e/4<=b<=1+1e-9
    assert 2-2*sqrt(b)<e*e
    entropy=log(b)-fsum(q*z for q,z in zip(masses,logs))/b
    top=max(logs)
    collision=2*log(b)-top-log(fsum(q*exp(z-top) for q,z in zip(masses,logs)))
    gap=2*(entropy-collision)
    assert -1e-9<=gap<=4*L
    return b,gap/sqrt(n),4*L/sqrt(n)
b,g,_=clip(4,.9)
near(b,243/256)
probs=[81/243]+[27/243]*4+[9/243]*6
near(g,H(probs)-H2(probs))
near(H(probs),17*log(3)/9)
near(H2(probs),-log(41/243))
near(g*2,.5913343372514892)
near(2-2*sqrt(b),.051442841485013)
near(sqrt(3)/.9,1.9245008972987525)
for n in (16,64,256,1024,4096,16384):
    b,g,k=clip(n,.8)
    near(k,4.75713075448173)
    print(n,"mass, gap and bound per square root of n",round(b,6),round(g,6),round(k,6))
    probmax=max(exp(lgamma(n+1)-lgamma(j+1)-lgamma(n-j+1)
                    +j*log(.25)+(n-j)*log(.75)) for j in range(n+1))
    assert probmax<=sqrt(pi)/(2*sqrt(2*n*.25*.75))
assert abs(g-2.249269)<5e-7
print("Chapter 27 checks passed.")
