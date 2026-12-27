"""Chapter 35. Permuted circles, projected states and replica measurements."""
from fractions import Fraction as F
from collections import Counter
from itertools import permutations, product
from math import pi, factorial, log, exp, comb, sqrt, acosh, cosh
from cmath import exp as phase
tests = 0
def check(b):
    global tests
    assert b
    tests += 1
def near(a,b,tol=1e-11):
    check(abs(a-b)<tol)
for j in range(10):
    near(phase(1j*(2*j+1)*pi),-1)
    near(phase(2j*(2*j+1)*pi),1)
check(6**2//3**2 == 4)
m=3
check(1-F(6,m*(m+1))==F(1,2))
charges={(p,q) for p in range(1,m) for q in range(1,m+1)}
reps={min((p,q),(m-p,m+1-q)) for p,q in charges}
check(reps=={(1,1),(1,2),(1,3)})
check([F(((m+1)*p-m*q)**2-1,4*m*(m+1)) for p,q in sorted(reps)]==[0,F(1,16),F(1,2)])
def equal_fusion(q):
    return list(range(1,1+min(2*q-1,2*(m+1)-2*q-1),2))
check(equal_fusion(3)==[1])
check(equal_fusion(2)==[1,3])
check(1+1+2==4)
check(factorial(2)**2*4**2==64)
H=[F(1),F(1,2)]
check(sum(H)**2==F(9,4))
check(sum(a*b for i,a in enumerate(H) for b in H[i:])==F(7,4))
def cycles(p):
    left=set(range(len(p)))
    while left:
        i=min(left)
        k=0
        while i in left:
            left.remove(i)
            k += 1
            i=p[i]
        yield k
for n in range(1,8):
    classified=Counter(tuple(sorted(cycles(p))) for p in permutations(range(n)))
    check(sum(classified.values())==factorial(n))
    check(sum(k*sum(w) for w,k in classified.items())==n*factorial(n))
    for w in classified:
        check((sum(F(1,i) for i in w)==n)==(len(w)==n))
        # In the dimension sum, sum over all decorations and stabilizers.
        sq=F(factorial(n)**2*4**(n-len(w))*4**len(w))
        check(sq==factorial(n)**2*4**n)
    check(sum(k for w,k in classified.items() if len(w)==n)==1)
    if n==3: check(sorted(classified.values())==[1,2,3])
    for spin in range(-12,13):
        near(sum(phase(2j*pi*a*spin/n) for a in range(n))/n,spin%n==0)
check((2-F(1,2))/24==F(1,16))
check(F(2,3)+(3-F(1,3))/24==F(7,9))
check(comb(2,1)**3==8)
for r in range(1,251):
    check(4**r <= (2*r+1)*comb(2*r,r))
    check(comb(2*r,r) <= 4**r)
near(log(2)/3.68,.18836,5e-6)
check(F(1,16)<F(1,8)<log(2)/3.68)
p=[F(3,4),F(1,4)]
check(sum(a*a for a in p)==F(5,8))
check(sum(a**3 for a in p)==F(7,16))
near(1-2*.05,.90)
near(2*.02,.04)
near(-sum(a*log(a) for a in p),.56234,5e-6)
near(log(16/7)/2,.41334,5e-6)
check(F(1,10)**3/(F(1,10)**3+90*F(1,100)**3)==F(100,109))
def compose(a,b): return tuple(a[x] for x in b)
def inv(a): return tuple(a.index(x) for x in range(len(a)))
def comm(a,b): return compose(compose(a,b),compose(inv(a),inv(b)))
for n,ntorus,ngenus in [(2,4,16),(3,18,486),(4,120,0)]:
    group=list(permutations(range(n)))
    hist=Counter(comm(a,b) for a,b in product(group,repeat=2))
    check(hist[group[0]]==ntorus)
    nr=sum(k*hist[inv(w)] for w,k in hist.items())
    dims={2:[1,1],3:[1,1,2],4:[1,1,2,3,3]}[n]
    check(F(nr,len(group)**2)==len(group)*sum(F(1,d*d) for d in dims))
    if ngenus: check(nr==ngenus)
    if n==2: check(nr/4==4)
    if n==3: check(F(nr,36)==F(27,2)<18)
for i in range(1,200):
    x=i/200
    s=2*acosh(1/sqrt(x))
    r=exp(-s)
    near(4*r/(1+r)**2,x)
    near(cosh(s/2),1/sqrt(x))
near(sum(j*2.**(-j) for j in range(1,130)),2)
# Exhaust a family of biased, perfectly correlated tables.
for m in range(2,45):
    p=[F(i,m*(m+1)//2) for i in range(1,m+1)]
    I=-sum(float(z)*log(z) for z in p)
    u=-log(sum(z**3 for z in p))
    for n in range(2,13):
        f=log(factorial(n))/2
        for a in [.12,.33,.67,.95]:
            keep=[x for x in p if x>=exp(-u+a*f)]
            prob=sum(keep)
            check(float(sum(x*x for x in keep))<=exp(-2*a*f/3)+1e-12)
            check(prob<=3*(I+log(2))/(2*a*f)+1e-12)
            check(sum(x**3 for x in p if x not in keep)<=exp(-2*u+2*a*f)+1e-12)
# Maximal height for general rotation phases. An independent method alternates
# translations and inversions. Track both integer rows throughout.
from math import floor
for u in range(1,6):
    for d in range(1,10):
        for v in range(d):
            for t in (.23,1,1.9):
                tau=(v+1j*u*t)/d
                z=tau
                a,b,h,k=1,0,0,1
                for attempt in range(64):
                    m=floor(z.real+.5)
                    a,b=a-m*h,b-m*k
                    z-=m
                    if abs(z)>=1-1e-12: break
                    z=-1/z
                    a,b,h,k=-h,-k,a,b
                check(a*k-b*h==1)
                near(z,(a*tau+b)/(h*tau+k),2e-11)
                Y=u*d*t/((h*v+k*d)**2+(h*u*t)**2)
                near(z.imag,Y,2e-11)
                check(abs(z.real)<=.5+1e-10)
                check(sqrt(3)/2-1e-10<=Y<=u*d*max(t,1/t)+1e-10)
                # For each remaining h the nearest integer minimizes the
                # absolute real part of the denominator. Allow all nonzero rows.
                best=1
                for m in range(1,floor(1/tau.imag)+1):
                    best=min(best,abs(m*tau-round(m*tau.real))**2)
                near(Y,tau.imag/best,2e-11)
near(-1/((1+1j)/2)+1,1j)

# Test arbitrary noncommuting rank-r projections by conjugating diagonal
# projections with a Fourier matrix. In the eigenbasis of the reference
# every diagonal entry of this projection is r/d.
for d in range(2,16):
    weights=[2*j/(d*(d+1)) for j in range(1,d+1)]
    for r in range(0,d+1):
        proj=[[sum(phase(2j*pi*(i-j)*k/d)/d for k in range(r))
               for j in range(d)] for i in range(d)]
        q=sum(weights[j]*proj[j][j] for j in range(d)).real
        near(q,r/d)
        for i in range(d):
            near(sum(abs(x)**2 for x in proj[i]),proj[i][i])
        check(q**3<=r*r*sum(x**3 for x in weights)+1e-12)
for n in range(4,200):
    check(log(factorial(n))>=n*log(n)/6)
print(tests,'checks passed')
