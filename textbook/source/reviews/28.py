"""Chapter 28. Finite examples and analytic finite sums, using nats."""
from math import exp, fsum, log, sqrt, isclose, floor
from itertools import permutations
from fractions import Fraction
from math import comb, factorial
from collections import Counter

def check(a,b):
    assert isclose(a,b,rel_tol=1e-10,abs_tol=1e-10), (a,b)

def binary(u):
    return -u*log(u)-(1-u)*log(1-u)

# Worst endpoint of the fixed-budget argument.
k=1
t=min(k,1)/16
err=t/16384
assert 4*log(1+4*t) <= 16*t <= k
assert 2*sqrt(7)/8 < .75
assert 1-2*t-t/2048 >= .75
check(exp(-2*log(4/3)),9/16)
check(32/9*(1/16+1/32),1/3)
assert 1-2/32-(1/3+2/32)**2 > .5
check(32/2048,1/64)
assert (1+sqrt(2)*(1+1/sqrt(1-4*t)))*err <= 5*err < t/2048
print("t, vector obstruction, gap upper bound",t,err,4*log(1+4*t))

def distance(p,q):
    # Count the swaps needed to rearrange p into q.
    r=list(p)
    count=0
    for i,j in enumerate(q):
        if r[i]!=j:
            k=r.index(j)
            r[i],r[k]=r[k],r[i]
            count+=1
    return count

id4=(0,1,2,3)
alpha=(3,2,1,0)
beta=(1,0,3,2)
group=list(permutations(id4))
powers=Counter()
for p in group:
    for q in group:
        u=distance(p,id4)+distance(q,id4)
        v=distance(alpha,p)+distance(beta,q)
        w=distance(p,q)
        powers[4*u+5*v+2*w]+=1
assert sum(powers.values())==576
assert min(powers)==20 and powers[20]==2 and powers[21]==4
for m in (4,16,256,4096,65536):
    a=m**2
    b=int(m**2.5)
    L=log(m)
    assert b*b==m**5
    expect=fsum(n*m**(10-p/2) for p,n in powers.items())
    lower=m**10*(b**-4+(a**-2-b**-2)**2/(m*m-1))
    check(lower,1+(m-1)/(m+1))
    assert lower<=expect
    check(log(b**3/(b*a**2)),L)
    print("m, scaled mean of W, lower coefficient",m,expect,lower)
# Ordinary split with d1=m at the smallest nontrivial square.
m=4
b=32
a=16
d1,d2=4,8
N=a*b*m
assert N==2048
for left,right in ((d2/b,d1/(b*a*m)), (d1/b**2,d2/(b*a*a)), (1/b**2,1/a**2)):
    print("purity terms",left,right)
check(log(b/d2)+log(b*b/d1)-2*log(a),log(m))
check(5.5-2/16,5.375)
check(2*2.5+.25,5.25)
e=.001
assert 2*e/(.99-2*e)<3*e
assert 1/(1e-4-e*e) < 20000
assert .8**2 > .6
assert 30*e<1
for u in (.01,.0001):
    print("padding weight, distance, extra reflected entropy",
          u,sqrt(2-2*sqrt(1-u)),2*(binary(u)+u*1000*log(2)))
for D in (16,256,4096):
    n=D*D
    L=log(D)
    r=floor(n/L)
    for k,s in ((D,D*r),(r,n)):
        multiplier=k*(k+s)/(k*s+1)
        print("D,r,leg,mean scaled purity",D,r,k,multiplier)
    W=fsum(D**(-distance(p,alpha)-distance(p,beta))*r**(-distance(p,id4))
           for p in group)
    assert W>=D**-4
    print("scaled single-tensor mean, information scale",D**4*W,log(n/r))

# Brydges et al., Eq. (2) and Fig. 2, 10 ions.
assert 500*150==75000
assert 150*149//2==11175
assert 500*11175==5587500
check(.74+.07,.81)
check(.74-.07,.67)
assert 2**10-1==1023
check(2**10*(-.5)**3,-128)
for p in (0,.1,.2,.5,.9,1):
    # In a Haar basis the probability of the first outcome is
    # p*x+(1-p)*(1-x) with x uniform on [0,1]. Integrate the quadratic.
    prob=lambda x:p*x+(1-p)*(1-x)
    score=lambda r:2*(r*r+(1-r)**2)-2*r*(1-r)
    check((score(prob(0))+4*score(prob(.5))+score(prob(1)))/6,p*p+(1-p)**2)

