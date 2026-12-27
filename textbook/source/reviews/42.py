"""Chapter 42. Reproduce finite examples and comparison laws with Python 3."""
from collections import Counter
from cmath import cosh as ccosh, exp as cexp, sinh as csinh
from math import (acos, ceil, comb, cosh, erf, exp, fsum, isclose,
                  lgamma, log, log1p, pi, sin, sinh, sqrt)

def close(x,y,tol=3.e-10):
    assert isclose(x,y,abs_tol=tol,rel_tol=tol),(x,y)

def quad(f,lo,hi,n=512):
    h=(hi-lo)/n
    return (h/3)*(f(lo)+f(hi)+sum((4 if i%2 else 2)*f(lo+i*h)
                                   for i in range(1,n)))

def H(p):
    return -sum(a*log(a) for a in p if a)

def binom(n,p):
    return [comb(n,k)*p**k*(1-p)**(n-k) for k in range(n+1)]

def histogram(b,probs):
    # Entropy of the unordered histogram of b independent symbols.
    # Conditional information lost by removing order is the mean
    # log of the multinomial coefficient of the histogram.
    out=b*H(probs)-lgamma(b+1)
    for p in probs:
        out+=sum(a*lgamma(k+1) for k,a in enumerate(binom(b,p)))
    return out

def necklace(x):
    return min(x[j:]+x[:j] for j in range(len(x)))

for m in range(2,7):
    n=2**m
    names=Counter(necklace(format(j,'0'+str(m)+'b')) for j in range(n))
    for b in range(2,9):
        cyc=histogram(b,[v/n for v in names.values()])
        plain=histogram(b,[1/n]*n)
        # Given the hidden match, each of the b-1 other matches
        # occurs accidentally with probability 1/n.
        U=sum(w*log(n*(k+1)/b) for k,w in enumerate(binom(b-1,1/n)))
        R=max(0.,log(n/b))
        assert (R-4*log(m+1))/(1+2/m)-8<=U<=11+(R+2*log(m+1))/(1-1/m)
        assert b*U-1.e-10<=plain<=b*U+b*log(b)-lgamma(b+1)+1.e-10
        assert plain-b*log(m)-1.e-10<=cyc<=plain+1.e-10
        if m==2 and b==2:
            print('Two pairs of two fair bits. U, plain and cyclic',U,plain,cyc)
            close(U,.75*log(2)+.25*log(4))
            close(plain,13*log(2)/4)
            close(cyc,19*log(2)/8)

def h(u,sd):
    return sd*exp(-u*u/(2*sd*sd))/sqrt(2*pi)+u*(1+erf(u/(sd*sqrt(2))))/2

close(h(.5,1),.6977965574)
close(10*exp(-10*pi)*1.e13,2.2711010683)
p=.73
lo,hi=log(2*(1-p)),log(2*p)
I=(1-p)*lo+p*hi
sd=(hi-lo)*sqrt(p*(1-p))
gamma=sd/sqrt(2*pi)
print('Binary control. I, standard deviation and gamma',I,sd,gamma)
for m in (32,128,512,2048,8192,32768):
    q=[exp(lgamma(m+1)-lgamma(k+1)-lgamma(m-k+1)+
           k*log(p)+(m-k)*log(1-p)) for k in range(m+1)]
    close(fsum(q),1.,2.e-9)
    for z in (-1.,-.4,0,.4,1.):
        R=fsum(w*max(0.,(k-m*p)*(hi-lo)/sqrt(m)+z) for k,w in enumerate(q))
        if z==0:
            print('m, row positive part / root m',m,R)
        if m==32768:
            close(h(z,sd),R,.001)
for u in (j/100 for j in range(-200,201)):
    close(h(u,sd)-h(-u,sd),u)
    for f in (.2,.5,.8):
        for profile in (lambda x:(1-f)*max(x,0.)+f*h(x,sd),
                        lambda x:h(x,f*sd)):
            close(profile(u)-profile(-u),u)
            close(profile(0),f*gamma)
            assert max(u,0.)-1.e-11<=profile(u)<=h(u,sd)+1.e-11
eps=1.e-6
for f in (.2,.5,.8):
    for profile,atom in ((lambda x:(1-f)*max(x,0.)+f*h(x,sd),(1-f)/2),
                         (lambda x:h(x,f*sd),0.)):
        jump=(profile(eps)+profile(-eps)-2*profile(0.))/eps
        close(jump/2,atom,3.e-6)

# Pullbacks of the chiral vacuum kernel on separate intervals.
def a(t):
    return -1/(1+sqrt(2)*exp(t))
def ad(t):
    return sqrt(2)*exp(t)*a(t)**2
def d(t):
    return 1+sqrt(2)*exp(t)
def dd(t):
    return sqrt(2)*exp(t)
