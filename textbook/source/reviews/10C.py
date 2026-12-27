"""Chapter 10C. Two levels, integral kernels and interval coordinates."""
from cmath import exp
from math import atan, cosh, log, pi, sin, sqrt, tan
from itertools import product

tests = 0
largest = 0.


def check(x, y, name):
    global tests, largest
    err = abs(x-y)
    assert err < 3e-12, (name, x, y)
    largest = max(err, largest)
    tests += 1


# Tables in row order 11,12,21,22. An index in code starts at zero.
pairs = list(product(range(2), repeat=2))


def mul(a, b):
    return [sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i, j in pairs]


def adj(a):
    return [a[2*j+i].conjugate() for i, j in pairs]


def inner(u, v):
    return sum(a.conjugate()*b for a, b in zip(u, v))


def same(u, v, name):
    assert len(u) == len(v) == 4
    for x, y in zip(u, v):
        check(x, y, name)


def scale(z, u):
    return [z*x for x in u]


def density(p, s):
    return [p[0]**s, 0, 0, p[1]**s]


units = [[int(k == j) for k in range(4)] for j in range(4)]
one = [1, 0, 0, 1]
a = [0.1j, 1, -.3+.2j, .5]
b = [0, -.7j, .7j, 0]
v = [1, -.6j, .3, .4+.2j]


def power(u, s):
    return [u[2*i+j]*(p[i]/p[j])**s for i, j in pairs]


def reverse(u):
    return mul(mul(inverse, adj(u)), omega)


# Include the singular example only before any division.
for p in [(.8, .2), (.5, .5), (1., 0.)]:
    omega = density(p, .5)
    check(inner(omega, omega), 1, "normalization")
    for j in [1, 2]:
        x = mul(units[j], omega)
        check(inner(x, x), p[j%2], "transition probability")
    if not p[1]:
        same(mul(units[1], omega), [0]*4, "zero column")
        same(mul(adj(units[1]), omega), units[2], "reverse survives")
        continue
    inverse = density(p, -.5)
    for u in units+[a, b]:
        y = mul(u, omega)
        check(inner(omega, y), p[0]*u[0]+p[1]*u[3], "mean")
        same(reverse(y), mul(adj(u), omega), "graph")
        same(reverse(reverse(y)), y, "involution")
        check(inner(adj(y), adj(v)), inner(v, y), "antiunitary")
        same(adj(reverse(u)), power(u, .5), "positive factor")
        same(adj(power(adj(u), 1)), power(u, -1), "inverse")
        same(mul(mul(density(p, 1), u), density(p, -1)),
             power(u, 1), "state on left, inverse on right")
        check(inner(v, reverse(y)), inner(y, adj(power(v, -.5))),
              "antilinear adjoint")
        same(adj(mul(u, adj(v))), mul(v, adj(u)), "opposite action")
        same(adj(power(mul(omega, u), -.5)), mul(omega, adj(u)),
             "commutant reversal")

p = (.8, .2)
omega = density(p, .5)
inverse = density(p, -.5)
check(power(units[1], .5)[1], 2, "factor on 12")
check(power(units[1], 1)[1], 4, "ratio")
check(power(units[1], -1)[1], 1/4, "opposite ratio")
t = pi/(2*log(4))
check(power(units[1], 1j*t)[1], 1j, "first phase")
check(power(units[2], 1j*t)[2], -1j, "second phase")
for u in units+[v]:
    same(adj(power(adj(u), 1j*t)), power(u, 1j*t), "two signs")

# Check first reversal against the action on all four basis vectors.
clock = pi/log(4)
check(round(clock, 3), 2.266, "dimensionless time")
clock_error = 0
for u in units:
    direct = power(mul(units[1], power(u, -1j*clock)), 1j*clock)
    target = scale(-1, mul(units[1], u))
    same(direct, target, "first reversal")
    clock_error = max(clock_error, max(abs(x-y) for x, y in zip(direct, target)))
for q in [.8, .6, .51, .501]:
    speed = log(q/(1-q))
    check(exp(1j*pi/speed*log(q/(1-q))), -1, "unequal populations")
check(log(.5/.5), 0, "no reversal")

