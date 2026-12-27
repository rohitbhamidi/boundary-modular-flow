"""Chapter 37. Run with Python 3. No external packages."""
from fractions import Fraction as Q
from math import (asinh, atan, cos, exp, factorial, fsum, hypot,
                  log, pi, sin, sinh, sqrt, tanh)
from random import Random

checks = 0


def test(condition):
    global checks
    assert condition
    checks += 1


def near(x, y, tol=1e-9):
    test(abs(x-y) <= tol)


# Reported inputs for the independent spin comparison are data.
S, sd, trials, memory_p = 2.42, .20, 245, .039
near(S-2, .42)
near((S-2)/sd, 2.1)
for a in (-1, 1):
    for b in (-1, 1):
        for x in (-1, 1):
            for y in (-1, 1):
                test(abs(a*(x+y)+b*(x-y)) == 2)
test(1000/(1-1e-6+1000) > 1000/1001)
redp = 1e-6
redz = 1+255*redp
redv = (1-redp+1000/16)/(1-redp+1000)
near(redz,1.000255)
near(256*redp/redz,.000256,5e-7)
near(redv,.063437,5e-7)
near(.5*log(redz)+log(redv),-2.758,.0005)
test(256*redp/redz < 3/10000)
test(.0128-3*40*(.5**2)/(12*128**2)>.0126)
test(.5*.0126/(pi*sqrt(5))>.0008)
test(1/pi>1/4)
test(.09<.10)
test(.1*1e4>sqrt(1e4))
test(8e-9*1e9==8)

# Indicator correlations via triangular difference weights.
w, s, gamma = Q(1, 2), Q(13, 10), Q(8, 10000)
test(float(s+w/2) < pi/2)
near(float(s+w/2), 1.55)


def average(function, center, n):
    return fsum((n-abs(j))*function(float(center+j*w/n))
                for j in range(1-n, n))/n**2


def mean(function, n):
    z = average(function, 2*s, n)-2*average(function, s, n)
    return z*float(w)/(pi*sqrt(5))


kernels = [lambda v: 1/v, lambda v: 1/(2*sin(v/2)),
           lambda v: 1/(2*sinh(v/2))]
means = [mean(f, 4096) for f in kernels]
for computed, printed in zip(means, [-.084829, -.083358, -.083911]):
    near(computed, printed, .0000005)
for v in (.8, 1.3, 2.6, 3.1):
    for half in (0, .5):
        l = 128
        x = v/(2*l)
        vacuum = (1 if half else cos(x))/(2*l*sin(x))
        correction = fsum(-2*sin((k+half)*v/l) /
                           (exp(2*pi*(k+half)/l)+1)
                           for k in range(12*l))/l
        near(vacuum+correction, kernels[2](v), .0001)

# The following certificate uses exact fractions, rounding
# outwards to the 12th decimal to bound denominator sizes.
n = 128
error = Q(1, 10**10)
maxarg = Q(31, 20)
tail = maxarg**17/factorial(17)
test(tail/(1-maxarg**2/(18*19)) < error)
scale = 10**12


def bound(t, sign, lower):
    total = 0
    for j in range(1-n, n):
        v = t+j*w/n
        x = v/2
        poly = sum(sign**k*x**(2*k+1)/factorial(2*k+1)
                   for k in range(8))
        test(poly-error > Q(38, 100))
        denom = poly+(error if lower else -error)
        value = (1/(2*denom)-1/v)*scale
        units = value//1 if lower else -((-value)//1)
        total += (n-abs(j))*units
    return Q(total, n*n*scale)


for sign, floor in [(-1, Q(206, 10000)), (1, Q(128, 10000))]:
    estimate = bound(2*s, sign, True)-2*bound(s, sign, False)
    test(estimate > floor)
    remainder = 3*40*w*w/(12*n*n)
    test((floor-remainder)*w/(Q(22, 7)*Q(9, 4)) > gamma)
    print('Certified midpoint lower bound', float(estimate))
t, b = gamma/40, gamma**2/100
test(5*t < gamma/4 and 3*t < gamma/8)
test(gamma**2/640 < b < gamma**2/64)
test(gamma**2/80 == Q(8, 10**9))
test(exp(-pi/4) < .5)
test(-3*pi/48+3*float(t) < 0)
test(10**9*gamma**2/80 == 8)

