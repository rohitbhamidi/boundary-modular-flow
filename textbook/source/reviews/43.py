"""Chapter 43. Finite tests of the projections, shuffles and chord formulas.

Only the Python standard library is used. The computations do not estimate
a missing twist cost, construct an augmented quantum measurement or fit a
positive law as configurations vary.
"""
from cmath import exp as cexp
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import cos, exp, factorial, fsum, log, pi, prod, sin, sinh, sqrt
from random import Random

checks=0
rng=Random(430117)


def check(p):
    global checks
    if not p:
        raise AssertionError(checks)
    checks+=1


def near(x,y,tol=2e-11):
    check(abs(x-y)<tol*max(1,abs(y)))


# Printed polarization data for three measured parties. The four errors
# are the reported Poisson standard deviations, in the same setting order.
observed=(.689,-.710,-.718,-.655)
errors=(.040,.042,.038,.044)
combine=abs(observed[0]-fsum(observed[1:]))
sd=sqrt(fsum(err**2 for err in errors))
near(combine,2.772)
near(round(combine,2),2.77)
near(round(sd,2),.08)
check((combine-2)/sd>9)
for a,b,c,d,e,f in product((-1,1),repeat=6):
    terms=(a*b*c,-a*e*f,-d*b*f,-d*e*c)
    check(prod(terms)==-1)
    check(abs(sum(terms))==2)


def dot(x,y):
    return fsum(a*b for a,b in zip(x,y))


def unit(x):
    r=sqrt(dot(x,x))
    return tuple(t/r for t in x)


def delta(y,h,k,z):
    def ramp(v):
        return max(v-z,0)
    return ramp(y+h+k)-ramp(y+h)-ramp(y+k)+ramp(y)


# Test the four-point difference at the interior and left boundary.
a=2*log(sinh(pi/2))
for j in range(500):
    u=rng.random()*.5
    y,h,k=sorted(-rng.random()*a for _ in range(3))
    h,k=h-y,k-h
    z=rng.uniform(-a,0)
    near(delta(y,h,k,z), max(0,min(z-y,y+h+k-z,h,k)))
    atoms=[(-a,u),(0,1-2*u),(a,u)]
    def curve(v):
        return sum(p*max(v-z,0) for z,p in atoms)
    near(curve(y)-curve(-y),y)
    near(curve(0),u*a)
    near(sum(p*delta(y,h,k,z) for z,p in atoms),0)
    near(sum(p*delta(-1.5*a,.5*a,.5*a,z) for z,p in atoms),u*a/2)
print('a, tie height and edge test for equal endpoint atoms',a,a/2,a/4)


# Classical X,Y in {-1,1}, quantum Z a single spin. A block of rho is
# (1+x alpha X + y beta Z + xy gamma Y)/8 in Pauli notation. Sign changes
# move the four blocks into one another by proper rotations of the spin.
# A pair is (1+x alpha X)/4 or (1+y beta Z)/4. The overlap of two rank-one
# spin projections is (1+u.v)/2 with u,v their Bloch unit vectors.
pm=(-1,1)
def spin(alpha,beta,gamma):
    r=(alpha,beta,gamma)
    R=sqrt(dot(r,r))
    check(0<R<1)
    def pair(t):
        return log(1-t*t)/2-log(4),log((1+t)/(1-t))/2
    A,s=pair(alpha)
    B,t=pair(beta)
    h=(s,t,0)
    H=sqrt(dot(h,h))
    axis=unit(h)
    overlap=dot(unit(r),axis)
    # sigma in this block has log (A+B+log(2)) 1 + h.Pauli
    base=A+B+log(2)
    sig=[exp(base+v*H) for v in pm]
    rho=[(1+v*R)/8 for v in pm]
    check(4*sum(sig)<=1+1e-13)
    law=[(log(rho[i]/sig[j]),2*rho[i]*(1+v*w*overlap))
         for i,v in enumerate(pm) for j,w in enumerate(pm)]
    near(sum(p for _,p in law),1)
    near(sum(exp(-x)*p for x,p in law),4*sum(sig))
    d=sum(x*p for x,p in law)
    v2=sum(x*x*p for x,p in law)
    def S(t):
        return -sum(((1+v*t)/2)*log((1+v*t)/2) for v in pm)
    near(d,S(alpha)+S(beta)-S(R)-log(2))
    # Independent comparison via log rho - log sigma in the Pauli basis.
    c=log(rho[0]*rho[1])/2-base
    b=tuple(v*log(rho[1]/rho[0])/2-w for v,w in zip(unit(r),h))
    near(v2,c*c+dot(b,b)+2*c*dot(b,r))
    for cut in (d/4,.03,.12,.2,.4,.8):
        factor=exp(cut)
        diff=1/8-factor*sum(sig)/2
        vector=tuple(x/8-factor*z*(sig[1]-sig[0])/2 for x,z in zip(r,axis))
        radius=sqrt(dot(vector,vector))
        projection=unit(vector)
        hits=[w for w in pm if diff+w*radius>0]
        success=sum((1+w*dot(r,projection))/2 for w in hits)
        false=2*sum(sum(sig)+w*dot(axis,projection)*(sig[1]-sig[0])
                    for w in hits)
        excess=4*sum(diff+w*radius for w in hits)
        near(success-factor*false,excess)
        check(false<=exp(-cut)+1e-12)
        check(d>=cut*success-log(2)-1e-12)
        tail=sum(p for x,p in law if x>2*cut)
        check(sqrt(tail)<=exp(-cut/2)+sqrt(excess)+1e-12)
        if d>=3*cut:
            check(tail>=cut*cut/v2-1e-12)
        if (alpha,beta,gamma,cut)==(.3,.4,.5,.2):
            print('spin, mass of sigma, CMI, success, false',4*sum(sig),d,success,false)


