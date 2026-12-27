"""Independent envelope integral, analytic trace and count tests."""
from math import pi, sin, sqrt, asinh, log, exp, fsum
from cmath import exp as cexp

count = 0
errors = {}


def check(a,b,note,eps=2e-9):
    global count
    if not abs(a-b) <= eps:
        raise AssertionError((a,b,note))
    errors[note] = max(errors.get(note,0),abs(a-b))
    count += 1


def envelope(c,t,n=600):
    a=sqrt(max(0,1-12*t/c))
    h=(1-a)/n
    return 2*c/3*h/3*sum((1 if j in (0,n) else (4 if j%2 else 2))
                           *asinh(sin(pi*(a+h*j)/2)) for j in range(n+1))


for c in [1,12,24,200]:
    for j in range(81):
        t=j*c/(80*12)
        check(0<=envelope(c,t)<=2*pi*t+1e-11,True,'linear envelope')
        if 0<j<80:
            s=sqrt(1-12*t/c)
            h=c/1e6
            check((envelope(c,t+h)-envelope(c,t-h))/(2*h),4*asinh(sin(pi*s/2))/s,
                  'slope',1e-7)
for t in [.5,1.]:
    f=envelope(12,t,10000)
    check(f, envelope(12,t,2000),'quadrature refinement')
    print(f'c=12, t={t}: F={f:.12f}, exp(F)={exp(f):.10f}, linear={exp(2*pi*t):.10f}')

# Finite numerical invariant-function example. Build a truncated q series
# q^-1 E4(q)^3 prod(1-q^n)^(-24), directly from integer coefficients.
N=120
e=[1]+[240*sum(j**3 for j in range(1,n+1) if n%j==0) for n in range(1,N+1)]
coef=[1]+[0]*N
for _ in range(3):
    coef=[sum(coef[k]*e[n-k] for k in range(n+1)) for n in range(N+1)]
for n in range(1,N+1):
    for _ in range(24):
        for j in range(n,N+1):
            coef[j]+=coef[j-n]


def Z(z):
    return sum(g*cexp(-2*pi*z*(d-1)) for d,g in enumerate(coef))


check(coef[0],1,'first term')
check(coef[1],744,'constant')
check(coef[2],196884,'level two')
for z in [.5,.75,1.,1.25,2.,.9+.1j,1.1-.2j]:
    check(Z(z)/Z(1/z),1,'reciprocity')
    check(abs(Z(z))<=Z(z.real).real*(1+1e-12),True,'complex bound')
check(sum((n-1)*coef[n]*exp(-2*pi*(n-1)) for n in range(2,N+1)),exp(2*pi),'balance')
check(all(coef[n+1]>=coef[n] for n in range(1,N)),True,'multiplicity')
B=8
check(sum(coef[:2])<B*exp(envelope(12,1)),True,'threshold count')
check(Z(1).real/exp(2*pi)<=B*(1+2*pi)*(1+exp(2*pi)),True,'trace')
for c in [.5,1.,12.,24.,42.]:
    a=c/12
    for u in [a,2*a,4*a,8*a]:
        y=sqrt(a/u)
        check(2*pi*(y*u+a*max(y,1/y)),4*pi*sqrt(a*u),'optimum')
        for t in [.01,.1,.25,.5,1.,2.,3.]:
            check(t*u+a*max(t,1/t)>=2*sqrt(a*u)-1e-12,True,'global')
check(log(6.761166974781849e21),16*pi,'count exponent')


