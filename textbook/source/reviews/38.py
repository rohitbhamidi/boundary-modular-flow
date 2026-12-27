"""Chapter 38. Binary shift tests, thermal estimates and thresholds."""
from fractions import Fraction as Q
from math import isqrt, sqrt, pi, log, exp, gcd, log1p, ceil
from itertools import product
tests=0
def check(ok):
    global tests
    assert ok
    tests+=1

def near(x,y,tol=1.e-11):
    check(abs(x-y)<tol)

# Upper majorants for Ising by the parity products of Chapter 7.
u,r,q=map(Q,["0.6436","0.17158","0.02944"])
a,b=map(Q,["1.4142135","1.4142136"])
check(a*a<2<b*b)
check(b-1<u*u and 3-2*a<r and r*r<q)
t,h=r*q/(1-q),q/(1-q)
check(0<t<Q("0.005205") and 0<h<Q("0.03034"))
B,D=t*t/(1-t),t/(1-t)
e0,e1=B+r*D,D+r*B
R=e0*(2+e0)+e1*(2*r+e1)+u*((1-h)**-2-1)
check(R<Q("0.044571"))
check(1+u+q+Q("0.044571")<Q("1.7183"))
def log_majorant(z):
    return sum(z**i/i for i in range(1,41))+z**41/(41*(1-z))
K=log_majorant(u)+log_majorant(q)+Q("0.044571")/(1-u*q)
check(K<Q("1.10702")<Q("1.108"))
print("Ising upper bounds",float(R),float(1+u+q+R),float(K))