# Resolvent for a right multiplier b. Read off x from the output.
for angle in [0, pi/2, -pi/2, .3]:
    lam = exp(1j*angle)
    alpha = 1/(1+lam)
    check(alpha.real, .5, "real part")
    check(alpha.conjugate(), lam*alpha, "phase identity")
    if angle == pi/2:
        check(alpha, (1-1j)/2, "quarter turn")
    y = mul(omega, b)
    w = [y[2*i+j]/(p[i]/p[j]+lam) for i, j in pairs]
    x = mul(w, inverse)
    h = scale(1/alpha, x)
    same(adj(h), h, "self-adjoint solution")
    same(mul(x, omega), w, "right division")
    for u in units+[v]:
        check(inner(y, u), inner(scale(lam, w), u)+inner(reverse(u), reverse(w)),
              "resolvent test")
        first = inner(power(u, .5), mul(power(v, -.5), x))
        second = inner(power(u, -.5), mul(power(v, .5), x))
        check(first+lam*second, inner(u, mul(v, b)), "two half powers")
    for d in [one, b, [1, 0, 0, -1]]:
        check(inner(y, mul(d, omega)),
              2*(alpha*inner(mul(h, omega), mul(d, omega))).real,
              "real projection test")
for r, values in [(2, [.4, .8, .2]), (.5, [.4, .2, .8])]:
    for j, z in enumerate([1, r, 1/r]):
        check(z/(r+1/r), values[j], "graph multiplier")


def simpson(f, end, n=4000):
    h = 2*end/n
    s = f(-end)+f(end)
    for k in range(1, n):
        s += (4 if k%2 else 2)*f(-end+k*h)
    return h*s/3


# Compare integration on the two vertical lines with a finite resolvent.
for angle in [0, .4, pi/2]:
    for ratio in [1, 4, .25]:
        def edge(t):
            return exp((angle+1j*log(ratio))*t)/(2*cosh(pi*t))
        area = simpson(edge, 24)
        check(exp(-.5j*angle)*area, sqrt(ratio)/(ratio+exp(1j*angle)),
              "contour and resolvent")
        if angle == 0 and ratio == 1:
            check(area, 1/2, "integral of kernel")


def average(x, n, z):
    result = []
    for i, j in pairs:
        def integrand(t):
            return exp(-n*(t-z)**2+1j*t*log(p[i]/p[j]))
        result.append(x[2*i+j]*sqrt(n/pi)*simpson(integrand, 9))
    return result


check(round(exp(.25).real, 3), 1.284, "weight bound")
for n in [1, 2]:
    initial = average(a, n, 0)
    for z in [.3, -.5j, -1j]:
        shifted = average(a, n, z)
        same(mul(shifted, omega), power(mul(initial, omega), 1j*z),
             "displaced vector")
        same(adj(shifted), average(adj(a), n, z.conjugate()), "adjoint")
    left = adj(mul(initial, adj(mul(b, omega))))
    right = mul(b, mul(average(adj(a), n, -.5j), omega))
    same(left, right, "half shift")
    check(inner(omega, mul(b, mul(average(a, n, -1j), omega))),
          inner(omega, mul(initial, mul(b, omega))), "full shift")


def ray(lo, hi, x):
    return sin((x-lo)/2)/sin((hi-x)/2)


for lo, hi in [(0, pi), (-.2, .7)]:
    for f in [.1, .5, .8]:
        x = lo+f*(hi-lo)
        y = ray(lo, hi, x)
        check(y*ray(-hi, -lo, -x), 1, "reversed second ray")
        check(y*ray(hi, lo+2*pi, x), -1, "opposite arc")
time = log(2)/(2*pi)
mid = 2*atan(.5)
check(ray(0, pi, mid), exp(-2*pi*time)*ray(0, pi, pi/2), "speed")
check(ray(0, pi, -mid), -tan(mid/2), "reflection")
check(round(mid, 3), .927, "radians")
print(f"Clock reversal at {clock:.12g}, matrix discrepancy {clock_error:.3g}")
print(f"PASS {tests} scalar comparisons, largest discrepancy {largest:.3g}")