for t,n in [(.5,10000),(1.,1000000)]:
    a=sqrt(1-t)
    h=(1-a)/n
    lo=8*h*fsum(asinh(sin(pi*(a+j*h)/2)) for j in range(n))
    hi=lo+8*h*(asinh(1)-asinh(sin(pi*a/2)))
    check(lo<=envelope(12,t,10000)<=hi,True,'endpoint bounds')
    if t==1:
        check(round(lo,8),4.66497094,'lower endpoint sum')
        check(round(hi,8),4.66497799,'upper endpoint sum')
        for x in (lo,hi):
            check(round(x,2),4.66,'two decimals')
            check(round(exp(2*pi-x),3),5.044,'ratio')
            check(5.04403 < exp(2*pi-x) < 5.04408,True,'ratio bracket')
    else:
        check(7.435<exp(lo)<exp(hi)<7.439,True,'exponential interval')
        check(8*h*asinh(1)<.00021,True,'coarse bound')
        mid=8*h*fsum(asinh(sin(pi*(a+(j+.5)*h)/2)) for j in range(n))
        check(round(mid,5),2.00644,'midpoint')
        check(round(lo,8),2.00642684,'half lower')
        check(round(hi,8),2.00644452,'half upper')
        simpson=envelope(12,t,10000)
        check(max(abs(simpson-lo),abs(simpson-hi))<9e-6,True,'endpoint check')
for u in (.1,.25,.5,.9,1):
    for y in [.5,.8,1.,1.1,2.]:
        check(u+1<=y*u+max(y,1/y),True,'low branch optimizer')
theta=2*6.62607015e-34/(2*pi*4*1.380649e-23)
check(round(theta*1e12,2),3.82,'self-dual')
check(round(theta*1e12/3,2),1.27,'reciprocal')
check(7*exp(-2*pi*(2-24/12)),7,'zero shift')
check(2*(1+.001),2.002,'ladder')
for n in [10**6,10**7,10**8]:
    lo,hi=0.,.1
    for j in range(90):
        d=(lo+hi)/2
        if exp(2*pi*(1+d))>n*d:
            lo=d
        else:
            hi=d
    check(n*d*exp(-2*pi*d),exp(2*pi),'integer balance')
    check(n*exp(-2*pi*d)*d/exp(2*pi),1,'positive contribution')

# Individual levels and switches of branch in the worked examples.
check(-1/(2j),.5j,'exchanged periods')
check(1/(1+1j),(.5-.5j),'reciprocal')
check(1/(1j),-1j,'zero real part')
check(round(exp(2*pi),2),535.49,'vacuum')
check(5*exp(-2*pi*(1-12/12)),5,'five states')
check(exp(4*pi)>exp(pi),True,'one level fails inversion')
check(24*(2**3-2)/12,12,'first descendant')
check(sum(d<=.5/12 for d in [0,2/16,1]),1,'Ising light count')
check(round(exp(pi),2),23.14,'loose exponential')
check(round(exp(-2*pi*.001),5),.99374,'near weight')
check(round(.001*exp(-2*pi*.001),6),.000994,'near moment')
check(round(exp(-2*pi*1.001),6),.001856,'raised weight')
check(exp(-2*pi*.001)/exp(-2*pi*1.001),exp(2*pi),'weight ratio')
check(round(16*pi,2),50.27,'log exponent')
check(2*pi*(1+2),6*pi,'cold branch')
check(2*pi*(.5*8+2/.5),16*pi,'hot branch')
check(7*(-2*pi)*(2-24/12),0,'zero derivative')
check(1000*exp(2*pi),exp(2*pi*(1+.001))/.001*exp(-2*pi*.001),'toy model')
for charge in (12,24):
    a=charge/12
    dims=[0,1,1.001,2,2.001]
    bins=[[d for d in dims if d<=a and j<=d<j+1] for j in range(int(a)+1)]
    check(bins[-1]==[a],True,'last bin')
    check(sum(map(len,bins)),sum(d<=a for d in dims),'disjoint light bins')
    for y in (1,1.25,2):
        direct=fsum(exp(-2*pi*y*(d-a)) for d in dims)
        reduced=fsum(exp(-2*pi*y*d) for d in dims)
        check(direct/exp(2*pi*y*a),reduced,'extract vacuum')
        check(reduced<=fsum(exp(-2*pi*d) for d in dims),True,'cold comparison')
