"""Chapter 30. Run with python3 -B. Only standard Python modules are needed."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import ceil, e, exp, fsum, log, pi, sin, sqrt
from random import Random
from cmath import exp as phase

def close(a,b):
    assert abs(a-b)<1e-9*(1+abs(b)),(a,b)

def H(weights):
    return -fsum(p*log(p) for p in weights if p)

def prod(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]

def trans(A):
    return [list(row) for row in zip(*A)]

def adj(A):
    return [[x.conjugate() for x in row] for row in trans(A)]

def realign(A,h):
    return [[A[i*h+j][p*h+q] for j in range(h) for q in range(h)]
            for i in range(h) for p in range(h)]

# The doubled pair and the known product direction.
r=(8/(3*pi))**2
bell=H([.25]*4)
pair=H([.5,.5])
close(bell,2*pair)
close(H([1]),0.)
print('Bell and dephased doubled entropies',bell,pair)
for spectrum in [[1,0,0,0],[.5,.5,0,0],[.25]*4]:
    contact=(sum(map(sqrt,spectrum))/2)**2
    close(contact,sum(t>0 for t in spectrum)/4)
    print('P=2, identity acceptance',spectrum,contact)
print('identity test, entropy coefficient, separation coefficient',r,2*(1-r),2*r)
for p in [2,4,8,16,256]:
    M=p*p
    X=p**3
    u=M/X+1/sqrt(X)
    close(u,(1+1/sqrt(p))/p)
    four=[Q(X**(4-s-t)*M**(2+s+t)*M**(2-abs(s-t)),(X*M)**4)
          for s,t in product(range(2),repeat=2)]
    assert four==[1,Q(1,X),Q(1,X),Q(M**2,X**2)]
    err=float(sum(four)-1)
    assert err<=2*u*u
    print('P=B, M, X, open, pair, Gram mean error, flat entropy',
          p,M,X,M*M,X*X,err,2*log(M))

# Count free cycles for each of the 24 independent contractions.
def dist(f,g):
    # Components of the equality graph between paired indices.
    blocks=[{j} for j in range(len(f))]
    for i,j in zip(f,g):
        x,y=next(s for s in blocks if i in s),next(s for s in blocks if j in s)
        if x!=y:
            x.update(y)
            blocks.remove(y)
    return len(f)-len(blocks)

a,b,c=(3,2,1,0),(1,0,3,2),(0,1,2,3)
terms=Counter(tuple(dist(f,g) for g in (a,b,c)) for f in permutations(range(4)))
assert sum(terms.values())==24 and terms[0,2,2]==1
assert min(sum(t) for t in terms)==4
assert {k for k in terms if k[:2]==(1,1)}=={(1,1,3)}
print('second moment, multiplicities by (physical, inner, outer)',sorted(terms.items()))
for M,X in [(4,8),(16,64),(256,4096)]:
    D2=sum(mult*Q(M**4,X**i*M**(j+k)) for (i,j,k),mult in terms.items())
    err=D2-1-Q(2,X)
    assert 0<=err<=Q(23*M,X)
    print('M, X, E Tr D^2/n, E squared discrepancy per direction',M,X,float(D2),float(err))

# Verify the ordinary transpose in the realignment formula on complex tables.
rng=Random(563097)
def z():
    return complex(rng.gauss(0,1),rng.gauss(0,1))/sqrt(2*X*M)

M,X=4,8
def table():
    return [[[z() for k in range(M)] for i in range(X)] for a in range(M)]

def doubled(T):
    # Both tables stored with their outer label first.
    return [[sqrt(M)*sum(T[a][i][k]*T[a][j][l].conjugate() for a in range(M))
             for k,l in product(range(M),repeat=2)] for i,j in product(range(X),repeat=2)]

for _ in range(3):
    T,V=table(),table()
    F=[[sqrt(M)*sum(T[a][i][k]*V[b][j][k] for k in range(M))
        for a,b in product(range(M),repeat=2)] for i,j in product(range(X),repeat=2)]
    direct=realign(prod(F,adj(F)),X)
    test=prod(doubled(T),trans(doubled(V)))
    for first,second in zip(direct,test):
        for x,y in zip(first,second):
            close(x,y)

# A link either crosses an ordinary cut or is contained on one side.
# A reflected pair counts twice the link entropy if it consists of both ends.
def defects(a,b):
    def ordinary(i):
        return int(((a-i)%4<2)!=((b-i)%4<2))
    def reflected(i):
        return 2*int({i,(i+1)%4}=={a,b})
    return [ordinary(i+1)-(reflected(i)+reflected(i+2))/2 for i in range(2)]

for a,b in combinations(range(4),2):
    expected=int(b-a==2)
    assert defects(a,b)==[expected,expected]
    print('single link, sites and signed readings in nats',
          a+1,b+1,[v*log(2) for v in defects(a,b)])
close(pair-(pair+pair)/2,0.)
# Assess the error scale and the extensive coefficient, both divided by m.
for P,B in [(4,4),(4096,16),(16,4096),(2**24,2**24),(2**160,16)]:
    p,b=log(P),log(B)
    x,m=p+2*b,p+b
    u=(1+1/sqrt(P))/B
    assert 1<x/m<2 and x*sqrt(u)/m<2*sqrt(2/B)
    if P==B:
        close(2*r*p/m,r)
        close(x/m,1.5)
    print('log2 P, log2 B, x/m, error scale/m, lower coefficient',
          p/log(2),b/log(2),x/m,x*sqrt(u)/m,2*r*p/m)

# The four-qubit root and the strict sign.
W=[[2,0,0,0],[0,1,1,0],[0,1,1,0],[0,0,0,0]]
W=[[x/sqrt(8) for x in row] for row in W]
rho=prod(W,W)
close(rho[0][0],.5)
for i,j in product([1,2],repeat=2):
    close(rho[i][j],.25)
C=realign(W,2)
v=sqrt(2)
for eig,vec in [(1+v,[1+v,0,0,1]),(1-v,[1-v,0,0,1]),
                (1,[0,1,1,0]),(-1,[0,1,-1,0])]:
    for row,y in zip(C,vec):
        close(sum(t*x for t,x in zip(row,vec)),eig*y/sqrt(8))
q=[(3+2*v)/8,1/8,1/8,(3-2*v)/8]
t=(2+v)/4
close(H(q),2*H([t,1-t]))
d=H(q)-log(2)
close(d,2*log(2)-v*log(1+v))
# Positive odd logarithm series with the last denominator held constant.
upper=sum(Q(1,2**j*(2*j+1)) for j in range(4))+Q(1,8*9)
lower=Q(2,3)+Q(2,81)
assert upper==Q(1573,1260) and lower==Q(56,81)
assert upper<Q(38,21)*lower
assert d>4*log(2)/21>0
print('W spectrum, entropy, excess, log bounds',q,H(q),d,upper,lower)
mixed=sum(Q(1,4)*Q(1,2)**2 for _ in range(4))
assert mixed==Q(1,4) and Q(846,1000)-mixed==Q(596,1000)
print('four-ion runs, mixture, measured difference and quoted uncertainty',
      3**4*100,float(mixed),.846-float(mixed),.011)

# Keep unequal endpoint constants and regulators even in the angle test.
def geometry(z,c,cut,s):
    def d(i,j):
        return abs(z[i%4]-z[j%4])
    def S(i,j):
        return c/3*log(d(i,j)/sqrt(cut[i%4]*cut[j%4]))+s[i%4]+s[j%4]
    def sr(i):
        j,k=i+1,i+2
        ray=d(i,j)/d(j,k)
        deriv=d(i,k)/d(j,k)**2
        return c/3*log(2*ray/(deriv*cut[j%4]))+2*s[j%4]
    for i in range(4):
        j,k=i+1,i+2
        close(sr(i)-S(i,j)-S(j,k)+S(i,k),c*log(2)/3)
        eta=d(i,j)*d(k,i+3)/(d(i,k)*d(j,i+3))
        close(S(j,i+3)-(sr(i)+sr(k))/2,-c*log(4*eta*(1-eta))/6)
    value=S(1,3)-(sr(0)+sr(2))/2
    delta=.03
    unmatched=S(1,3)-(sr(0)+2*delta+sr(2)+2*delta)/2
    close(unmatched,value-2*delta)
    return value

for deg in [30,45,60,90,120,135,150]:
    a=deg*pi/180
    corners=[1,phase(1j*a),-1,-phase(1j*a)]
    for _ in range(32):
        u=rng.random()*.85*phase(2j*pi*rng.random())
        z=[(w-u)/(1-u.conjugate()*w) for w in corners]
        cut=[10**(-3-rng.random()*2) for _ in z]
        offsets=[rng.random() for _ in z]
        val=geometry(z,.5,cut,offsets)
        close(val,-log(sin(a))/6)
    eta=abs(corners[0]-corners[1])**2/4
    close(eta,sin(a/2)**2)
    print('Ising, angle in degrees, cross ratio, defect',deg,eta,val)
# Compare the continuum formula with the published four-decimal fit.
assert round(log(2)/6,4)==.1155
print('Ising adjacent excess and fit',log(2)/6,.1155)

# Four levels. Retain any two columns of this table and every ordered
# pair occurs exactly once. The complementary two columns give the same test.
twice=[0,2,3,1]
table4=[(a,b,a^b,a^twice[b]) for a,b in product(range(4),repeat=2)]
for i,j in combinations(range(4),2):
    assert len({(row[i],row[j]) for row in table4})==16
# Every pair has 16 ordinary weights and one reflected weight.
# Give two such sectors equal weights. The third carries four W states.
alpha=d/(d+log(2))
print('positive branch mass and distance limit',alpha,sqrt(alpha))
assert alpha>Q(4,25)
w=[alpha/2,alpha/2,1-alpha]
pair=[1/16]*16
wc=[a*b*c*d4 for a,b,c,d4 in product(q,repeat=4)]
p=[u*x for u in w for x in pair]
ref=[w[0],w[1]]+[w[2]*x for x in wc]
close(H(p),H(ref))
close(H(p),H(w)+4*log(2))
assert len(p)==48 and len(ref)==258
assert 4+4+2**4==24
print('n=4 mass per sector, ordinary pair rank, two entropies',
      w,len(p),H(p),H(ref))
margin=sqrt((1-.4**2/alpha)/(40*e))
print('sufficient cap divided by P^(3/2) below',margin)
for n in [2,4,6,12,18,24,30,36,42]:
    P=2**(n//2)
    cap=ceil(sqrt(3)*P)
    assert P**2+2*P<=3*P**2<=cap**2
    delta=sqrt(40*e*cap**2/P**3)
    if cap<margin*P**1.5:
        assert sqrt(alpha*(1-delta**2))>.4
    if delta<1:
        print('flag example n, P, cap, overlap and distance bound',n,P,cap,
              delta,sqrt(alpha*(1-delta**2)))

# Two disjoint paths carry the two coordinates in every order of the sites.
def contraction(order,M,probs):
    pos=order.index(1)
    answer=Counter()
    norm=sqrt(sum(probs[:M*M]))
    for edges in product(range(M),repeat=4):
        if any(edges[i-1]!=edges[i] for i in (1,2,3) if i!=pos):
            continue
        first=M*edges[0]+edges[-1]
        second=M*edges[pos-1]+edges[pos]
        if first<len(probs):
            answer[first,second]+=sqrt(probs[first])/norm
    assert all(i==j for i,j in answer)
    close(sum(v*v for v in answer.values()),1)
    return sum(v*sqrt(probs[i]) for (i,j),v in answer.items())

for M in (1,2,3,4):
    for length in (1,M*M,2*M*M+1):
        for _ in range(3):
            p=sorted([rng.random() for _ in range(length)],reverse=True)
            p=[x/sum(p) for x in p]
            for order in permutations([1,2,3]):
                value=contraction((0,)+order,M,p)
                close(1-value**2,sum(p[M*M:]))
for M,length in [(2,5),(3,12)]:
    p=[1/length]*length
    for order in permutations([1,2,3]):
        v=contraction((0,)+order,M,p)
        close(v**2,M**2/length)
    print('cap, input rank, trace and vector distances',
          M,length,sqrt(1-v*v),sqrt(2-2*v))

# Check the rescaling of the two-sided copy bound on both sides of the maximum.
# Only the algebra is tested. No unknown universal constant is estimated.
for k in [2,8,32,128,512]:
    M=2**k
    rank=M*M
    for pi_star in [Q(0),Q(1,8),Q(1,2),Q(7,8),Q(1)]:
        slots=round((rank-1)/(3+pi_star))
        assert 4*slots+1<=2*rank+1
    for scaled in [.125,.5,.75,1.,2.,4.]:
        eps=scaled/log(M)
        t=(eps*log(M))**2
        u=(eps*log(rank))**2
        close(u,4*t)
        ratio=t*max(1,t)/(u*max(1,u))
        close(ratio,.25 if scaled<=.5 else 1/(16*min(t,1)))
        assert 1/16-1e-13<=ratio<=1/4+1e-13
print('dimension and copy rescaling checks passed')