# Euler-free alternating sum, error under the next term.
G = fsum((-1)**k/(2*k+1)**2 for k in range(200000))
a = pi/6-4*G/(3*pi)
d = (1+2*log(2/pi))/6
y = pi/(2*asinh(1))
dy = (1+1/y**2-2*log(y))/6
by = pi*(y-1/y)/6
near(tanh(atan(1)/y), sqrt(2)-1)
near(100*d, 1.614, .0005)
near(d, .016139, .0000005)
near(a-d, .118712, .0000005)
near(a-2*d, .102573, .0000005)
near(by-2*dy, .58633, .000005)
for r in (2, 4):
    z = (1+r**8)/2
    near(z, 128.5 if r == 2 else 65537/2)
    probabilities = (1/(2*z), r**8/(2*z))
    divergence = sum(.5*log(.5/p) for p in probabilities)
    near((log(z)-divergence)/2, 2*log(r))

# Noncommuting checks of the retained marginal cost. Symmetric
# two by two matrices in row order, with general products.
def product(x, y):
    a0, b0, c0, d0 = x
    e, f, g, h = y
    return (a0*e+b0*g, a0*f+b0*h,
            c0*e+d0*g, c0*f+d0*h)


def spectral(x, fun):
    p, q, _, r = x
    center, radius = (p+r)/2, hypot((p-r)/2, q)
    high, low = fun(center+radius), fun(center-radius)
    mean = (high+low)/2
    slope = (high-low)/(2*radius) if radius else 0.
    return (mean+(p-center)*slope, q*slope, q*slope,
            mean+(r-center)*slope)


def power(x, r):
    return spectral(x, lambda u: u**r)


def sandwich(x, y):
    return product(product(x, y), x)


def trace(x):
    return x[0]+x[3]


def expected(h, x):
    return trace(product(h, x))


rng = Random(371)
for _ in range(200):
    p = rng.uniform(.15, .85)
    h = (p, 0, 0, 1-p)
    v = rng.uniform(-.25, .25)
    V = (rng.uniform(.8, 1.5), v, v, rng.uniform(.8, 1.5))
    A = sandwich(power(h, .125), power(V, 2))
    Z = trace(power(A, 4))
    tau = tuple(z/Z for z in power(A, 4))
    div = expected(h, spectral(h, log))-expected(h, spectral(tau, log))
    lower = expected(h, spectral(V, log))
    test(0 <= div+1e-11 <= log(Z)-8*lower+1e-10)
    for j in range(1, 9):
        u = j/32
        def path(s0):
            val = sandwich(power(h, s0/2), power(V, 2))
            return expected(h, spectral(val, log))
        delta = 1e-5
        derivative = (path(u+delta)-path(u-delta))/(2*delta)
        test(derivative >= expected(h, spectral(h, log))-1e-8)
    # Compression after insertion of the positive top vector.
    inv = power(V, -1)
    state_root = power(h, .5)
    cost = trace(power(sandwich(inv, state_root), 2))
    test(cost >= expected(h, power(V, -2))**2-1e-11)
    test(cost <= expected(h, power(V, -4))+1e-11)

for k in (.001, .1, 1):
    m = 23
    delta = min(1/(2*m), k/(2*log(4)))
    for N in (2000, 10000, 50000):
        j = int(delta*N)
        test(k*N >= j*log(4)/2+log(2*sqrt(2)))
        test(j*m <= N/2)
        near(4*j+2*(-j*log(4)/2-log(2*sqrt(2))),
             (4-log(4))*j-log(8))
# A positive analytic numerator with a known simple remainder.
for N in range(1, 35):
    terms = [3**(-j) for j in range(N+1)]
    double = sum((N+1-j)*x for j, x in enumerate(terms))
    old = sum((N-j)*x for j, x in enumerate(terms))
    near(double-old, 1.5*(1-3**(-N-1)))
# A rank-one branch with different incoming and outgoing columns.
for i in range(1, 19):
    p = i/19
    for j in range(1, 12):
        theta = j*pi/12
        h0, h1 = cos(theta), sin(theta)
        # W has final vector h and initial vector e_1.
        near(h0*h0+h1*h1, 1)
        for t in (-2.5, -.375, .25, 3.):
            phase = (p**(1j*t), (1-p)**(1j*t))
            column = (h0*phase[0], h1*phase[1])
            left = ((column[0]*h0, column[0]*h1),
                    (column[1]*h0, column[1]*h1))
            image = tuple(row[0]*h0+row[1]*h1 for row in left)
            for x, y in zip(image, column):
                near(x, y)
        entropy = -h0*h0*log(p)-h1*h1*log(1-p)
        inverse = h0*h0/sqrt(p)+h1*h1/sqrt(1-p)
        test(entropy <= 2*log(inverse)+1e-12)
print('Means', means)
print('Coefficients', a, a-d, a-2*d, by-2*dy)
print('Chapter 37:', checks, 'checks passed')
