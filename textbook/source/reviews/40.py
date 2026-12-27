"""Chapter 40. Independent finite preparations and permutation tests."""
from cmath import exp as cexp
from itertools import permutations, product
from math import (asinh, ceil, comb, exp, factorial, floor, fsum,
                  lgamma, log, pi, prod, sqrt)

checks = 0


def check(condition):
    global checks
    assert condition
    checks += 1


def near(x, y, tol=1e-11):
    check(abs(x-y) < tol*max(1,abs(y)))


def entropy(p):
    return -fsum(x*log(x) for x in p if x)


def div(p, q):
    return fsum(x*log(x/y) for x,y in zip(p,q) if x)


def binary(x):
    return entropy([x,1-x])


def mix(w, states):
    return [fsum(a*b for a,b in zip(w,col)) for col in zip(*states)]


# An independent fair bit is copied on each row. Each copy flips with
# probability q before the second readings are permuted.
def state(perm,q):
    n=len(perm)
    for row in product((0,1),repeat=2*n):
        yield prod(q if row[i]!=row[n+j] else 1-q
                   for i,j in enumerate(perm))/2**n


for n in (2,3,4):
    group=list(permutations(range(n)))
    g=len(group)
    for q in (0.,.1,.17,.31,.5):
        states=[list(state(h,q)) for h in group]
        for p in states:
            near(sum(p),1)
        base=[4**(-n)]*(4**n)
        mean=mix([1/g]*g,states)
        single=log(2)-binary(q)
        loss=n*single-div(mean,base)
        for p in states:
            near(div(p,mean),loss)
        weights=[(i+1)*2/(g*(g+1)) for i in range(g)]
        prior=mix(weights,states)
        chi=fsum(w*div(p,prior) for w,p in zip(weights,states))
        near(chi+div(prior,mean),loss)
        err=1-sum(max(col) for col in zip(*states))/g
        check(-1e-12<=log(g)-loss<=binary(err)+err*log(g-1)+1e-12)
        # All row entropies refer to the same output, before decoding.
        row_total=0.
        for i in range(n):
            rows=[]
            for j in range(n):
                block=[p for h,p in zip(group,states) if h[i]==j]
                rows.append(mix([1/len(block)]*len(block),block))
            row_total+=log(n)-sum(div(p,mean) for p in rows)/n
        check(log(g)-loss<=row_total+1e-12)
        if n==2:
            near(err,.25+q/2)
            matched=(1-q)**2+q*q
            near(loss,matched*(log(2)-binary(q*q/matched))/2)
            if q==.1:
                print('bit pair, one-copy information, loss, error',
                      single,loss,err)
                check(log(g)<n*single and err>.29)

# Reported experimental values under optimized and uniform priors.
for value in (1.630,1.629,.006):
    print('bits, nats',value,value*log(2))

# Average success in Fig. 4 is a uniform input success rate.
for p in (.05,.052,.054):
    lower=log(4)-binary(p)-p*log(3)
    print("four-state error, Fano lower estimate (nats and bits)",
          p,lower,lower/log(2))
    if p==.052:
        check(lower<1.629*log(2))

# Four qubit states (I + (a X+b Z)/sqrt(2))/2.
# The four effects equal half their respective state matrices.
joint=0.
for a,b in product((-1,1),repeat=2):
    p=(1+b/sqrt(2))/2
    off=a/(2*sqrt(2))
    near(p*(1-p)-off**2,0)
    near(.5+a*off,(1+1/sqrt(2))/2)
    near(p if b==1 else 1-p,(1+1/sqrt(2))/2)
    joint+=(p*p+(1-p)**2+2*off**2)/8
near(joint,.5)
check(((1+1/sqrt(2))/2)**2>joint)

# A noiseless five-bit row and two independent false candidates.
error=0
for other in product(range(32),repeat=2):
    tied=1+other.count(0)
    error+=(1-1/tied)/32**2
near(error,95/3072)
check(error<=4*2/32)
for m in (1,2,3,5,8,16):
    p=2.**(-m)
    for k in range(1,20):
        success=fsum(comb(k-1,j)*p**j*(1-p)**(k-1-j)/(1+j)
                     for j in range(k))
        near(success,(1-(1-p)**k)/(p*k))
        check(1-success<=4*(k-1)*p+1e-13)


