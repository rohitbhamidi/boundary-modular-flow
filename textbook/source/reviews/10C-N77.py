"""Chapter 10C. Supplement on temperature, current correlations and clocks."""
from cmath import exp, sin as csin, sinh as csinh
from math import pi, cos, sin, sinh, cosh, atan, log, fsum
from random import Random

total = 0


def check(value, target, tol=3e-12):
    global total
    error = abs(value - target) / max(1, abs(target))
    assert error <= tol, (value, target, error)
    total += 1


# Laboratory seconds and the ratio for the two levels.
h_planck = 6.62607015e-34
kb = 1.380649e-23
hbar = h_planck / (2*pi)
check(round(hbar/kb * 1e12, 5), 7.63823)
check(round(hbar/kb * 1e12, 2), 7.64)
check(round(hbar/kb/300 * 1e15, 4), 25.4608)
check(round(hbar/kb/300 * 1e15, 1), 25.5)
check(round(log(4), 3), 1.386)
for temp in (1, 300):
    beta = 1/(kb*temp)
    # Nonzero common offset to test the normalization.
    energy = [2/beta, (2+log(4))/beta]
    weights = [exp(-beta*en).real for en in energy]
    p = [w/sum(weights) for w in weights]
    check(p[0], .8)
    check(p[1], .2)
    for j in range(2):
        for k in range(2):
            def lab(tau):
                return exp(1j*(energy[j]-energy[k])*tau/hbar)

            def sigma(t):
                return (p[j]/p[k])**(1j*t)

            # a=e_jk, b=e_kj. The ordered product ba selects state k.
            for t in (-2, -.6, 0, .21, 1):
                check(sigma(t), lab(-hbar*beta*t))
                check(p[k]*sigma(-t-1j), p[j]*sigma(-t))
                check(p[k]*lab((t+1j)*hbar*beta), p[j]*lab(t*hbar*beta))
            if (j,k) == (0,1):
                check(p[k]*lab(1j*hbar*beta), 4/5)
                check(p[k]*lab(-1j*hbar*beta), 1/20)

# Damped positive frequencies. A finite sum at two different regulators.
for theta in (0, .2, 1.1, -.7, pi):
    for eps in (.05, .2):
        z = theta-1j*eps
        direct = sum(n*exp(-1j*n*z) for n in range(1, 1201))
        check(direct, -1/(4*csin(z/2)**2))

# Arc starting at zero, of angular length 2h.
def mark(angle, h):
    numerator = sin(angle/2)
    denominator = sin(h-angle/2)
    return (log(numerator/denominator), (cos(angle-h)-cos(h))/sin(h))


def ordered(z):
    return -1/(4*csinh(z/2)**2)


gen = Random(7710)
for _ in range(2000):
    h = gen.uniform(.25, 3)
    a = h*gen.uniform(.12, .96)
    b = h*gen.uniform(1.04, 1.88)
    ya, fa = mark(a, h)
    yb, fb = mark(b, h)
    check(-fa*fb/(4*sin((a-b)/2)**2), ordered(ya-yb))
    check(ordered(ya-yb+.03j-2j*pi), ordered(yb-ya-.03j))
x, y = pi/2, 2*atan(.5)
check(mark(x, pi/2)[0], 0)
check(mark(y, pi/2)[0], -log(2))
check(mark(x, pi/2)[1], 1)
check(mark(y, pi/2)[1], .8)
check(sin((x-y)/2)**2, .1)
check(sinh(log(2)/2)**2, 1/8)
check(ordered(log(2)), -2)
check(ordered(log(2)-1j*pi), 2/9)
s = log(2)/(3*pi)
check(csinh((log(2)-3*pi*(s+2j/3))/2), 0)
for eps in (.1, .01, .001):
    check(-eps+2*pi*(eps/(2*pi)), 0)

# Ring limit, boost and proper time. The radius d is in meters.
v = 299792458
d = .001
for s in [-.1, 0, .1]:
    boost = 2*pi*s
    u = d*exp(boost).real
    w = -d*exp(-boost).real
    x = (u-w)/2
    ct = (u+w)/2
    check(x/d, cosh(boost))
    check(ct/d, sinh(boost))
    check((x*x-ct*ct)/d**2, 1)
    check((2*pi*x)**2/d**2-(2*pi*ct)**2/d**2, (2*pi)**2)
    for h in [.45, pi/2, 2.5]:
        previous = float("inf")
        for L in (1., 10., 100., 1000.):
            def coord(r):
                return sin(pi*r/L)/sin(h-pi*r/L)
            errors = [abs(coord(r)/coord(d)-r/d) for r in (u,-w)]
            f = 2*sin(pi*d/L)*sin(h-pi*d/L)/sin(h)
            errors.append(abs(L*f/d-2*pi))
            assert max(errors) < previous
            previous = max(errors)
            check(max(errors), 0, .1/L)
temperature = hbar*v/(2*pi*d*kb)
check(round(temperature, 3), .364)
check(temperature, hbar*(v*v/d)/(2*pi*kb*v))
check(2*pi*d/v*kb*temperature/hbar, 1)
print("10C supplement PASS", total, "comparisons")
