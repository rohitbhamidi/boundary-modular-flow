"""Counting states and testing the strip potential, Chapter 18."""
from math import (pi, sin, cos, asinh, acosh, cosh, sinh, exp, sqrt, log,
                  atan, tan, fsum)
from cmath import cosh as ch, sinh as sh, asin, tanh as th
from itertools import product
from collections import Counter

checks = 0


def check(ok):
    global checks
    assert ok
    checks += 1


def close(a, b, error=1e-10):
    check(abs(a-b) < error)


# A symmetric Gauss rule on each subinterval. Keep real and imaginary
# parts together when integrating an analytic function along a segment.
nodes = ((.09501250983763744, .1894506104550685),
         (.2816035507792589, .1826034150449236),
         (.4580167776572274, .1691565193950025),
         (.6178762444026438, .1495959888165767),
         (.7554044083550030, .1246289712555339),
         (.8656312023878318, .0951585116824928),
         (.9445750230732326, .0622535239386479),
         (.9894009349916499, .0271524594117541))


def integrate(f, lo, hi, pieces=1):
    h = (hi-lo)/(2*pieces)
    return h*sum(w*(f(lo+(2*i+1-u)*h)+f(lo+(2*i+1+u)*h))
                 for i in range(pieces) for u, w in nodes)


contact = asinh(1)/pi
start = 2*integrate(lambda t: asinh(sin(pi*t/2)), 0, 1)/3


def potential(b):
    # The line to a point outside the cuts stays in the domain.
    if b.imag == 0 and abs(b.real) >= contact:
        return 2*pi*abs(b.real)/3
    return start + (4*b*integrate(lambda t: asin(sh(pi*b*t)),
                                  0, 1, 64)/3).real


def mu(s):
    return 4/(3*pi)*acosh(max(1, sinh(pi*s)))


def factor(b, s):
    z, u = ch(pi*b), ch(pi*s)
    return (z-u)/(z+u)


def kernel(b, s):
    return th(pi*(b-s)/2)*th(pi*(b+s)/2)


def green(b):
    # Substitute distance = length*t^4 at an integrable singularity.
    # Evaluate b-s before rounding s, to keep the log finite.
    x = abs(b.real)
    y = b.imag
    def piece(a, length):
        def f(t):
            step = length*t**4
            s = a+step
            m = mu(s)
            h = abs(th(pi*((x-a)-step+1j*y)/2)
                    * th(pi*(x+s+1j*y)/2))
            return -4*length*t**3*m*log(h)
        return integrate(f, 0, 1, 180)
    if x <= contact:
        return piece(contact, 14)
    return piece(x, 14)-piece(x, contact-x)


def mass(a, b):
    # A square substitution regularizes the first cell.
    return integrate(lambda v: 2*v*mu(a+v*v), 0, sqrt(b-a), 2)


def cells(c, right):
    a = contact
    while a < right:
        lo, hi = a, a+1
        for _ in range(45):
            m = (lo+hi)/2
            if c*mass(a, m) < 2:
                lo = m
            else:
                hi = m
        b = (lo+hi)/2
        yield (a+b)/2, b-a
        a = b


def log_product(b, grid):
    return fsum(log(abs(kernel(b, s+sign*1j*h/16)))
                for s, h in grid for sign in (-1, 1))


# Count dimensions in eighths. A constant term is a vacuum choice.
counts = Counter(sum(t) for t in product((0, 1, 8), repeat=3))
check([counts[k] for k in range(9)] == [1, 3, 3, 1, 0, 0, 0, 0, 3])
check([10*k/8 for k in range(1, 9) if counts[k]] == [1.25, 2.5, 3.75, 10])
check(3*.5/12 == 1/8)
check(10/8 == 1.25 and 90/8 == 11.25)
check(sum(counts[k] for k in range(1, 9)) == 10)
check(sum(counts[k] for k in range(8)) == 8)
check(counts[0]+counts[1] == 4)

# Fit to the zero-to-one charge transition, Hartman et al., Fig. 2c.
for alpha, multiplicity in [(1.02, 2.028), (.99, 1.986), (1.05, 2.071)]:
    check(round(2**alpha, 3) == multiplicity)
check(2**(1.02-.03) < 2 < 2**(1.02+.03))
for g in range(1, 12):
    entropy = -sum(log(1/g)/g for _ in range(g))
    close(2**(entropy/log(2)), g)

# Bracket the endpoint value by monotonicity.
n = 10_000_000
low = 2*fsum(asinh(sin(pi*i/(2*n))) for i in range(n))/(3*n)
high = low + 2*asinh(1)/(3*n)
check(low < start < high)
for val in (low, high):
    check(round(val, 6) == .388748)
    check(round(pi/6-val, 6) == .134851)
    check(round(exp(120*(pi/6-val))/1e7, 2) == 1.07)
check(round(contact, 6) == .280550)
w = 120*contact**2/3
check(0 < w < 10 and round(10+w, 5) == 13.14833)
check(round(120*potential(contact), 5) == 70.50989)
check(round(120*start, 5) == 46.64974)
check(round(120*(potential(contact)-start), 5) == 23.86014)
check(round(2*pi*w, 5) == 19.78154)