# Outward interval arithmetic for the Monster trace. Every endpoint is rational.
S=10**55
def down(x):
    return Q(x*S//1,S)
def up(x):
    return -down(-x)
def point(x):
    return Q(x),Q(x)
def add(*terms):
    return down(sum(a for a,_ in terms)),up(sum(b for _,b in terms))
def sub(x,y):
    return down(x[0]-y[1]),up(x[1]-y[0])
def mul(x,y):
    check(min(x[0],y[0])>=0)
    return down(x[0]*y[0]),up(x[1]*y[1])
def div(x,y):
    check(x[0]>=0 and y[0]>0)
    return down(x[0]/y[1]),up(x[1]/y[0])
def power(x,k):
    check(x[0]>=0 and k>=0)
    return down(x[0]**k),up(x[1]**k)
def display(x,places,upper=False):
    a=-((-x)*10**places//1) if upper else x*10**places//1
    return f"{a//10**places}.{a%10**places:0{places}d}"
i=isqrt(2*S*S)
check(i*i<2*S*S<(i+1)**2)
qm=sub(point(17),mul(point(12),(Q(i,S),Q(i+1,S))))
check(0<qm[0]<=qm[1]<q)
one=point(1)
def monster_trace(z):
    def term(k):
        zk=power(z,k)
        return div(mul(point(k**3),zk),sub(one,zk))
    lam=add(*(term(k) for k in range(1,25)))
    check(z[1]*Q(26,25)**3<Q(1,2))
    lam=add(lam,(Q(0),2*term(25)[1]))
    e4=add(one,mul(point(240),lam))
    p=one
    for k in range(1,25):
        p=div(p,sub(one,power(z,k)))
    tail=div(power(z,25),sub(one,z))
    p=mul(p,(Q(1),div(one,sub(one,tail))[1]))
    un=sub(mul(power(e4,3),power(p,24)),mul(point(744),z))
    check(un[0]>1)
    return power(un,2)
M=[monster_trace(power(qm,m)) for m in range(1,11)]
partial=add(*(div(sub(z,one),point(m)) for m,z in enumerate(M,1)))
tail=div(mul(sub(M[0],one),power(qm,20)),mul(point(11),sub(one,power(qm,2))))
monster=add(partial,(Q(0),tail[1]))
check(tail[1] < Q("1.1e-25"))
check(Q("4616035.1561473569")<M[0][0]<=M[0][1]<Q("4616035.1561473570"))
check(Q("4616034.33173395305")<partial[0]<=partial[1]<Q("4616034.33173395306"))
check(Q("4616034.3317339530")<monster[0]<=monster[1]<Q("4616034.3317339531"))
for title,pair in [('Z(beta)',M[0]),('K through 10',partial),('K',monster)]:
    print(title,display(pair[0],24),display(pair[1],24,True))
print('tail upper',float(tail[1]))

# Readout comparison. Vary the two reported fidelities separately.
for i,j,y in [('0.971','0.963','0.872292'),
              ('0.969','0.960','0.862960'),
              ('0.973','0.966','0.881672')]:
    f1,f2=Q(i),Q(j)
    shrink=(2*f1-1)*(2*f2-1)
    check(shrink==Q(y))
    # Ideal diagonal pair with nonuniform marginals, independent flips.
    table={(0,0):Q(3,7),(0,1):Q(1,7),(1,0):Q(1,7),(1,1):Q(2,7)}
    def cov(d):
        return d[1,1]-(d[1,0]+d[1,1])*(d[0,1]+d[1,1])
    measured={}
    for a,b in product((0,1),repeat=2):
        measured[a,b]=sum(p*(f1 if x==a else 1-f1)*(f2 if y==b else 1-f2)
                         for (x,y),p in table.items())
    check(cov(measured)==cov(table)*shrink)

def score(x,y):
    n=len(x)
    return [sum(x[i]*y[(i+j)%n] for i in range(n)) for j in range(n)]
check(score((1,1,0,0),(0,1,1,0))==[1,2,1,0])
check(score((1,0,1,0),(0,1,0,1))==[0,2,0,2])

# Enumerate the entire binary shift experiment, including tie decisions,
# on fixed lists of length at most five. The law gives the four paired
# outcomes weights 3,1,1,3 out of eight.
def entropy(weights):
    return -sum(p*log(p) for p in weights if p)
for n in range(2,6):
    word=list(product((0,1),repeat=n))
    err=uncertainty=lost=0.
    expected=[[0.]*n for k in range(n)]
    for x,y in product(word,repeat=2):
        scores=score(x,y)
        chosen=scores.index(max(scores))
        laws=[3**sum(x[i]==y[(i+k)%n] for i in range(n))/8**n for k in range(n)]
        prior=sum(laws)/n
        err+=prior-laws[chosen]/n
        posterior=[p/(n*prior) for p in laws]
        uncertainty+=prior*entropy(posterior)
        for k,p in enumerate(laws):
            lost+=p*log(p/prior)/n
            for j in range(n):
                expected[k][j]+=p*scores[j]/n
    for k,j in product(range(n),repeat=2):
        near(expected[k][j],3/8 if j==k else 1/4)
    near(log(n)-lost,uncertainty)
    check(uncertainty<=entropy([err,1-err])+err*log(n-1)+1e-12)
    check(err<=n*exp(-n*(1/8)**2/8))
    if n==4:
        print("Four sheets with pair weights (3,1,1,3)/8. Error and loss",err,lost)

# Heat on a three-level seed. Count cyclic orbit representatives directly,
# compare to the fixed-point trace, and check the symmetric occupations.
for n in range(1,8):
    for w in (0.124,0.442,0.79):
        reps={min(a[k:]+a[:k] for k in range(n))
              for a in product(range(3),repeat=n)}
        trace=sum(w**(n-a.count(0)) for a in reps)
        fixed=sum((1+2*w**(n//gcd(n,j)))**gcd(n,j) for j in range(n))/n
        near(trace,fixed,1e-9)
        symmetric={tuple(sorted(a)) for a in reps}
        symheat=sum(w**(n-a.count(0)) for a in symmetric)
        near(symheat,sum((m+1)*w**m for m in range(n+1)))
        check(symheat<(1-w)**-2)
        if n==2:near(symheat,1+2*w+3*w*w)

# Jordan support and centering for a diagonal law. Recompute the
# logarithmic gain on the subsets of 4x4 outcomes selected by different
# likelihood thresholds. Include ties at the thresholds.
for u in (0.2,0.5,0.9):
    n=4
    prob=[(1-u)/16+u*(a==b)/4 for a,b in product(range(n),repeat=2)]
    check(abs(sum(prob)-1)<1e-12)
    for ratio in (0.25,0.75,1.,1+3*u,2.,4.):
        p=[float(v>ratio/n**2) for v in prob]
        reward=sum(max(v-ratio/n**2,0) for v in prob)
        near(reward,sum(v*b for v,b in zip(prob,p))-ratio*sum(p)/n**2)
        q=[b-sum(p)/n**2 for b in p]
        near(sum(q),0)
        check(sum(b*b for b in q)<=sum(p)+1e-10)
        for t in (0.2,2.,20.):
            h=[log1p(t*b*b) for b in q]
            gain=sum(v*y for v,y in zip(prob,h))-log(sum(exp(y) for y in h)/n**2)
            check(gain<=2*log(n)-entropy(prob)+1e-12)
for k in range(-50,51):
    x=k/10
    for r in (0.02,.41,1.,3.,7.):
        near(x*x/(x*x+r)-(2*x-x*x-r),(x*x+r-x)**2/(x*x+r))
for n in (2,4,7,21,100,1000):
    for d in [-8,0,1,n/4,n/2,n,2*n,5*n]:
        count=sum(d>=j+5*log(n+1) for j in range(1,n+1))
        check(count>=max(d,0)-max(d-n,0)-5*log(n+1)-1)
        check(max(d-n,0)<=d*d/(4*n))
    for a in (.5,1.):
        lhs=sum(exp(a*(1.108-j-3*log(n+1))/2) for j in range(1,n+1))
        rhs=exp(a*1.108/2)/((n+1)**(1.5*a)*(exp(a/2)-1))
        check(lhs<=rhs+1e-13)
# Rational check of the short-length cutoff margin.
u=Q("0.4142135")
check(2*sum(u**(2*i+1)/(2*i+1) for i in range(5))>Q("0.88136"))
y=Q("0.5608")
check(2*Q("0.88136")*7/22>y)
check(Q("1.56")*22*(1/y-y)/84<Q("0.4995")<Q("0.5"))
s=2*log(1+sqrt(2))
delta=pi*(pi/s-s/pi)/12
print("Growth exponent and its multiple at 1.56",delta,1.56*delta)
near(exp(-s/8)/exp(-s/4),(1+sqrt(2))**.25)
for t in (.001,.3,.8,1.2):
    moments=[]
    for constrained in (False,True):
        triples=[a for a in product((-1,1),repeat=3)
                 if not constrained or a[0]*a[1]*a[2]==1]
        words=[tuple(a*b for a,b in zip(x,y)) for x,y in product(triples,repeat=2)]
        for i,j in product(range(3),repeat=2):
            near(sum(x[i]*x[j] for x in words)/len(words),int(i==j))
        moments.append(sum(exp(t*sum(x)) for x in words)/len(words))
    near(moments[1]-moments[0],((exp(t)-exp(-t))/2)**3)
print(tests,'checks passed')