# Chapter 7.1. Readings from Fig. 9, heights in PDF stream units.
Rgas=6.02214076e23*1.380649e-23
scale=1.602176634e-22/1.380649e-23
X=.90*scale
check(round(X,2),10.44,'neutron conversion')
check(round(.01*scale,2),.12,'exchange error')
prediction=2*Rgas/(3*X)
check(round(prediction,5),.53073,'zero-field prediction')
check(round(prediction/90,5),.00590,'neutron uncertainty')
check(round(1/1.05,2),.95,'heat normalization')
def readbar(p):
    return .50+.05*(p-2850.5)/(3127.5-2850.5)
for lower,upper,mid,bar,delta in [(2993.5,3015.5,.528,.002,.003),
                                  (3004.5,3015.5,.529,.001,.002)]:
    a,b=readbar(lower),readbar(upper)
    check(round((a+b)/2,3),mid,'figure value')
    check(round((b-a)/2,3),bar,'figure bar')
    check(round(prediction-(a+b)/2,3),delta,'heat discrepancy')
    check(abs(prediction-(a+b)/2)<prediction/90,True,'neutron overlap')
check(round(pi/3,4),1.0472,'one-string heat coefficient')
for T,root,logpct,powerpct in [(.1,.1500,.127,.026),(.2,.1692,.182,.106),
                                (.5,.2040,.318,.662),(1.,.2426,.535,2.650)]:
    t=T/10.6
    a,b=1e-8,1
    for step in range(90):
        g=(a+b)/2
        if 1/g+log(g)/2>log(2.866257058/t):
            a=g
        else:
            b=g
    check(round(g,4),root,'running parameter')
    check(round(100*3*g**3/8,3),logpct,'leading logarithmic percentage')
    check(round(100*3**3.5*t*t/(5*pi),3),powerpct,'leading power percentage')

# Ising trace by products, Gaussian sums and the inversion independently.
from math import prod
def spintrace(y):
    q=exp(-2*pi*y)
    last=120 if y>=.1 else 512
    P=[prod(1+u*q**(k-.5) for k in range(1,last+1)) for u in (1,-1)]
    I=prod(1+q**k for k in range(1,last+1))
    return .5*q**(-1/24)*sum(x*x for x in P)+q**(1/12)*I*I

def theta(y):
    ns=range(-80,81)
    t2=fsum(exp(-pi*y*(n+.5)**2) for n in ns)
    t3=fsum(exp(-pi*y*n*n) for n in ns)
    t4=fsum((-1)**n*exp(-pi*y*n*n) for n in ns)
    return t2,t3,t4

for y,expected,toy,toyinv in [(1,1.8963138962,535.492,535.492),
                               (2,2.0390199367,286751.313,23.141),
                               (3,2.4011596441,153552935.395,8.121)]:
    check(round(spintrace(y),10),expected,'Ising direct table',1e-12)
    check(round(spintrace(1/y),10),expected,'Ising reciprocal table',1e-12)
    check(round(exp(2*pi*y),3),toy,'toy trace')
    check(round(exp(2*pi/y),3),toyinv,'toy reciprocal')
for y in [.2,1/3,.5,.8,1.,1.25,2.,3.]:
    a,b,d=theta(y)
    c,e,f=theta(1/y)
    for h,k in [(a,f),(b,e),(d,c)]:
        check(sqrt(y)*h,k,'Gaussian summation')
    check((a+b+d)/(2*(a*b*d/2)**(1/3)),spintrace(y),'Ising sum vs product')
    check(spintrace(y),spintrace(1/y),'Ising inversion')
check(round(theta(1)[0],5),.91358,'half-shift Gaussian')
check(round(spintrace(.1),7),13.7135172,'long ring Ising trace')
check(round(.1*log(spintrace(.1)),7),.2618382,'Ising energy density scale')
check(round(pi/12,7),.2617994,'Ising limiting scale')
check(round(.1*log(spintrace(.1))-pi/12,7),.0000388,'finite size change')
# Use log Z finite differences at fixed L to test both derivatives.
# Units hbar = v = k_B = 1, beta = 1. Richardson accuracy is
# unnecessary for this finite-L check against a limiting expression.
L=48.
h=.0008
def f(beta):
    return log(spintrace(beta/L))