spin(.3,.4,.5)
for _ in range(120):
    spin(*(rng.uniform(.03,.57) for _ in range(3)))


# Fixed-rank gap. Enumerate elements of C_m wr S_b, record number of sites
# per cycle, then use exact energies for the diagonal Ising seed.
def gaps(m,b):
    for p in permutations(range(b)):
        for s in product(range(m),repeat=b):
            move={(i,j):(p[i],(j+s[i])%m) for i,j in product(range(b),range(m))}
            gap=F()
            lengths=[]
            while move:
                start=x=next(iter(move))
                d=0
                while x in move:
                    x=move.pop(x)
                    d+=1
                check(x==start)
                if d>1:
                    gap+=F(d*d-1,24*d)
                    lengths.append(d)
            if lengths:
                if m>=3:
                    check(lengths!=[2])
                yield gap


for m in range(2,8):
    for b in (1,2,3):
        least=min([F(1,8),*gaps(m,b)])
        check(least==F(1,16) if m==2 else least>F(1,16))
        if m==3:
            check(least==F(1,9))


# In the +Z spin state the X,Y covariance is i and the real Gram matrix
# is the identity. A palindromic product loses the phase.
for t,s in ((.3,.6),(1.,1.),(-.8,1.7)):
    m=100000
    u,v=t/sqrt(m),s/sqrt(m)
    rev=(cos(u)*cos(v))**m
    ordered=(cos(u)*cos(v)-1j*sin(u)*sin(v))**m
    near(rev,exp(-(t*t+s*s)/2),2e-5)
    near(ordered,rev*cexp(-1j*t*s),3e-5)