# Four matrix factors in the two-tensor model.
types=Counter()
leading=[]
for p in group:
    for q in group:
        u=distance(p,id4)+distance(q,id4)
        v=distance(alpha,p)+distance(beta,q)
        w=distance(p,q)
        assert u+v>=4 and (u+v)%2==0
        if u+v==4:
            types[u,v,w]+=1
            assert w==(0,1,2,3,2)[u]
        if 4*u+5*v+2*w==20:
            leading.append((p,q))
assert leading==[(id4,id4),(alpha,beta)]
print('shortest path counts',sorted(types.items()))
for p in group:
    d=distance(alpha,p)+distance(beta,p)
    if distance(id4,p)<=1:
        assert d>=4
    assert d>=2

# Every shape allowed in three small squares, with an extra wide shape
# from an unrestricted padding map checked separately.
shapes=0
for m in (4,9,16):
    a,b=m**2,int(m**2.5)
    for i in range(m,int(b*m**.25)+1):
        for j in range(max(1,(b+i-1)//i),int(b*m**.25/i)+1):
            assert b<=i*j<=b*m**.25
            assert i/(j*a*m)<=m**(-.25)+1e-14
            assert j*b/(i*a*a)<=m**(-.75)+1e-14
            check((a/b)**.25,m**(-1/8))
            check((b/(m*a))**.25,m**(-1/8))
            check(a*a/(b*b),1/m)
            check(log(b/j)+log(b*b/i)-2*log(a),log(m)-log(i*j/b))
            shapes+=1
    assert m*b>b*m**.25
print('admissible shapes',shapes)

# Scalars for the positive matrix tails and the net.
for j in range(1,1000):
    u=j/1000
    assert u-log(1+u)>=u*u/4
    assert -u-log(1-u)>=u*u/4
    assert (1+u)*log(1+u)-u>=u*u/4
    assert (1-u)*log(1-u)+u>=u*u/2
assert (1+sqrt(2))/8<.5
assert 2*log(17)<6 and 4*log(33)<14
assert 80*(4/3)<110
assert floor(2**2/log(2))==5>4
assert floor(4**2/log(4)**10)==0
for d,k,r in ((21,1,1),(81,1,1),(220,1,220)):
    u=Fraction(20*(r+d*k),d*d-1)
    if d==21:assert u==1
    if d==81:assert 4*u==1
    if d==220:assert Fraction(110*(r+d*k),d*d)==1
assert sum(Fraction(3**j,factorial(j)) for j in range(6))>17
assert sum(Fraction(7,2)**j/factorial(j) for j in range(10))>33
for d in (2,3,16,256):
    check(20/(d*d-1)*4,80/(d*d-1))
    assert 80/(d*d-1)<=110/d**2
    # At d=2 use the full support only, since the logarithmic law
    # requests more columns than the ambient dimension there.
    r=d*d if d==2 else floor(d*d/log(d))
    assert 1<=r<=d*d
    for k in range(1,d+1):
        u=20*(r+d*k)/(d*d-1)
        assert 2*r*log(17)+4*d*k*log(33)-u*(d*d-1)<=-6*d

# The entropy-bearing prefix and the projected dimensions.
for e in (0,.0001,.001):
    s=1-2*e
    assert .99*s>=.5 and 1/s<=1+3*e
    assert 1-e/(.99*s)>=1-2*e
    assert .99-2*e>.8
    h=0 if e==0 else binary(3*e)
    threshold=(log(20000)-4*log(.6)+6*e*log(20000)+3*h)/(1-30*e)
    print('error, threshold in log m without the vanishing terms',e,threshold)
    for L in (30,50,100):
        low=(1.5-8*e)*L-L/4-2
        assert low>L
        top=30*e*L+6*e*log(20000)+3*h
        bottom=L-log(20000)+4*log(.6)
        assert bottom>top
    check(5*e+3*e,8*e)
for L in (10,50,100):
    p=exp(-L/4)
    assert -2*log(p*p+(1-p)**2*exp(-L))<=L+1e-10
    check(2*(1-sqrt(1-p)),2*p/(1+sqrt(1-p)))

def H(p):
    return -fsum(i*log(i) for i in p if i>0)
for p,q in (([.25,.25,.25,.25],[.35,.25,.25,.15]),
            ([.3,.45,.25],[.25,.25,.5]),
            ([1,0],[.998,.002])):
    s=fsum(map(min,p,q))
    common=[min(i,j)/s for i,j in zip(p,q)]
    check(s,1-fsum(abs(i-j) for i,j in zip(p,q))/2)
    cross=-fsum(l*log(i) for i,l in zip(p,common) if l>0)
    assert cross<=H(common)-log(s)+1e-10
    assert s*H(common)<=H(q)+1e-10
    print('common weight, normalized law, cross entropy',s,common,cross)

# A support estimate with a positive numerical lower bound. At the same
# shape, Markov on the excess over 1/r gives an explicit purity test.
from decimal import Decimal, localcontext
with localcontext() as ctx:
    ctx.prec=340
    D=2**512
    n=D*D
    ell=Decimal(D).ln()
    r=int(Decimal(n)/ell)
    lower=ell-110*(1+Decimal(r)*ell/n)
    expected=Decimal(r*r-1)/(n*r+1)
    u=Decimal(1)/20
    upper=2*((Decimal(n)/r).ln()+(1+u).ln())
    assert lower>134 and upper<12 and 2*lower-upper>256
    assert expected/u < Decimal('.057')
    print('large example, entropy floor, reflected ceiling, gap floor, Markov loss',
          *(float(v) for v in (lower,upper,2*lower-upper,expected/u)))

# A full-rank square cut with one half of the total mass on a single
# Schmidt coefficient provides a useful control for the identity test.
for p in ([.5,.5],[.5,.25,.25],[.5]+[.1]*5):
    test=fsum(sqrt(x) for x in p)
    assert H(p)<=2*log(test)+1e-10
    print('H, twice log sum of roots',H(p),2*log(test))

# Every grouping of a readable label corresponds to a binary measurement.
# Do the finite arithmetic in rational numbers, with unequal reader laws.
for m in range(1,11):
    p=[Fraction((j+1)**2,sum(i**2 for i in range(1,m+1))) for j in range(m)]
    q=[Fraction(2*(m-j),m*(m+1)) for j in range(m)]
    mean=Fraction()
    for subset in range(1<<m):
        a=sum(p[i] for i in range(m) if subset & (1<<i))
        b=sum(q[i] for i in range(m) if subset & (1<<i))
        mean+=Fraction(a*(1-b)+b*(1-a),1<<m)
    assert 1-2*mean==sum(i*j for i,j in zip(p,q))<=max(p)
print("Grouped labels, exact checks",2**11-2)

eta=2e-7
for j in range(501):
    e=j*1e-3/500
    branch=e+sqrt(2)*(e+sqrt(2*(e*e+2*eta)))
    assert branch<.005
    v=.005
    assert 1/(.0001-v*v)<13334
    assert .99-2*v>.8
    assert 1.5-8*v-.25>1
    assert 30*v<1
    assert 2*v/(.99-2*v)<3*v
print("Worst branch error ceiling",branch)

# Enumerate the one-tensor quartic moment with the logarithmic rank floor.
# This checks the excess over the trace direction for every permutation.
onesite=Counter((distance(alpha,p)+distance(beta,p),distance(id4,p)) for p in group)
assert onesite=={(2,2):2,(2,3):2,(4,0):1,(4,1):4,(4,2):9,(4,3):4,(6,1):2}
for D in (32,257,4096,65536):
    for power in (.5,1,2):
        ell=log(D)
        r=floor(D*D/ell**power)
        total=sum(Fraction(c*D**4,D**j*r**k) for (j,k),c in onesite.items())
        # Group all terms with j<4 and all other nonidentity permutations.
        assert 0<=total-1<=Fraction(4*D*D,r*r)+Fraction(19,r)
        print("D, logarithm power, scaled quartic excess",D,power,float(total-1))

# The contact with the product of the two normalized identity vectors
# bounds the top probability for all states, irrespective of the rank law.
for D in (2,3,7):
    n=D**2
    for r in (1,D,n):
        p=[1/r]*r
        entry=sum(sqrt(x) for x in p)/D
        check(entry*entry,r/n)
        check(-4*log(entry),2*(log(n)-H(p)))


# Centered moments on A. Count every pairing with and without coincident
# fixed points, then compare the centered sum with binomial inversion.
m,a,b=4,16,32
ordinary=[Fraction(1)]
for q in range(1,6):
    identity=tuple(range(q))
    cycle=identity[1:]+identity[:1]
    rows=[(p,distance(p,identity),distance(p,cycle)) for p in permutations(identity)]
    total=remain=Fraction()
    count=0
    for p,u,v in rows:
        for r,x,y in rows:
            w=distance(p,r)
            term=Fraction(a**(2*q-2-v-y),b**(u+x)*m**w)
            total+=term
            if all(p[j]!=j or r[j]!=j for j in identity):
                assert u+x+w>=q
                assert v+u>=q-1 and y+x>=q-1
                assert term<=Fraction(1,2**q)
                remain+=term
                count+=1
    ordinary.append(total)
    assert remain==sum((-1)**(q-j)*comb(q,j)*ordinary[j] for j in range(q+1))
    assert count==(0,3,26,453,11844)[q-1]
    print("Moment, pairings after centering, mean per eigenvalue",q,count,remain)
assert 4-16/2+16/8==-2
print("Sixteenth moment, failure probability prefactor",factorial(16)**2)

# Exact powers in the two-tensor fourth-moment sum. Outside the shortest
# paths the exponent is at least 13 by v+w >= distance(alpha,beta) = 2.
assert all(p>=26 for p in powers if p>23)
assert [powers[j] for j in range(20,26)]==[2,4,6,4,0,0]
for q,rounded in ((16,22744),(256,20157)):
    m=q*q
    low=2+Fraction(4,q)+Fraction(6,q*q)+Fraction(4,q**3)
    high=low+Fraction(560,m**3)
    exact=sum(Fraction(count,q**(p-20)) for p,count in powers.items())
    assert Fraction(2*rounded-1,20000)<low<exact<high<Fraction(2*rounded+1,20000)
    print("Two-tensor bracket",m,low,high)

# The floor can also be controlled without using a decimal logarithm.
z=Fraction(1,3)
floor_log=1024*sum(z**(2*j+1)/(2*j+1) for j in range(3))
ceiling_log=floor_log+1024*z**7/(7*(1-z*z))
assert 354<floor_log==Fraction(431104,1215)
assert floor_log<ceiling_log==Fraction(3018368,8505)<355
assert (1<<1024)>355*356
assert Fraction(20,354)+Fraction(1,18000)<Fraction(57,1000)
assert Fraction(356*21,20)<Fraction(67591,175)==sum(Fraction(6**j,factorial(j)) for j in range(11))
assert 354-220==134 and 2*134-12==256
print("Finite log bounds at D=2^512",floor_log,ceiling_log)

# Three-level Weyl check. A sum of powers of a primitive cube root is
# rational when the multiplicities of powers one and two coincide.
def phase_sum(powers):
    counts=Counter(k%3 for k in powers)
    assert counts[1]==counts[2]
    return counts[0]-counts[1]

triples=range(3)
pairs=[(p,q) for p in triples for q in triples]
for p,q in pairs:
    for j in triples:
        # Apply U_pq, then U_(-p,-q).
        assert (2*p*q+q*j+2*p*q-q*(j+p))%3==0
    for u,v in pairs:
        # Trace U_pq* U_uv. Different shifts force zero.
        gram=phase_sum(2*u*v+v*j-2*p*q-q*j for j in triples) if p==u else 0
        assert gram==3*((p,q)==(u,v))
for j in triples:
    for k in triples:
        assert phase_sum(q*(j-k) for q in triples)==3*(j==k)
        for p in triples:
            # The remaining shift produces |-k,-j>.
            c=phase_sum(q*(4*p+j+k) for q in triples)
            assert c==3*((p+j+k)%3==0)
            if c:
                assert (j+p)%3==(-k)%3 and (k+p)%3==(-j)%3
trace_P=sum((j+k)%3==0 for j,k in pairs)
assert trace_P==3 and (9+trace_P)//2==6 and (9-trace_P)//2==3
assert 2*Fraction(3,8)**2==Fraction(9,32)
x,y=sqrt(1+t/4),sqrt(1-t/2)
f,g=(x+y)/2,(x-y)/2
check(f*f+g*g,1-t/8)
check(2*f*g,3*t/8)
law=[(f+g/3)**2]+[(g/3)**2]*8
check(sum(law),1)
s=H(law)
r=-log(fsum(u*u for u in law))
print("Three-level test, f, g, amplitudes, SR, R2, gap bound",
      f,g,sqrt(law[0]),sqrt(law[1]),s,r,2*s-r)

# Rank rectangle. The cut includes both end cells. Store the weights in
# hundred-thousandths for exact comparisons with the discarded mass.
left28=[Fraction(i,100000) for i in (50000,30000,18000,1500,499,1)]
right28=[Fraction(i,100000) for i in (57000,40000,2000,600,399,1)]
def prefix28(v):
    assert v==sorted(v,reverse=True) and sum(v)==1
    return next(i for i in range(1,len(v)+1) if sum(v[:i])>=Fraction(99,100))
r1,r2=prefix28(left28),prefix28(right28)
assert (r1,r2)==(4,3)
cells=sorted((u*v,i+1,j+1) for i,u in enumerate(left28) for j,v in enumerate(right28))
discard=cells[:4]
assert {(i,j) for _,i,j in discard}=={(6,6),(6,5),(5,6),(6,4)}
toss=sum(x for x,_,_ in discard)
assert toss==Fraction(1499,10**10)<Fraction(1,10**6)
rect=sum(left28[:r1])*sum(right28[:r2])
tail=sum(left28[r1-1:])*sum(right28[r2-1:])
both=left28[r1-1]*right28[r2-1]
assert rect==Fraction(98505,10**5)
assert tail==Fraction(6,10000)
assert both==Fraction(3,10000)
assert max(r2,(32+r1-1)//r1)==8
print('retained prefix, inclusive tails, common cell, discarded mass',rect,tail,both,toss)

# Mesh constants, entropy conditioning and normalized projection.
assert 9-2*log(9)>0
assert Fraction(11,2)-Fraction(1,8)==Fraction(43,8)
assert Fraction(43,8)-Fraction(21,4)==Fraction(1,8)
assert 16*20*Fraction(21,4)==1680
assert sum(Fraction(3**j,factorial(j)) for j in range(6))==Fraction(92,5)
assert sum(Fraction(7,2)**j/factorial(j) for j in range(10))==Fraction(175207859,5308416)
assert .99**3/1.1>exp(-1)
for j in range(501):
    eps=j/100000
    s=1-2*eps
    assert 1/s<=1+3*eps
    assert 1-eps/(s*.99)>=1-2*eps
    assert 2*eps/(.99-2*eps)<=3*eps
    assert 1/(10**-4-eps**2)<=20000
    assert 1.5-8*eps-.25>=1.21
    assert 30*eps<=.15
for p in (.5,.75,.99999,1):
    for h in (1,2,16,1024):
        for lam in (.5,.6,.8,1):
            for z in (1e-6,.01,.1,.24):
                for M in (lam*lam/h,1,16):
                    value=p*(-log(M)+log(p)+2*log(lam-z))
                    error=(1-p)*(abs(log(M))+2*log(2)+1)+8*z
                    assert value>=-log(M)+2*log(lam)-error-1e-12
print("projection and clipping tolerances",501,"conditional entropy tests",4*4*4*4*3)

# Exercises. A witness for the exactly flat second tensor in the split
# problem is uniform on (i,j) with equal parity in 16 by 4. Give each of
# these 32 pairs its own C coordinate.
pairs28=[(i,j) for i in range(16) for j in range(4) if i%2==j%2]
assert len(pairs28)==32
assert set(Counter(i for i,_ in pairs28).values())=={2}
assert set(Counter(j for _,j in pairs28).values())=={8}
purities=[(Fraction(1,4),Fraction(1,512)),(Fraction(1,256),Fraction(1,1024)),(Fraction(1,1024),Fraction(1,256))]
assert [Fraction(2048,2049)*(u+v) for u,v in purities]==[Fraction(j,2049) for j in (516,10,10)]
for m in (4,9,16,256):
    a,b=m**2,int(m**2.5)
    second=Fraction(2*a,b*m)+Fraction(a*a,b*b)
    check(float(second),2*m**-1.5+1/m)
    check(float(second)*a*a*m**.25,2*m**(11/4)+m**(13/4))
for j in (2,10,100):
    u=1/j**2
    assert sqrt(2-2*sqrt(1-u))<=sqrt(2)/j
    assert 2*(binary(u)+u*j**3*log(2))>=2*j*log(2)
for D in (2,3,16,256,4096):
    r=D
    scaled=sum(Fraction(c*D**4,D**j*r**k) for (j,k),c in onesite.items())
    assert 3<=scaled<=3+Fraction(21,D)
    r=floor(D**2/log(D))
    if D>=3:
        scaled=sum(Fraction(c*D**4,D**j*r**k) for (j,k),c in onesite.items())
        assert 0<=scaled-1<=Fraction(6,r)+Fraction(17*D**2,r**2)
for D,r,w in ((16,92,1.0234),(256,11818,1.7130),(4096,2017033,2.1184)):
    assert floor(D**2/log(D))==r
    assert round(log(D**2/r),4)==w
assert round(log(4),2)==1.39
assert round(2*H(law)+log(fsum(v*v for v in law)),8)==.00272731
print("All five exercise checks passed.")
