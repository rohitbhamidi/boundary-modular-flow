"""Chapter 9C. All runs use seconds and cycles per second."""
from cmath import exp as phase
from math import pi, sin, cos, exp, sqrt, fsum, erf, ceil

checks=0

def check(got,want,tolerance=2e-12):
    global checks
    if abs(got-want)>tolerance:
        raise AssertionError((got,want,tolerance))
    checks+=1

def require(condition):
    check(bool(condition),True,0)

def midpoint(f,a,b,n):
    d=(b-a)/n
    return d*fsum(f(a+(j+.5)*d) for j in range(n))

def pulse(x):
    return sin(pi*x)/(pi*x) if x else 1.

def kernel(x,e):
    return exp(-pi*(x/e)**2)/e

# Pulse amplitudes by direct integration of both phase components.
for x,want in [(0,1),(.5,.636620),(1,0),(1.5,-.212207)]:
    real=midpoint(lambda t:cos(2*pi*t*x),-.5,.5,32768)
    imag=midpoint(lambda t:-sin(2*pi*t*x),-.5,.5,32768)
    check(pulse(x),want,5e-7)
    check(real+1j*imag,pulse(x),1e-9)
    check(pulse(-x),pulse(x))
    print('frequency, direct amplitude, difference',x,real,real-pulse(x))

for j in range(1,33):
    lower=1/(2*sqrt(2)*pi*(j+1))
    middle=midpoint(lambda x:abs(pulse(x)),j+.25,j+.75,512)
    require(middle>=lower)
    for z in (.25,.5,.75):
        x=j+z
        require(abs(pulse(x))**2<=1/(pi*x)**2+1e-14)

# The Gaussian pair and the damped pulse at a discontinuity.
for e in (1.,.5,.25):
    check(midpoint(lambda x:kernel(x,e),-8*e,8*e,4096),1)
    check(midpoint(lambda x:exp(-pi*(e*x)**2),-8/e,8/e,4096),1/e)
    for k in (0,.2,.5,1.,2.):
        f=lambda x:exp(-pi*(e*x)**2)*cos(2*pi*k*x)
        check(midpoint(f,-8/e,8/e,8192),kernel(k,e))
    edge=midpoint(lambda t:kernel(.5-t,e),-.5,.5,65536)
    check(edge,.5*erf(sqrt(pi)/e),1e-10)
    check(edge,.49391 if e==1 else .50000,5e-6)
    edge2=midpoint(lambda x:cos(pi*x)*exp(-pi*(e*x)**2)*pulse(x),
                   -8/e,8/e,16384)
    check(edge2,edge,1e-10)
    # Integral of the damped squared pulse in frequency space.
    damp=midpoint(lambda x:exp(-pi*(e*x)**2)*pulse(x)**2,-8/e,8/e,16384)
    # Two unit gates displaced by h overlap for 1-h seconds, 0<h<1.
    paired=2*midpoint(lambda h:(1-h)*kernel(h,e),0,1,65536)
    check(damp,paired,2e-10)
    print('width, edge, frequency minus time',e,edge,damp-paired)

# A midpoint calculation and its absolute integration error estimate.
def retained(K,n):
    return midpoint(lambda x:pulse(x)**2,-K,K,n)

N=2**20
for K,answer,missing,err in [(1,.90282333,.09717667,.000003),
                              (4,.97474845,.02525155,.00004794)]:
    q=retained(K,N)
    q_half=retained(K,N//2)
    error=pi*K*K/N
    check(q,answer,5e-9)
    check(1-q,missing,5e-9)
    check(error,err,5e-9)
    require(error<=err)
    require(abs(q-q_half)<=3*error)
    require(1-q+error<=2/(pi*pi*K))
    check(100*(1-q),9.72 if K==1 else 2.53,.005)
    print('cutoff, retained, omitted, midpoint bound',K,q,1-q,error)
    if K==1:
        check(25*(1-q),2.42942,5e-6)
        require(25*error<.000075)
    else:
        check(sqrt(2/(pi*pi*K)),.22508,5e-6)

# Vector integration, coordinate rotation and norm preservation.
for j in range(-32,33):
    x=j/8
    a,b=3*pulse(x),4*pulse(x)
    u,v=(3*a+4*b)/5,(-4*a+3*b)/5
    check(u,5*pulse(x))
    check(v,0.)
    check(u**2+v**2,a*a+b*b)
    for K in (1,4):
        keep=int(abs(x)<=K)
        check((keep*keep)*u,keep*u)
        check((1-keep)*v*keep*u,0.)
    if x==.5:
        check(a*a+b*b,100/pi**2)
check(3**2+4**2,25)

# Translation sign, interval overlap, generator and divergent norm quotients.
for s in (1/8,1/16,-1/8,-1/16):
    width=1-max(0,1-abs(s))
    check(2*width/s**2,16 if abs(s)==.125 else 32)
    if abs(s)==.125:
        check(2*width,.25)
        check(sqrt(2*width),.5)
    for j in range(-8,9):
        x=j/4
        shifted=midpoint(lambda t:cos(2*pi*x*t),-.5-s,.5-s,32768)
        shifted-=1j*midpoint(lambda t:sin(2*pi*x*t),-.5-s,.5-s,32768)
        check(shifted,phase(2j*pi*s*x)*pulse(x),2e-9)
        require(abs(phase(2j*pi*s*x)-1)<=abs(2*pi*s*x)+1e-13)
for j in range(8):
    check(midpoint(lambda x:(2*pi*x*pulse(x))**2,j,j+1,2048),2)

print("PASS",checks,"scalar comparisons and inequalities")
