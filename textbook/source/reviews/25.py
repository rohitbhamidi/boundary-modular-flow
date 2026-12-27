"""Chapter 25. All times in units with beta = 2 pi and speed one."""
from math import (acos, acosh, asin, asinh, atan, cos, cosh, erf, exp,
                  expm1, fsum, isclose, log, pi, sin, sinh, sqrt, tanh)

def check(x, y, tol=1e-10):
    assert isclose(x, y, abs_tol=tol, rel_tol=tol), (x, y)

def simpson(fun, a, b, n=4096):
    h = (b-a)/n
    return (h/3)*(fun(a)+fun(b)+fsum(
        (4 if j%2 else 2)*fun(a+j*h) for j in range(1,n)))

def normal(m, s):
    z = m/s
    return s*exp(-z*z/2)/sqrt(2*pi) + m*(1+erf(z/sqrt(2)))/2

def measures(x, c=8, g=1):
    m = c/6*log(x/(1-x))-2*log(g)
    v = -c/3*(log(x)/(1-x)+log(1-x)/x)
    return m,sqrt(v)

# Chords and one-ray stress modes, including the low-mode cancellation.
for x in (1/4, 1/2, 3/4):
    m, s = measures(x)
    t = asin(sqrt(x))
    angles = [-t,t,pi-t,pi+t]
    jumps = [(-1)**(j+1)/(sin(t)*cos(t)) for j in range(4)]
    def mode(j):
        return sum(a*cos(j*b) for a,b in zip(jumps,angles))**2 + sum(
            a*sin(j*b) for a,b in zip(jumps,angles))**2
    check(mode(0)+mode(1),0)
    N = 5000
    part = 8/12*fsum(mode(j)/(j*(j*j-1)) for j in range(2,N+1))
    tail = 8/12*sum(map(abs,jumps))**2/(2*N*(N+1))
    assert part <= s*s <= part+tail
    check(normal(m,s)-normal(-m,s),m)
    check(normal(m,s),simpson(
        lambda z:(m+s*z)*exp(-z*z/2)/sqrt(2*pi),-m/s,12),1e-9)
    print("x, mean, variance, sigma, positive part",x,m,s*s,s,normal(m,s))
check((3-1)**2/(3+1)**2,1/4)
check(2*acosh(1/sqrt(.75)),log(3))
check(measures(.25)[0],-4*log(3)/3)
# Hartman et al., Fig. 2c, Eq. (3).
print("change and uncertainty in kB",1.02*log(2),.03*log(2))
check((1.02-1)/.03,2/3)
gold = (1+sqrt(5))/2
den = sqrt(1+gold**2)
g2 = (1+gold)/den
check(gold**2,1+gold)
check(g2**2+((gold-1)/den)**2,2)
print("two-sector g squared, lost component",g2,gold/den)
def rate(z, gamma):
    contact = (2*asinh(exp(-gamma))/pi)**2
    if z >= contact:
        return 4*gamma/pi+2*sqrt(z)
    a = sqrt(max(0,-z))
    b = sqrt(max(0,z))
    first = simpson(lambda t:asinh(exp(gamma)*sin(pi*t/2)),a,1)
    second = simpson(lambda t:asin(exp(gamma)*sinh(pi*t/2)),0,b)
    return 4*(first+second)/pi
for gam in (0, .5, -.5):
    delta = 4*gam/pi
    Y = (delta+sqrt(delta**2+4))/2
    contact = (2*asinh(exp(-gam))/pi)**2
    print("gamma, contact, end",gam,contact,Y**-2)
    assert 0 < contact < Y**-2
    for z in (-1,-.9,0,.03,.08,contact,Y**-2):
        assert rate(z,gam) <= Y*(1+z)+1e-10
        assert abs(rate(z,gam)-rate(z,0)) <= abs(delta)+1e-10
check(24*1/24-1,0)
check(24*2/24-1,1)
check(1/4-1,-3/4)
print("R(0), B", rate(0,0), pi*rate(0,0)/12)
# Log theta quotient and derivative from a Gaussian sum.
def theta(y):
    return fsum(exp(-pi*y*m*m/4) for m in range(-40,41))
def f(y):
    return log(theta(y))+pi*y/12-fsum(
        log(1-exp(-2*pi*y*j)) for j in range(1,41))
def fp(y):
    return pi/12 - fsum(2*pi*j/expm1(2*pi*y*j) for j in range(1,31)) - (
        pi/4*fsum(m*m*exp(-pi*y*m*m/4) for m in range(-40,41))/theta(y))
check(fp(1),-.25+4*pi*fsum(m*m*exp(-4*pi*m*m)
    for m in range(-9,10))/theta(16))
lo,hi=1,3
for _ in range(55):
    mid=(lo+hi)/2
    if fp(mid)>0:
        hi=mid
    else:
        lo=mid
print("f'(1), minimizer, f(min)",fp(1),mid,f(mid))
assert fp(1)<0 and f(1)<2
assert pi*rate(0,0)/12 > f(mid)/1000
y=1.1
z=-.012*fp(y)/pi
assert 0<z<(2*asinh(1)/pi)**2
assert rate(z,0)<rate(0,0)+y*z
print("test y, D, margin",y,z,rate(0,0)+y*z-rate(z,0))
check(3*(240+8),744)
check(24*42+8,1016)
check((1016-1)/24,1015/24)
# Recover x from four clocks and check the crossover and gap subtraction.
L=asinh(2)
q=tanh(L/2)
tp=acosh(2)
print("q, L, crossing",q,L,tp)
for t in (0,tp,acosh(4),-tp):
    a,b,c,d=-1/q,tanh(t-L/2),tanh(t+L/2),1/q
    x=(b-a)*(d-c)/((c-a)*(d-b))
    check(x,cosh(t)**2/(cosh(t)**2+sinh(L)**2))
    m,s=measures(x)
    check(m,8/3*log(cosh(t)/2))
    print("clock, x, m, predicted deficit",t,x,m,normal(-abs(m),s))
for eps in (.1,.01,.001):
    r1,r2=tanh((L-eps/2)/2),tanh((L+eps/2)/2)
    check(((r2-r1)/(r2+r1))**2,sinh(eps/2)**2/sinh(L)**2)
check(measures(.5)[1]/sqrt(2*pi),sqrt(16*log(2)/(3*pi)))
check(measures(.5,8,sqrt(2))[0],-log(2))
check(8/3*log(2),-measures(.2)[0])
check(asinh(1),log(1+sqrt(2)))
check(8/3*log(2),measures(.8)[0])