check(abs(-(f(1+h)-f(1-h))/(2*h*L)-pi/12)<3e-7,True,'energy per length')
check(abs((f(1+h)-2*f(1)+f(1-h))/(L*h*h)-pi/6)<8e-7,True,'heat per length')
for c in (12,24,48):
    check(envelope(c,c/24)/c,envelope(12,.5)/12,'fixed light fraction')
for n in range(11):
    s=n/10
    from cmath import asin,sinh
    check((2j/3)*asin(sinh(1j*pi*s/2)),
          -(2/3)*asinh(sin(pi*s/2)),'imaginary potential derivative')
check(2*(.5-12/24),0,'massless nonrotating comparison')
# String with the spatially constant motion removed.
from math import expm1,log1p,cos
def running(x):
    return x/expm1(x) if x else 1.

def wave_heat(x):
    return x*x*exp(-x)/(-expm1(-x))**2 if x else 1.

def simpson(f,end=50.,n=50000):
    dx=end/n
    terms=((2+2*(j%2))*f(j*dx) for j in range(1,n))
    return dx*(f(0.)+fsum(terms)+f(end))/3

def logstring(y):
    return pi*y/6-2*fsum(log1p(-exp(-2*pi*y*n)) for n in range(1,2049))

def stringremainder(s):
    terms=[(2*pi*n,exp(-2*pi*n*s)) for n in range(1,513)]
    first=-2*fsum(r*z/(1-z) for r,z in terms)
    second=2*fsum(r*r*z/(1-z)**2 for r,z in terms)
    return 2*first+s*second

first100=fsum(n**(-2) for n in range(1,101))
check(round(first100,5),1.63498,'partial sum')
check(round(pi*pi/6,5),1.64493,'Basel sum')
check(0<pi*pi/6-first100<.01,True,'tail bracket')
check(simpson(running),pi*pi/6,'Planck integral')
check(simpson(wave_heat),pi*pi/3,'heat integral')
for n in [1,2,10,100]:
    check(simpson(lambda x:x*exp(-n*x),50/n),1/n**2,'one exponential')
    check(simpson(lambda x:running(x)*exp(-n*x),50/n)
          <1/n,True,'geometric remainder')
    sign=1 if n%2==0 else -1
    check(2*simpson(lambda t:t*t*cos(n*t),pi)/pi,
          4*sign/n**2,'square cosine coefficient')
for y in (2.,3.,.5,.25,1.25):
    ratio=exp(logstring(1/y)-logstring(y))
    check(ratio,1/y,'oscillator inversion')
    check(abs(ratio-1)>.01,True,'different from the full trace')
for y,exact in [(.1,.947198),(.01,1.037198),(.5,None),(.8,None),(1.,None)]:
    h=2*pi*y
    stop=int(100/h)+2
    hot=2*y*fsum(wave_heat(h*n) for n in range(1,stop))
    cold=pi/3-y+stringremainder(1/y)
    energy=h*fsum(running(h*n) for n in range(1,stop))
    check(0<pi*pi/6-energy<h,True,'wave energy bracket')
    check(0<pi/3-hot<2*y,True,'wave heat bracket')
    check(hot,cold,'direct vs transformed string heat')
    if exact is not None:
        check(round(hot,6),exact,'hot oscillators')
        check(round(cold,6),exact,'reciprocal trace')
    print('string y, direct heat, reciprocal heat, remainder:',
          y,hot,cold,stringremainder(1/y))
check(round(pi/3,6),1.047198,'infinite length')
print(f'Maximum absolute error {max(errors.values()):.3g} ({max(errors,key=errors.get)}).')
print(f'PASS: {count} scalar checks.')