for i in range(1,21):
    t=(i-10)/3
    for j in range(1,21):
        s=(j-9.5)/4
        if s!=t:
            for y,dy in ((a,ad),(d,dd)):
                close(sqrt(dy(t)*dy(s))/(y(t)-y(s)),1/(2*sinh((t-s)/2)))
        u,v=(t+s)/2,(t-s)/2
        close(2*sqrt(ad(t)*dd(s))/(d(s)-a(t)),1/(sqrt(2)*cosh(u)+cosh(v)))

# The lower half-plane has its first pole at -2 pi i after the
# coincidence pole is left above the contour. Compare paths above
# and below this pole after removing the leading exponential.
for k in (1.,1.5,2.,3.,4.,5.,6.,7.,8.):
    def contour(v):
        def f(t):
            z=t-1j*v
            return cexp(-z*z/4-1j*k*z-pi*pi+2*pi*k)/csinh(z/2)
        return quad(f,-17,17,8192)/(4j*pi)
    before=contour(1.75*pi)
    after=contour(2.25*pi)
    close(abs(before-after-1),0.,1.e-10)
    v=2.25*pi
    assert abs(after)<=exp(v*v/4-pi*pi-(v-2*pi)*k)/(2*sqrt(pi)*sin(pi/8))
    if k==8:
        assert abs(after)<1.e-6

# Noncommuting matrix control of the relative Tomita estimate.
# X is a unit rank-one map (the action can be non-self-adjoint).
for j in range(1,30):
    t=j*.12
    u=(sin(t),sin(t+pi/2))
    v=(sin(3*t),sin(3*t+pi/2))
    p=(.83,.17)
    q=(.11,.89)
    r=((sin(2*t+pi/2),sin(2*t)),(-sin(2*t),sin(2*t+pi/2)))
    val=abs(sum(p[i]*u[i]*v[i] for i in range(2)))
    right=sum(q[i]*(r[i][0]*u[0]+r[i][1]*u[1])**2 for i in range(2))
    for s in (.02,.25,.5,.74,.78,.93):
        M=sum(p[i]*r[j][i]**2*(p[i]/q[j])**s
              for i in range(2) for j in range(2))
        assert val<=sqrt(M)*right**(s/2)+1.e-11

# Test the contour shift for one fixed v before integrating over v.
theta0=3*pi/4
def theta(v):
    return acos(-cosh(v)/sqrt(2))
v0=.5
d1=(theta(v0)+pi)/2
d2=(theta(v0)+theta0)/2
for v in (.1,.3,.49,.51,.8,1.2):
    for k in (1.,2.):
        def f(u):
            return cexp(-u*u-v*v-2j*k*u)/(ccosh(u)+cosh(v)/sqrt(2))
        shift=d1 if v<=v0 else d2
        raw=quad(f,-9,9,4096)
        rem=quad(lambda x:f(x-1j*shift),-9,9,4096)
        pole=0.
        if v<=v0:
            t=theta(v)
            pole=2*pi*exp(t*t-v*v-2*k*t)/sin(t)
        close(abs(raw-rem-pole),0.,1.e-8)
for k in (8,32,96,384,1536):
    # Divide by the proposed leading exponential before quadrature.
    def normalized(v):
        t=theta(v)
        return exp(t*t-theta0**2-v*v-2*k*(t-theta0))/sin(t)
    ratio=sqrt(k/(2*pi))*quad(normalized,-v0,v0,2048)
    print('frequency, normalized pole',k,ratio)
close(ratio,1,.001)

# A pure target has root fidelity equal to the square root of its
# measured overlap. Use the four-ion column of Monz et al., Table I.
overlap=(.975+.939)/2
close(overlap,.957)
print('Four-ion root fidelity with endpoints',
      [sqrt(overlap+e) for e in (-.003,0.,.003)])
close(quad(lambda t:pi/(1+cosh(2*pi*t)),-8,8,4096),1.)
for b in (16,128,1024,8192,65536,1048576):
    m=ceil(log(b)/I)
    B=b*sqrt(m)
    logg=b*log(m)+lgamma(b+1)
    for i in range(2):
        # Only the logarithm of the smaller probability is required
        # for the rare-event contribution to relative entropy.
        logq= -logg if i==0 else -sqrt(B)
        q=exp(logq)
        p=.35/sqrt(m) if i==0 else 1-q
        gap=-p*logq-H((p,1-p))-(1-p)*log1p(-q)
        F=(sqrt(p)*exp(logq/2)+sqrt((1-p)*(1-q)) if i==0
           else 2*exp(logq/2)*sqrt(1-q))
        assert max(0.,sqrt(gap)-1)**2<=2*(1-F)*logg+1.e-9
        if F>1.e-140:
            assert -2*log(F)<=gap+1.e-9
        if b in (16,65536):
            print('b, erasure, gap/B, F',b,i,gap/B,F)
print('PASS. The row and fidelity tests are finite controls.')
