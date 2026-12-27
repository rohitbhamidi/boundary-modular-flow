"""Numerical checks for Chapter 20. Python 3 standard library."""
from cmath import exp as cexp
from math import (acos, acosh, asin, asinh, atanh, cos, cosh,
                  exp, fsum, log, pi, sin, sinh, sqrt)


def match(value, printed):
    places = len(printed.split(".")[1])
    assert f"{value:.{places}f}" == printed, (value, printed)


def close(value, expected, tol=1e-10):
    assert abs(value-expected) <= tol, (value, expected, tol)


def integrate(f, lo, hi, n=512):
    assert n > 0 and n % 2 == 0
    step = (hi-lo)/n
    odd = fsum(f(lo+i*step) for i in range(1, n, 2))
    even = fsum(f(lo+i*step) for i in range(2, n, 2))
    return step*(f(lo)+f(hi)+4*odd+2*even)/3


# The ring and the two-atom clock. Frequencies are in Hz.
match(log(1/3)/3, "-0.366204")
rate, error = 193, 4
assert (4*rate, 4*error) == (772, 16)
match(1000/(8*rate), "0.648")
match(error*1000/(8*rate**2), "0.013")
match(1000/(8*(rate+error)), "0.635")
match(1000/(8*(rate-error)), "0.661")
for change, expected in ((error, "0.000273"), (-error, "0.000284")):
    exact = 125/(rate+change)
    linear = 125/rate-change*125/rate**2
    match(exact-linear, expected)
    assert 0 < exact-linear < 0.0003
match(1-2*0.05, "0.90")
match(2*0.02, "0.04")
for m, p in ((1, 1), (2, 0.5)):
    h = (2*p)**(-0.25)/sqrt(m)
    close(m*h**4, 0.5)


p = (3/4, 1/4)
close(sum(t**2 for t in p), 5/8)
close(sum((sqrt(t)*(2*t)**(-0.25))**4 for t in p), 1/2)

# Triangular examples, including Exercise 1.
for last in (2, 0):
    matrix = ((2, 1), (0, last))
    power = ((1, 0), (0, 1))
    traces = []
    for p in range(1, 61):
        power = tuple(tuple(sum(row[j]*matrix[j][k]
                                for j in range(2))
                            for k in range(2)) for row in power)
        assert power[0][1] == (p if last else 1)*2**(p-1)
        trace = sum(power[i][i] for i in range(2))
        assert trace == 2**p+last**p
        traces.append(trace)
    xi = 0.13-0.07j
    series = sum(t*xi**p/p for p, t in enumerate(traces, 1))
    close(cexp(-series), (1-2*xi)*(1-last*xi))
close(sqrt(2**2+1**2), sqrt(5))
assert 2*1+1*(-2) == 0
assert 3*2 == 6
close((1/(1+2j)).real, 1/5)
close(1/(1+2j).real, 1)
close((1+1/2)/2-2/3, 1/12)


def length(a, t):
    """I(a,t), avoiding cancellation at equal arguments."""
    s = (t-a)/(a+t)
    if abs(s) < 1e-5:
        q = 1+s/3+s*s/5+s**3/7
    elif s > 0:
        q = atanh(sqrt(s))/sqrt(s)
    else:
        q = acos(t/a)/(2*sqrt(-s))
    return 2*q/(a+t)


def sides(x, theta):
    return (length(sqrt(1-x), cos(theta)),
            length(sqrt(x), sin(theta)))


def period(x, theta):
    width, height = sides(x, theta)
    return height/width


def slope(x, theta):
    width, height = sides(x, theta)
    a = width*cos(theta)
    b = height*sin(theta)
    return 4*(a-b-log(x/(1-x)))/pi**2


def cost(x, theta):
    base = 2*atanh(sqrt(x))/pi
    return base+integrate(lambda t: slope(x, t), 0, theta)


def limits(x):
    return 2*acosh(1/sqrt(x))/pi, pi/(2*atanh(sqrt(x)))


def tilt(x, z):
    lo, hi = 0.0, pi/2
    for _ in range(60):
        t = (lo+hi)/2
        if period(x, t) > z:
            lo = t
        else:
            hi = t
    return (lo+hi)/2


# Check both branches against direct integration of the sides.
for x in (0.1, 0.25, 0.5, 0.81):
    for t in (0, pi/6, pi/4, pi/2, asin(sqrt(x))):
        for a, b in ((sqrt(x), sin(t)), (sqrt(1-x), cos(t))):
            def integrand(u):
                return 1/(a*(1+u*u)+b*(1-u*u))
            close(integrate(integrand, -1, 1, 2048), length(a, b))
        lo, hi = limits(x)
        assert lo-1e-12 <= period(x, t) <= hi+1e-12
    close(cost(x, 0), 1/hi)
    close(cost(x, pi/2), lo, 1e-9)
    close(period(x, 0), hi)
    close(period(x, pi/2), lo)
    close(period(x, asin(sqrt(x))), sqrt((1-x)/x))
for side in sides(0.5, pi/4):
    close(side, sqrt(2))
match(exp(-pi), "0.04321")
match(2*sqrt(1e-4), "0.02")
close(2*pi*10/40, pi/2)
close(10*(pi-2*pi/40), 10*pi-pi/2)
close(slope(0.5, pi/4), 0)
match(slope(0.25, pi/6), "0.445251")
close(slope(0.25, pi/6), 4*log(3)/pi**2)
match(cost(0.25, pi/2), "0.838401437")
match(2*acosh(2)/pi, "0.838401437")

# Stress on a straight cylinder, both constant terms.
for c in (1, 8, 120):
    value = -4*pi**2*(-c/24)
    close(value, pi*pi*c/6)
    close(2*value/(4*pi**2), c/12)
