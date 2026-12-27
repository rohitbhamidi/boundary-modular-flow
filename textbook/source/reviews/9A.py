"""Integration and Hilbert spaces. Run with Python 3 and its standard library."""
from fractions import Fraction as Q
from math import fsum, log, sqrt
from itertools import combinations
from random import Random

checks=0


def check(got,want,tol=2e-12):
    global checks
    if abs(got-want)>tol*max(1,abs(want)):
        raise AssertionError((got,want))
    checks+=1


def require(test):
    global checks
    if not test:
        raise AssertionError("bound failed")
    checks+=1


def inner(x,y):
    return sum(a.conjugate()*b for a,b in zip(x,y))


def length(x):
    return sqrt(inner(x,x).real)


def sub(x,y):
    return [a-b for a,b in zip(x,y)]


def scale(a,x):
    return [a*b for b in x]


# Test the probabilities against the amplitudes and the mean against records.
L=log(2)
for n in [1,2,3,4,8,32,128]:
    k=range(1,n+1)
    check(fsum(2.**(-j) for j in k),1-2.**(-n))
    for p in [0.5,1,1.25,1.5,2,10]:
        u=[j**(-p) for j in k]
        z=length(u)**2
        x=scale(1/sqrt(z),u)
        b=[L*j*a for j,a in enumerate(x,1)]
        check(length(x),1)
        check(inner(x,b),L*fsum(j**(1-2*p) for j in k)/z)
        check(length(b)**2,L**2*fsum(j**(2-2*p) for j in k)/z)
    for q in [.5,1,1.5,2.5]:
        def area(t):
            return log(t) if q==1 else (t**(1-q)-1)/(1-q)
        s=fsum(j**(-q) for j in k)
        require(area(n+1)<=s<=1+area(n))
samples=[1,1,1,1,2]
mean=fsum(-log(2.**(-j)) for j in samples)/len(samples)
check(mean,6*L/5)
check(mean,.831777,5e-7)
check(fsum((L*j)**2 for j in samples)/5,8*L**2/5)
print("Two levels, mean and second moment",mean,8*L**2/5)

# Cumulative bins include the right endpoint. Test a cut at each jump.
atoms={0:Q(3,4),2:Q(1,4)}
def weight(t):
    return sum(p for a,p in atoms.items() if a<=t)
for a,b in combinations([-2,-1,0,1,2,3],2):
    check(weight(b)-weight(a),sum(p for v,p in atoms.items() if a<v<=b),0)
    for cut in range(a,b+1):
        check(weight(b)-weight(a),(weight(cut)-weight(a))+(weight(b)-weight(cut)),0)
check(weight(0)-weight(-1),.75)
check(weight(2)-weight(0),.25)
check(2**-2+2**-3,3/8)
check(1-2**-3,7/8)
check(2**-3,1/8)
check(1-2**-4,15/16)
check(fsum(2.**(-j) for j in range(5,100)),1/16)

# Simple approximations, monotonicity and channel sums.
check(fsum(2.**(-j)*(1 if j<=2 else 4) for j in range(1,120)),7/4)
for value in [Q(0),Q(7,4),Q(11,3),Q(4),Q(111,10)]:
    approx=[]
    for n in range(1,21):
        t=min(value,n)
        y=Q(int(2**n*t),2**n)
        require(0<=t-y<Q(1,2**n))
        approx.append(y)
    require(sorted(approx)==approx)
    if value==Q(7,4):
        require(approx[:3]==[1,value,value])
for n in [1,2,4,8,128]:
    check(n*Q(1,n),1,0)
    check(Q(1,n),1/n)
check(1/4,.25)
check(1/8,.125)
check(3/4-1/2,.25)
check(1-3/4,.25)
for n in [2,5,10,64]:
    # One row per label and one column per one-second bin.
    table=[[Q(1,2**j) if t<j else Q(0) for t in range(n)] for j in range(1,n+1)]
    rows=sum(map(sum,table))
    cols=sum(map(sum,zip(*table)))
    check(rows,cols,0)
    check(rows,sum(Q(j,2**j) for j in range(1,n+1)),0)
    if n==2:
        check(rows,1)
    if n==64:
        check(rows,2)
print("Channel integral, first 64 channels",float(rows),"seconds")

# Amplitudes and distances. The finite loops test the approximations,
# not the existence of the limits.
check(length([3])**2,9)
check(inner([1,0],[1,1j]),1)
check(length([1,1j]),sqrt(2))
check(length([2,1j]),sqrt(5))
require(sqrt(5)<1+sqrt(2))
sq=[Q(1,4**j) for j in range(1,81)]
check(sum(sq[:3]),Q(21,64),0)
check(sum(sq),1/3)
check(sum(sq[3:]),1/192)
check(sqrt(sum(sq[3:])),1/sqrt(192))
check(sum(sq[3:])/sum(sq),1/64)
for m in range(1,15):
    check(fsum(2.**(-j) for j in range(m,100)),2.**(1-m))
for a in [0,1,1j,-1,1+.5j]:
    check(length(sub([1,1j],[a,0]))**2,abs(a-1)**2+1)
check(1/length([1,1j])**2,.5)
check(inner([2,-1j],[1,1j]),1)
check(inner([2,1j],[1,1j]),3)
check(length([2,-1j]),sqrt(5))
for j in range(3):
    e=[int(i==j) for i in range(4)]
    f=[int(i==j+1) for i in range(4)]
    check(length(sub(e,f)),sqrt(2))
    check(inner([.5,.25,.125,.0625],e),2**(-j-1))

rng=Random(91)
for size in [2,4,8,16]:
    def vector():
        return [complex(rng.random(),rng.random()) for _ in range(size)]
    for _ in range(40):
        u,x=vector(),vector()
        a=inner(u,x)/length(u)**2
        p=scale(a,u)
        r=sub(x,p)
        check(inner(u,r),0)
        check(length(r)**2,length(x)**2-abs(inner(u,x))**2/length(u)**2)
        check(length(p)**2+length(r)**2,length(x)**2)
        require(abs(inner(u,x))<=length(x)*length(u)+1e-12)
        require(length(sub(u,x))<=length(x)+length(u)+1e-12)
        check(length(sub(u,x))**2+length(sub(u,scale(-1,x)))**2,2*(length(u)**2+length(x)**2))
        v=vector()
        check(inner(sub(u,x),v),inner(u,v)-inner(x,v))
        require(abs(inner(v,r))<=length(v)*length(r)+1e-12)

# Exercise 1. Sum through a second cutoff and bound the rest independently.
p=Q(5,4)
require(2*p>1 and 2*p-1>1 and 2*p-2<1)
n=10**4
m=10*n
partial=fsum(j**(-1.5) for j in range(n+1,m+1))
z=fsum(j**(-2.5) for j in range(1,m+1))
bound=2*L/sqrt(n)
require(L*(partial+2/sqrt(m))/z<=bound<.01387)
check(bound,.01386294,5e-9)
for eps in (.01387,.01386,.01,.015):
    require((bound<=eps)==(n>=(2*L/eps)**2))
print("Counter tail bound",bound,"nat")
print("PASS",checks,"scalar comparisons and inequalities")
