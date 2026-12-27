"""Chapter 19. Python 3, standard library only."""
import cmath
from math import (pi, sqrt, sin, cos, sinh, cosh, asin, asinh,
                  exp, fsum, prod, isclose)

checks = 0


def test(ok):
    global checks
    assert ok
    checks += 1


def near(x, y, tol=2e-10):
    test(abs(x-y) <= tol*max(1, abs(y)))


def printed(x, digits):
    # All the decimal places of the quoted approximation are retained.
    test(f"{x:.{len(digits.split('.')[1])}f}" == digits)


def integral(f, a, b, n=4096):
    h = (b-a)/(2*n)
    return h/3*fsum([f(a), f(b)] + [
        (4 if j % 2 else 2)*f(a+j*h) for j in range(1, 2*n)])


# Parthey et al., abstract and Table I. These are experimental inputs.
nu, sigma = 2466061413187035, 10
offset = nu-2466061413187000
test((offset, offset-sigma, offset+sigma) == (35, 25, 45))
test([(offset+j)//20 for j in (-sigma, 0, 5, sigma)] == [1, 1, 2, 2])


def gauss(y, u):
    return (exp(-2*pi*y*u)-exp(-2*pi*u/y))/sqrt(2*y)


printed(gauss(2, .25), "-0.20636")
printed(gauss(2, -.25), "10.47371")
printed(gauss(.5, .25), "0.41272")
printed(sqrt(2)/4*exp(-pi/2), "0.07350")
for y in [.6, 1., 1.8, 2.]:
    for u in [-.25, 0., .125, .25, 1.]:
        near(gauss(1/y, u), -y*gauss(y, u))
        w = 4*pi*sqrt(abs(u))
        trig = cosh if u < 0 else cos

        def measured(t, a=0.):
            v = t*t
            first = exp(-2*pi*y*(u+v))*(1+a*(u+v))
            second = exp(-2*pi*y*v)*(1+a*v)*trig(w*t)
            return 2*(first-second)

        near(integral(measured, 0, 6), gauss(y, u))
        if y == 1.:
            val = integral(lambda t: measured(t, .2), 0, 6)
            near(val, .2*sqrt(2)*u*exp(-2*pi*u))


# Finite truncations of the diagonal Ising spectrum, including all
# occupations up to a chosen energy, in steps of half a level.
def occupations(indices, top):
    a = [1]+[0]*top
    for d in indices:
        for j in range(top, d-1, -1):
            a[j] += a[j-d]
    return a


def ising(top):
    ns = occupations(range(1, top+1, 2), top)
    ram = occupations(range(2, top+1, 2), top)
    for j in range(0, top+1, 2):
        for a, shift in [(ns, -1/24), (ram, 1/12)]:
            # In the first sum the two degrees have the same parity.
            count = sum(a[k]*a[j-k] for k in range(j+1))
            yield j/2+shift, count


states = list(ising(80))
for y in [.5, .67, .9, 1., 1.4, 2.]:
    near(fsum(d*gauss(y, u) for u, d in states), 0)
for eta in [3., 6.]:
    for k in [0., .2, .75, 1.1]:
        def integrand(t):
            def term(u):
                v = u + t*t
                wave = cos if v >= 0 else cosh
                return exp(-eta*v)*wave(2*pi*k*sqrt(abs(v)))
            return 2*fsum(d*term(u) for u, d in states)

        def second(u):
            q = 2*cmath.sqrt(u)
            v = sum(cmath.exp(-pi*pi*(q+s*k)**2/eta)
                    for s in [-1, 1])
            return sqrt(pi/eta)*v.real/2

        near(integral(integrand, 0, 5, 1024),
             fsum(d*second(u) for u, d in states))


b0, lam = asinh(1)/pi, 4*pi/3
printed(b0, "0.28055")


def J(z):
    return z*z-z**4/100


def V(x):
    return asin(min(1, sinh(pi*x)))/pi


def inverse(y):
    return asinh(sin(pi*y))/pi


near(J(.5), .249375)
near(J(.5j), -.250625)
near(J(.5j)-J(.5), -.5)
printed(V(.1), "0.10347")
printed(inverse(.25), "0.20960")
# Integrate the two potential differences independently of W(0).
for j in range(1, 51):
    y = .49*j/50
    b = inverse(y)
    near(V(b), y)
    near(integral(V, 0, b)+integral(inverse, 0, y), b*y)
    test((J(1j*y)-J(b)).real <= -b*b)
for alpha in [0., .1, .25, .5, .9, 1.]:
    v = inverse(alpha/2)
    near(V(v), alpha/2, 1e-7)
    for j in range(1, 201):
        x = .6*j/200
        slope = V(x) if x < b0 else .5
        test((alpha/2-slope)*(x-v) <= 1e-12)


def derivative(t, b):
    return lam*(asinh(cosh(pi*t))/pi-b)


turn = sqrt(.4**2+.1)
printed(turn, "0.50990")
near((J(turn+.5j)-J(.4)).real, -.147145)
printed(derivative(turn, .4), "0.56083")
near(.1-.4**2+.06*.4025*.25+.55**4/100, -.0530474375)
printed(exp(-.6*lam), "0.08100")
for j in range(1, 551):
    b = j/1000
    y = V(b) if b < b0 else .5
    T = sqrt(b*b+.1)
    test(derivative(T, b) > 0)
    for k in range(21):
        t = (T if y >= .4 else b/3)*k/20
        gain = (J(t+1j*y)-J(b)).real
        test(gain <= (-.05 if y >= .4 else -b*b/2))
    if y >= .4:
        for k in range(11):
            test((J(T+1j*(y-.0001*k))-J(b)).real <= -.04)


def factor(z, w):
    a, d = cmath.cosh(pi*z), cmath.cosh(pi*w)
    return (a-d)/(a+d)


for j in range(1, 61):
    w = b0+j/20+1j/(40+j)
    for t in [-3., -1., -.5, 0., w.real, 1., 2.]:
        z = t+.5j
        near(abs(factor(z, w)*factor(z, w.conjugate())), 1.)
        for dy in [-.125, 0., .125]:
            for root in [w, -w, w.conjugate(), -w.conjugate()]:
                d = z+1j*dy-root
                test(abs(pi/cmath.sinh(pi*d)) <=
                     2*sqrt(2)*pi*exp(-pi*abs(d.real)))


for c in [12, 99, 10000]:
    for gamma in [.2, .7, 1.]:
        a = gamma*lam
        val = integral(lambda x: 2*c*x*exp(-a*x)/3, 0, 52/a, 16384)
        near(val, 2*c/(3*a*a), 2e-9)
    for b in [.55, .6, 1., 7.]:
        u = c*b*b/3
        near(4*pi*sqrt(c/12)*sqrt(u), 2*pi*c*b/3)
        test(4*pi*sqrt(c/12)*(sqrt(u+1)-sqrt(u)) <= 2*pi)
u = [0., .25, .25, 1., 1.25, 1.25, 2.]
test([sum(t <= x < t+1 for x in u) for t in [0, 1]] == [3, 3])
test([i for i, x in enumerate(u, 1) if 0 < x < 1] == [2, 3])
test(u[1]+1 == u[4] and u[2]+1 == u[5])

# Only the horizontal scale is quantitative in the picture.
test(round(288-200*turn) == 186 and round(288+200*turn) == 390)
print(checks, "comparisons passed")