# Both regular graphs have the same single-edge probabilities. Count all
# ways a second assignment can also be supported.
for cycle in (True,False):
    edges={(i,j) for i,j in product(range(4),repeat=2)
           if ((j-i)%4<2 if cycle else i//2==j//2)}
    check(len(edges)==8)
    ambiguity=sum((i,l) in edges and (k,j) in edges
                  for (i,j),(k,l) in product(edges,repeat=2))
    check(ambiguity==(24 if cycle else 32))
    print('two rows, competing assignment probability',F(ambiguity,64))


# Count the three two-cell collision types and the full-product type.
# Inspect a true bin with a uniformly shuffled list of all alternatives.
for b in (2,3,4,9,12):
    for _ in range(20):
        p,q=rng.sample(range(b),b),rng.sample(range(b),b)
        i=rng.randrange(b)
        counts=[0]*4
        for j,k in product(range(b),repeat=2):
            rows=(i,p.index(j),q.index(k))
            if len(set(rows))==1:
                continue
            kind=3 if len(set(rows))==3 else next(
                a for a,v in enumerate(rows) if rows.count(v)==1)
            counts[kind]+=1
        check(counts==[b-1]*3+[(b-1)*(b-2)])
        for K in range(1,b*b+1):
            n,r=divmod(b*b,K)
            chance=F(n*K*(K-1)+r*(r-1),b*b*(b*b-1))
            check(chance<=F(K,b*b))
        for m in (3,10,100):
            total=rng.random()*3
            pairs=[rng.random()*total for _ in range(3)]
            R=min(2*log(b),m*total,*(log(b)+m*(total-x) for x in pairs))
            near(m*total-R,max(0,m*total-2*log(b),*(m*x-log(b) for x in pairs)))


# The six terms in the determinant, listed as endpoint indices starting at 1.
pairings=((12,34,56),(16,23,45),(14,23,56),(16,25,34),(12,36,45),(14,25,36))


def geometry(angles):
    d={10*i+j:2*sin((angles[j-1]-angles[i-1])/2)
       for i,j in combinations(range(1,7),2)}
    weights=[1/prod(d[k] for k in p) for p in pairings]
    w,X=weights[:5],weights[5]
    near(X,1/sum(1/y for y in w))
    # Endpoint formula, including every distance with the same color.
    evenodd=prod(length for k,length in d.items() if sum(divmod(k,10))%2==1)
    same=prod(d.values())/evenodd
    near(sum(w)-X,same/evenodd)
    D,T,*U=[-log(y) for y in w]
    lo=max(max(0,D-y,D-T,D-T+max(0,T-y)) for y in U)
    hi=min(max(0,D-y)+max(0,y-T) for y in U)
    near(lo,D-min(D,T,*U))
    check(hi>=lo-1e-12)
    if min(U)<=max(D,T):
        near(hi,lo)
    # Both expected maxima follow from independent centered Gumbel shifts,
    # with the three intermediate pairings sharing one shift in scheme 2.
    m1,m2=log(sum(w)),log(w[0]+w[1]+max(w[2:]))
    target=log(sum(w)-X)
    p=(target-m2)/(m1-m2)
    check(0<p<1)
    near(p*m1+(1-p)*m2,target)
    return lo,hi,m1,m2,target,p


print('regular hexagon, bounds, maxima, target, fraction of scheme 1',
      geometry([j*pi/3 for j in range(6)]))
for _ in range(500):
    gaps=[rng.uniform(.02,2.) for _ in range(6)]
    geometry([2*pi*sum(gaps[:j])/sum(gaps) for j in range(6)])


# Independent symbolic coordinates for t,a1,a2,a3. Base 10 makes the
# linear combinations below unambiguous because |each coefficient| <= 4.
t=1
a1,a2,a3=10,100,1000
chord=dict.fromkeys([12,23,34,45,56,15,26],0)
chord.update(dict.fromkeys([16,13,24,35,46],t))
chord.update({14:a1,25:a2-t,36:a3})
check([sum(chord[k] for k in p) for p in pairings[:-1]]==[0,t,a1,a2,a3])
for i,j,k,l in combinations(range(1,7),4):
    value=chord[10*i+j]+chord[10*k+l]-chord[10*i+l]-chord[10*j+k]
    check(abs(value) in {t,a1,a2,a3,a1-t,a2-t,a3-t})


# Mixed derivatives without numerical differencing. Each integer mask
# records a subset of five distinct infinitesimal increments. Repeating
# a coordinate sets the monomial to zero.
def mul(x,y):
    ans={}
    for i,u in x.items():
        for j,v in y.items():
            if not i&j:
                ans[i|j]=ans.get(i|j,F())+u*v
    return ans


def mixed_log(x):
    delta={j:v/x[0] for j,v in x.items() if j}
    power={0:F(1)}
    result=F()
    for j in range(1,6):
        power=mul(power,delta)
        result+=(-1)**(j-1)*power.get(31,F())/j
    return result


for B in (1,2,5,10,100,1000,10000):
    weights=list(map(F,[B,B,1,1,1]))
    plus={0:sum(weights)}
    minus={0:sum(1/w for w in weights)}
    for i,w in enumerate(weights):
        plus[1<<i]=w
        minus[1<<i]=-1/w
    # log S_+ + R = log(S_+ S_- - 1) - log S_-.
    inside=mul(plus,minus)
    inside[0]-=1
    density=mixed_log(inside)-mixed_log(minus)
    gumbel=mixed_log(plus)
    check(gumbel==factorial(4)*prod(weights)/sum(weights)**5)
    if B>=100:
        check(density<0)
        print('large score weight, signed and independent densities',
              B,float(density),float(gumbel))
    if B==10000:
        near(float(B*density),-1/54,5e-5)


print(checks,'checks passed')
