"""Unbounded operators and spectral theory. Python 3, standard library only."""
from cmath import exp, phase
from math import fsum, log, pi, sin, sqrt, tan

count = 0


def check(x, y, tolerance=3e-12):
    global count
    if not abs(x-y) <= tolerance*max(1, abs(y)):
        raise ArithmeticError((x, y))
    count += 1


def inner(v, w):
    return sum(a.conjugate()*b for a, b in zip(v, w))


def mul(a, v):
    return tuple(sum(x*y for x, y in zip(row, v)) for row in a)


def compare(v, w):
    for x, y in zip(v, w, strict=True):
        check(x, y)


def pair(x, y, sign=1):
    return tuple(a+sign*b for a, b in zip(x, y, strict=True))


def square(x):
    return inner(x, x).real


# The two truncations of the cost counter, with L in nats.
L = log(2)
check(sqrt(8/5)*L, .877, .0005)
for N in [2, 10, 100, 1000]:
    for p in [1.25, 2]:
        t = range(1, N+1)
        z = fsum(n**(-2*p) for n in t)
        x = [n**(-p)/sqrt(z) for n in t]
        check(square(x), 1)
        check(square([sqrt(n*L)*v for n, v in enumerate(x, 1)]),
              L*fsum(n**(1-2*p) for n in t)/z)
        check(square([n*L*v for n, v in enumerate(x, 1)]),
              L**2*fsum(n**(2-2*p) for n in t)/z)
    check(fsum(2**(-n) for n in range(1, N+1)), 1-2**(-N))
p = 1-sum(2**(-n) for n in range(1, 11))
check(p, .0009765625)
check(100*p, .09765625)
check(1-p, .9990234375)
print("Discarded calibration probability", p)

# Two-state detector in the channel basis. Direct inversion of a 2 by 2 matrix.
B = ((.5, -.5), (-.5, .5))
M = (((1+3j)/4, (-1+1j)/4), ((-1+1j)/4, (1+3j)/4))
P = tuple(tuple(v.conjugate() for v in row) for row in M)
psi = (3/sqrt(10), 1/sqrt(10))
plus = (1/sqrt(2), 1/sqrt(2))
minus = (1/sqrt(2), -1/sqrt(2))
check(inner(plus, psi), 2/sqrt(5))
check(inner(minus, psi), 1/sqrt(5))
check(square(mul(B, psi)), 1/5)
compare(mul(P, (3, 1)), ((1-5j)/2, (-1-3j)/2))


def unitary(x):
    return pair(x, mul(P, x), -2j)


for x in [(1, 0), (0, 1), psi, (1+2j, 3-5j)]:
    compare(mul(M, pair(mul(B, x), x, -1j)), x)
    compare(mul(P, pair(mul(B, x), x, 1j)), x)
    compare(mul(B, mul(B, x)), mul(B, x))
    for a in [-3, 0, 2]:
        real_shift = pair(mul(B, x), x, -a)
        for b in [-2, -.1, 1]:
            check(square(pair(real_shift, x, -1j*b)), square(real_shift)+b*b*square(x))
    check(square(unitary(x)), square(x))
    y = unitary(x)
    check(square(pair(x, y))-square(pair(x, y, -1)), 4*inner(x, y).real)
    check(square(pair(x, y, 1j))-square(pair(x, y, -1j)), -4*inner(x, y).imag)
check(square(mul(M, plus)), 1)
check(square(mul(M, minus)), .5)
compare(unitary((3, 1)), (-2-1j, -2+1j))
for l, want in [(-1, 1j), (0, -1), (1, -1j)]:
    check((l-1j)/(l+1j), want)
for l in [-40, -1, -.1, 0, .5, 1, 20]:
    u = (l-1j)/(l+1j)
    check(abs(u), 1)
    check(1j*(1+u)/(1-u), l)
    check(-1/tan((phase(u) % (2*pi))/2), l)

# Integrate the squared vector polynomial on a uniform angular grid.
# Grid length exceeds every nonzero Fourier frequency tested.
for N in [1, 2, 4, 8]:
    vectors = [psi]
    for _ in range(N-1):
        vectors.append(unitary(vectors[-1]))
    density = []
    for j in range(64):
        t = 2*pi*j/64
        v = (0, 0)
        for r, w in enumerate(vectors):
            v = pair(v, w, exp(-1j*r*t))
        density.append(square(v)/N)
    for k in range(-9, 10):
        moment = sum(w*exp(2j*pi*j*k/64) for j, w in enumerate(density))/64
        target = .8*(-1)**k+.2*(-1j)**k
        check(moment, max(0, 1-abs(k)/N)*target)
        check(.25+.25*exp(2j*pi*k)+.5*exp(1j*pi*k), .5+.5*(-1)**k)
        if N == 4 and k in (1, 2):
            check(moment, {1: -.6-.15j, 2: .3}[k])
            print("Fejer N=4, moment", k, moment)
check(inner(psi, unitary(psi)), -.8-.2j)
check(inner(psi, unitary(unitary(psi))), .6)

# Angular frequencies, time in seconds. Exponentiate the detector by a
# truncated matrix power series independently of the two eigenmodes.
x = (1, 0)
term = x
for n in range(1, 41):
    term = tuple(v*1j*pi/(2*n) for v in mul(B, term))
    x = pair(x, term)
compare(x, ((1+1j)/2, (1-1j)/2))
for amplitude in x:
    check(abs(amplitude)**2, .5)
h = .01
estimate = (exp(1j*pi*h)-exp(-1j*pi*h))/(2j*h)
check(estimate, sin(pi*h)/h)
check(estimate, 3.141076, 1.6e-7)
check(pi-estimate, .000517, .5e-6)
print("Short-time estimate and deficit in rad/s", estimate.real, pi-estimate.real)
for l in [0, pi, -pi/2]:
    for sign in [-1, 1]:
        a = -1+sign*1j*l
        R = -1/a
        check((1-sign*1j*l)*R, 1)
        for t in [-.25, .1, .4]:
            moving = (exp(a*sign*t)-1)/a
            check(exp(1j*t*l)*R, exp(sign*t)*(R-moving))
            check(abs((exp(a*abs(t))-1)/a-R), exp(-abs(t))*abs(R))
            check(exp(1j*l*t)*exp(-1j*l*t), 1)
            q = (exp(1j*l*t)-1)/t
            check(max(abs(q)-abs(l), 0), 0)

# Project onto a graph line and compare with length and phase.
z = 1+2j
for gain in [0, 3j, -3j]:
    graph = (1, gain)
    w = inner(graph, (z, 0))/square(graph)
    check(inner(graph, (z-w, -gain*w)), 0)
    c = w/z
    check(c, .1 if gain else 1)
    modulus = sqrt((1/c-1).real)
    check(modulus, abs(gain*z)/abs(z))
    check(modulus**2, (gain.conjugate()*gain).real)
    v = gain/modulus if modulus else 0
    check(v*modulus*z, gain*z)
    check(v.conjugate()*v, 1 if gain else 0)
    check(v*v.conjugate(), 1 if gain else 0)
check(3j*z, -6+3j)
check(abs(3j*z)**2, 45)
check(abs(z)**2, 5)
check(3j*z.conjugate(), 6+3j)
check(1j*(3*z).conjugate(), 6+3j)
print("PASS", count, "scalar comparisons and bounds")