def compose(s,t):
    return tuple(s[j] for j in t)


def wreath(m,b):
    for h in permutations(range(b)):
        for r in product(range(m),repeat=b):
            yield tuple(h[i]*m+(j+r[i])%m for i in range(b)
                        for j in range(m))


# The unshifted two-level trace has weights 1 and u. Compare fixed
# strings by direct orbit counting to the cycle-trace average.
def cycles(h):
    left=set(range(len(h)))
    while left:
        i=next(iter(left))
        c=[]
        while i in left:
            c.append(i)
            left.remove(i)
            i=h[i]
        yield c


for m,b in ((1,3),(2,2),(3,2),(2,3),(3,3)):
    group=list(wreath(m,b))
    check(len(set(group))==m**b*factorial(b))
    check(len({h[0] for h in group})==m*b)
    u=.5
    cycle_total=fsum(prod(1+u**len(c) for c in cycles(h))
                     for h in group)/len(group)
    reps={min(tuple(x[j] for j in h) for h in group)
          for x in product((0,1),repeat=m*b)}
    near(cycle_total,fsum(u**sum(x) for x in reps))
    print('m, b, order, fixed trace',m,b,len(group),cycle_total)


# Reduce first so the omitted theta tails and product errors are
# below rounding precision in the following finite comparisons.
def seed(t):
    while True:
        t-=round(t.real)
        if abs(t)>=1-1e-14:
            break
        t=-1/t
    w=cexp(pi*1j*t)
    check(abs(w)<.066)
    eta=abs(w)**(1/12)*abs(prod(1-w**(2*k) for k in range(1,16)))
    th2=2*abs(w)**.25*abs(sum(w**(k*(k+1)) for k in range(8)))
    th3=abs(1+2*sum(w**(k*k) for k in range(1,9)))
    th4=abs(1+2*sum((-w)**(k*k) for k in range(1,9)))
    return (th2+th3+th4)/(2*eta)


def cover(s,t,tau,f):
    left=set(range(len(s)))
    total=1.
    while left:
        start=next(iter(left))
        row=[start]
        while s[row[-1]]!=start:
            row.append(s[row[-1]])
        d=len(row)
        left.difference_update(row)
        i=t[start]
        a=1
        while i not in row:
            block=[i]
            for _ in range(d-1):
                block.append(s[block[-1]])
            left.difference_update(block)
            i=t[i]
            a+=1
        r=row.index(i)
        total*=f((a*tau+r)/d)
    return total


def projected(group,tau,f):
    return fsum(cover(s,t,tau,f) for s in group for t in group
                if compose(s,t)==compose(t,s))/len(group)


near(seed(1j),2**.25+2**(-.5))
beta=4*asinh(1)
check(seed(1j*beta/(2*pi))*exp(-beta/24)>1.64)
check(1+exp(-beta/8)>1.64)
check(log(seed(1j))-2*(1-1/9)/(3*pi)<.46)
near(10**4*(1-.06),9400)
cat=sum((-1)**k/(2*k+1)**2 for k in range(100000))
check(log(seed(1j))-2*cat/(3*pi)<.46<log(1.64))
for m,b in ((2,2),(3,2),(2,3)):
    group=list(wreath(m,b))
    inner=list(wreath(m,1))
    outer=list(permutations(range(b)))
    for tau in (1j,.23+.77j):
        direct=projected(group,tau,seed)
        staged=projected(outer,tau,lambda z: projected(inner,z,seed))
        near(staged,direct)
        near(projected(group,-1/tau,seed),direct)
        near(projected(group,tau+1,seed),direct)

# The test rate in this arithmetic check is illustrative.
rate=.4
for b in (10,100,10**4,10**8,10**16):
    m=ceil(log(b)/rate)
    n=b*m
    value=(b*log(m)+lgamma(b+1))/n
    print('b, m, normalized log order',b,m,value)
    check(0<=rate-log(b)/m<rate/m)
    check(abs(value-rate)<(log(m)+1+rate)/m)
for n in (10**3,10**5,10**9,10**15):
    m=ceil(log(n)/rate)
    b,left=divmod(n,m)
    check(0<=left<m and b>0)
    check(log(b)/m<=rate)
print(checks,'checks passed')