# Differentiate at constant real q, compare to both elementary integrals.
for p in [0, 1e-8, .02, .4, .9, 1]:
    def primitive(v):
        return atan(p/cosh(v))/p if p else 1/cosh(v)
    j = integrate(primitive, 0, 40, 32)
    dj = integrate(lambda v: cosh(v)/(cosh(v)**2+p*p), 0, 40, 32)
    close(j, (pi/2)*(asinh(p)/p if p else 1))
    close(dj, (pi/2)/sqrt(1+p*p))
    def derivative(t):
        s = contact+t*t
        return 4*t*mu(s)*cosh(pi*s)/(sinh(pi*s)**2+p*p)
    close(integrate(derivative, 0, 4, 24), 8*j/(3*pi**2))
for k in range(1, 101):
    s = contact+k/25
    check(mu(s-1/25) < mu(s) <= 4*s/3)
    top, bottom = [asin(sh(pi*(s+sign*1j*1e-12)))/pi
                   for sign in (1, -1)]
    close(top.real, .5)
    close(top.conjugate(), bottom)
    close(-4*pi*(top-bottom).imag/3, -2*pi*mu(s))
    for y in [0, .25, .5]:
        if s > 1:
            v = asin(sh(pi*(s+1j*y)))/pi
            close(v, .5-y+1j*s, exp(-2*pi*s))
        b = .2 + 1j*y
        close(kernel(b, s), factor(b, s))
        check(abs(kernel(b, s)) <= 1+1e-12)
        check(abs(kernel(b, s)+1) <= 4*abs(ch(pi*b))*exp(-pi*s))
for x, y in product([0, .2, contact, .5, 1], [0, .15, .25, .5]):
    b = x+1j*y
    close(potential(b), potential(-b))
    close(potential(b), potential(b.conjugate()))
    close(green(b), potential(b), 2e-7)
    check(potential(b) >= -1e-10)
    if y == .5:
        close(potential(b), 0)
check(round(green(.5+0j), 6) == round(pi/3, 6) == 1.047198)
check(4*cosh(pi/2)*exp(-14.5*pi) < .5)
check(32*exp(-14.5*pi)*(14.5/pi+1/pi**2) < 1e-16)

# Check centers and displacements in the first four cells of Figure 18.2.
grid = list(cells(120, 7))
for (s, width), row in zip(grid, [(.316879, .072658, .004541),
                                  (.374322, .042227, .002639)]):
    check(tuple(round(u, 6) for u in (s, width, width/16)) == row)
scale = 592/sum(h for s, h in grid[:4])
for (s, h), x, y in zip(grid, [171.75, 359.5, 485.9, 594.15],
                       [50.63, 75.5, 81.3, 84.57]):
    close(53+scale*(s-contact), x, .2)
    close(110-scale*h/4, y, .2)
s1, h1 = grid[0]
check(round(2*log(tan(pi*h1/32)), 3) == -9.886)
for b in [0, s1, .5, -.5, .25j, 1+.5j]:
    # Convergence test for finite partial products.
    close(log_product(b, grid), log_product(b, [(s, h) for s, h in grid
                                                if s < 6]), 5e-5)
    if b == 1+.5j:
        close(log_product(b, grid), 0)
    else:
        check(abs(log_product(b, grid)+120*potential(b)) < 10)
for c, sample in [(120, grid[:356]), (1200, list(cells(1200, .9)))]:
    d = 4*sqrt(2*pi*sqrt(2))/(3*pi)
    check(sample[0][1] <= (6/(c*d))**(2/3))
    previous = 1
    for s, h in sample:
        check(0 < h <= previous)
        close(c*mass(s-h/2, s+h/2), 2, 2e-9)
        previous = h
        close(factor(s, s), 0)
        for step in (h/16, h/32):
            for b in (0, s, 1j*.25, s-.5j, .7+.5j):
                pair = kernel(b, s+1j*step)*kernel(b, s-1j*step)
                if abs(b.imag) == .5:
                    close(abs(pair), 1)
                else:
                    check(pair.real > 0 and abs(pair.imag) < 1e-11)
            for x, y in product([s, s+h/8, s+h/3, s-.9, -s, s+2],
                                [0, .01, .3, .5]):
                distance = abs(x-s)
                clip = 1/(1000*c*(2+abs(x)))
                z = x-s+1j*y
                base = log(max(clip, abs(th(pi*z/2))))
                error = sum(log(abs(th(pi*(z+sign*1j*step)/2)))
                            for sign in (-1, 1))-2*base
                if distance <= 1:
                    check(h >= 1500*clip)
                if distance < h/4:
                    check(error <= log(3)-2*log(clip))
                    if y == 0:
                        check(error >= 2*log(clip))
                elif distance <= 1:
                    check(abs(error) <= h/(8*distance)+1e-12)
                else:
                    check(abs(error) <= pi*h*exp(-pi*distance)/2+1e-12)
print(checks, 'checks passed')