for n in (2, 10, 1000):
    close(n*(1/sqrt(n))**2, 1)

# Evaluate the edge Schwarzian integral on the finite interval
# by the substitution u=tanh(v/2), including both signs of d^2.
for a, t in ((0.5, 1), (0.5, 0.5), (0.8, 0.1)):
    def edge(u):
        den = a*(1+u*u)+t*(1-u*u)
        return (t*t-a*a)*(1-u*u)/den**2
    close(integrate(edge, -1, 1, 2048), t*length(a, t)-1)

# Test the second differential in the two-dimensional interior.
for w in (-0.7, 0, 0.4):
    x = 1/(1+exp(-2*w))
    for t in (0.23, pi/4, 1.15):
        d2 = x-sin(t)**2
        k2 = d2*sides(x, t)[0]**2
        h = 1e-5
        xm = 1/(1+exp(-2*(w-h)))
        xp = 1/(1+exp(-2*(w+h)))
        zw = (period(xp, t)-period(xm, t))/(2*h)
        zt = (period(x, t+h)-period(x, t-h))/(2*h)
        ew = (cost(xp, t)-cost(xm, t))/(2*h)
        assert zw < 0 and zt < 0
        close(ew, -4*k2*zw/pi**2, 1e-7)
        close(slope(x, t), -(4*k2*zt+8*w)/pi**2, 1e-7)

t = tilt(0.25, 1)
match(t, "1.319887")
close(period(0.25, t), 1)
match(cost(0.25, t), "0.859830")
center = cost(0.5, pi/4)
match(center, "0.742454")
match(0.859830-0.742454, "0.117376")
count = 4/pi*integrate(lambda s: asinh(sin(pi*s/2)), 0, 1)
match(count, "0.742454")
close(center, count, 1e-9)
match(1/cosh(pi/2)**2, "0.15883")

# Figure 20.2 and the preferred periods at contact and threshold.
for x, low, high in ((0.5, "0.56110", "1.78221"),
                     (0.25, "0.83840", "2.85960"),
                     (0.1, "1.15766", "4.79705")):
    lo, hi = limits(x)
    match(lo, low)
    match(hi, high)
    for z, label in ((lo, low), (hi, high)):
        close(z, float(label), 5.01e-6)
        pos = 100+118*z
        close((round(pos, 3)-100)/118, z, 5e-6)
b0 = asinh(1)/pi
close(limits(0.5)[0], 2*b0)
close(limits(0.5)[1], 1/(2*b0))
c = 120
contact = c/12+c*b0**2/3
assert c/12 == 10 and 13 < contact < 14
match(contact, "13.14833")
s = 12*13/c-1
close(s, 0.3)
match(s*1.5**2, "0.675")
b = sqrt(s)/2
z = asin(sinh(pi*b))/(pi*b)
match(b, "0.273861")
match(z, "1.542729")
match(s*z*z, "0.714004")
assert limits(0.25)[0] < z < limits(0.25)[1]
close(4*b0**2*limits(0.5)[1]**2, 1)

# Compare the real optimum to the light and positive integrals.
for s in (-1, -0.8, -0.2, 0, 0.1, 0.3, 4*b0**2):
    if s < 0:
        z = 2*asinh(sin(pi*sqrt(-s)/2))/(pi*sqrt(-s))
        target = 4/pi*integrate(
            lambda u: asinh(sin(pi*u/2)), sqrt(-s), 1)
    elif s == 0:
        z, target = 1, count
    else:
        q = pi*sqrt(s)/2
        z = asin(min(1, sinh(q)))/q
        # The quadratic substitution regularizes the last endpoint.
        def positive(v):
            u = sqrt(s)*(1-v*v)
            return 2*sqrt(s)*v*asin(min(1, sinh(pi*u/2)))
        target = count+4/pi*integrate(positive, 0, 1)
    for x in (0.16, 0.25, 0.5):
        z0 = max(z, limits(x)[0])
        t = tilt(x, z0)
        actual = cost(x, t)+s*period(x, t)
        if x == 0.5:
            close(actual, target, 1e-8)
        assert actual+1e-8 >= target and s*z0*z0 <= 1+1e-9
        for y in (0.01, 0.2, 1, 1.5, 4, 100):
            fee = max(0, y-z0, 1/y-1/z0)
            assert fee+s*(y-z0) >= -1e-9

# Infinitely many bins and clipping, including an overshoot test.
for j in range(1000):
    b = sqrt(3*(contact+j-c/12)/c)
    for y in (1, 2, 4):
        close(4*b-4*y*b*b, 1/y-4*y*(b-1/(2*y))**2)
        if b > 1:
            assert 4*y*(b-1/(2*y))**2 >= b*b
            assert pi*c*b*b/6 >= pi*j/2
for c in (120, 240, 480):
    delta = 1/c**2
    s = 4*b0**2
    z0 = 1/sqrt(s)+delta
    loss = s*z0+1/z0-2*sqrt(s)
    close(loss, (1-sqrt(s)*z0)**2/z0)
    assert 0 <= loss <= delta**2
    for h in (0.1j, 0.125-delta, delta-0.125):
        for j in range(1, 5):
            sign = (-1)**(j+1)
            v = 0.3-1j*sign*h
            close(0.125+1j*sign*v, 0.125+h+1j*sign*0.3)
            assert min((0.125+1j*v).real,
                       (0.125-1j*v).real) >= delta-1e-15
    for p in (2, 3):
        q = c**(-p)
        close(asinh(1/q), log(1+sqrt(1+q*q))+p*log(c))
        assert asinh(1/q) < 1+p*log(c)
close(120**(-2), 1/14400)
match(asinh(14400), "10.268")
match(1+log(14400), "10.575")
print("Chapter 20 numerical checks passed.")
