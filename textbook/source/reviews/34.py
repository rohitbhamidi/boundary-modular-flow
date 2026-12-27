"""Chapter 34. Run python3 -B reviews/34.py with the standard library.
The finite distributions below test constants, signs and normalizations.
They do not check any continuum field assumption.
"""
from cmath import exp as phase
from fractions import Fraction
from itertools import product
from math import cos, erf, exp, factorial, fsum, gamma, log, log1p, pi, sin, sqrt
from random import Random

rng = Random(3406)
tol = 2e-11
quad_tol = 2e-8
tests = []
integrals = []
rounded = 0
bounds = 0


def check(x, y):
    error = abs(x - y)
    assert error <= tol, (x, y, error)
    tests.append(error)


def le(x, y):
    global bounds
    assert x <= y + tol, (x, y)
    bounds += 1


def printed(value, digits):
    global rounded
    places = len(digits.split('.')[1])
    assert format(value, '.' + str(places) + 'f') == digits, (value, digits)
    rounded += 1


def simpson(f, l, r, panels=1024):
    h = (r-l)/(2*panels)
    odd = fsum(f(l+j*h) for j in range(1, 2*panels, 2))
    even = fsum(f(l+j*h) for j in range(2, 2*panels, 2))
    return h*(f(l)+f(r)+4*odd+2*even)/3


def quad_test(x, y):
    error = abs(x-y)
    assert error <= quad_tol, (x, y, error)
    integrals.append(error)


# Section 34.1. Hensen et al., arXiv:1508.05949v1, Fig. 4a, PDF p. 6.
counts = [(46, 7), (63, 16), (46, 16), (10, 41)]
wins = sum(row[j == 3] for j, row in enumerate(counts))
trials = sum(sum(row) for row in counts)
check(wins, 196)
check(trials, 245)
check(trials-wins, 49)
p = wins/trials
check(p, 4/5)
corr = [(a-b)/(a+b) for a, b in counts]
score = sum(corr[:3])-corr[3]
s2 = sum((1-r*r)/sum(row) for r, row in zip(corr, counts))
printed(score, '2.42')
printed(s2, '0.041545')
printed(sqrt(s2), '0.204')
printed(sqrt(s2), '0.20')
div = p*log(2*p)+(1-p)*log(2*(1-p))
check(div, (4*log(8/5)+log(2/5))/5)
printed(div, '0.192745')
print('CHSH, standard deviation, win-bit divergence', score, sqrt(s2), div)
L = log(2)
kappa = 8*L/3
Ce = 1/12+pi*pi/3
G = lambda c: sqrt(kappa*c/(2*pi))
gap = lambda c: Ce*sqrt(kappa*c)/(sqrt(pi)*(2*int(c/2)))
Phi = lambda t: (1+erf(t/sqrt(2)))/2
phi = lambda t: exp(-t*t/2)/sqrt(2*pi)
pos = lambda t: max(0., t)
soft = lambda t: pos(t)+log1p(exp(-abs(t)))
h = lambda u: -u*log(u)-(1-u)*log(1-u)
for u in [0., log(3), -log(3)] + [rng.uniform(-14, 14) for _ in range(200)]:
    w = 1/(1+exp(u))
    check(soft(u)-h(w), u*(1-w))
    le(u*(1-w), pos(u))
    le(pos(u), soft(u))
    le(soft(u), pos(u)+L)
printed(.75*log(3), '0.824')
printed(log(3), '1.099')
check(1/(1+exp(log(3))), .25)
check(soft(-log(3))-h(.75), -log(3)/4)
# Matched amplitudes sqrt(r_i) on four counters, individual weights r_i.
# Compare to the product of marginals, with D=0 on the occupied support.
for _ in range(150):
    weights = [rng.random()+.02 for i in range(rng.randint(1, 25))]
    probs = [x/sum(weights) for x in weights]
    I = -sum(q*log(q) for q in probs)
    T = sum((sqrt(q)/(2*q*q)**.25)**4 for q in probs)
    E = I-L
    check(T, len(probs)/2)
    le(-L, E)
    le(E+h(.5), log(T)+6*L)
    le(I, log(T)+6*L)

# Sections 34.2 and 34.4. Angular and clipped-normal scales.
z = [phase(.5j*pi*j) for j in range(4)]
chord = lambda i, j: abs(z[i]-z[j])
x0 = chord(0, 1)*chord(2, 3)/(chord(0, 2)*chord(1, 3))
check(x0, .5)
def normal_reading(c, x):
    m = c/3*log(x/(1-x))
    s = sqrt(-2*c/3*(log(x)/(1-x)+log1p(-x)/x))
    y = m/s
    return m, s, s*phi(y)+m*Phi(y)


for c in [.5, 1, 2, 3.5, 64, 127]:
    m, s, g = normal_reading(c, x0)
    check(m, 0)
    check(s*s, kappa*c)
    check(g, G(c))
    for x in [.05, .25, .48, .5, .6, .75, .92]:
        m, s, g = normal_reading(c, x)
        r = normal_reading(c, 1-x)
        check(m, -r[0])
        check(s, r[1])
        cutoff = min(12., max(-12., -m/s))
        numerical = simpson(lambda y: (m+s*y)*phi(y), cutoff, 12., 4096)
        quad_test(g, numerical)
        for _ in range(12):
            a = rng.uniform(-1, 1)
            b = rng.random()*L
            logT = rng.uniform(-7*L, 15)
            E = rng.uniform(-L, logT+6*L)
            delta = a+b+E
            le(-1-L, delta)
            le(delta, 1+logT+7*L)
            le(abs(delta)/sqrt(c), (1+abs(logT)+7*L)/sqrt(c))
printed(sqrt(kappa*64), '10.8764')
printed(G(64), '4.3391')
printed(L, '0.6931')
printed(gap(64), '0.3234')
printed(G(64)/8, '0.54238')
printed(L/8, '0.08664')
printed(gap(64)/8, '0.04043')
# Both repeated signs of the spatial vector field at a quarter turn.
def profile(theta):
    theta %= 2*pi
    j = int(theta/(pi/2))
    b = (2*j+1)*pi/4
    return (-1)**j*(cos(theta-b)-cos(pi/4))/sin(pi/4)


for j in range(200):
    angle = j*pi/100
    check(profile(angle+pi/2), -profile(angle))
    check(profile(-angle-pi/2), -profile(-angle))
# Common-denominator imaginary powers and the two modular actions on
# matrix units. Actual marginals on both sides have weights r_i.
for _ in range(80):
    r, p, q = (rng.uniform(.1, .9) for _ in range(3))
    t = rng.uniform(-5, 5)
    R, P, Q = (tuple((s, 1-s)) for s in (r, p, q))
    powit = lambda s: phase(1j*t*log(s))
    for i, j in product(range(2), repeat=2):
        X = log(P[i]/Q[j])
        U = P[i]/R[j]
        B = Q[j]/R[i]
        nabla = R[i]/R[j]
        check(phase(1j*t*X)*powit(B), powit(U)/powit(nabla))
        time = lambda u, v: powit(Q[v]/P[u])
        check(time(i, j)/time(1-i, j), powit(P[1-i]/P[i]))
        check(time(i, j)/time(i, 1-j), powit(Q[j]/Q[1-j]))
        if i == j:
            check(nabla, 1)
    check(sum(R[i]*(P[i]/R[i]) for i in range(2)), 1)
    check(sum(R[i]*(Q[i]/R[i]) for i in range(2)), 1)

# Sections 34.3 and 34.5. Exact convolution on symmetric integer laws.
def convolution_step(old, law):
    out = {}
    for s, ps in old.items():
        for y, py in law.items():
            out[s+y] = out.get(s+y, 0.) + ps*py
    return out


def avg(law, f):
    return fsum(p*f(y) for y, p in law.items())


sign = {-1: .5, 1: .5}
laws = [sign, {-3:.1, -1:.15, 0:.5, 1:.15, 3:.1},
        {-2:.2, -1:.1, 0:.4, 1:.1, 2:.2}]
for law in laws:
    v = avg(law, lambda y: y*y)
    M = avg(law, lambda y: y**4)/v**2
    a = sqrt(2/M)
    check(avg(law, lambda y: y), 0)
    le(1, M)
    psi = lambda t: avg(law, lambda y: cos(t*y/sqrt(v)))
    q = lambda t: max(0., 1-abs(t)/a)
    def triangle(s):
        u = a*s/2
        return a*(sin(u)/u)**2 if u else a
    for s in [0., .1, 1., 7., 15.]:
        num = 2*simpson(lambda t: q(t)*cos(t*s), 0., a)
        quad_test(num, triangle(s))
    dist = {0:1.}
    for k in range(1, 13):
        last = avg(dist, pos)
        dist = convolution_step(dist, law)
        le(last, avg(dist, pos))
        check(avg(dist, lambda y: y*y), k*v)
        if k%2:
            continue
        if k == 4 and law == sign:
            check(dist[4], 1/16)
            check(dist[2], 4/16)
            check(avg(dist, pos), 3/4)
            printed(2*phi(0), '0.797885')
            printed(2*phi(0)-.75, '0.047885')
            printed(2*phi(0)-.75, '0.048')
            check(psi(2*pi), 1.)
        short = sqrt(k*v/(2*pi))-avg(dist, pos)
        le(short, Ce*M*sqrt(v/(pi*k)))
        ratio = sqrt(v/(2*pi))*gamma(k+1)/gamma(k+.5)
        le(avg(dist, pos), ratio)
        le(ratio, sqrt((k+.5)*v/(2*pi)))
        beta = 2*k*simpson(lambda u:(1-u*u)**(k-1), 0., 1.)
        quad_test(sqrt(v/2)/pi*beta, ratio)
        check(gamma(k+1), factorial(k))
        for j in range(61):
            t = a*j/60
            s = psi(t)
            check(s**k, avg(dist, lambda u: cos(t*u/sqrt(v))))
            le(1-t*t/2, s)
            le(s, 1-t*t/2+M*t**4/24)
            le(s, exp(-t*t/4))
            le(s**k-exp(-k*t*t/2), k*M*t**4/24*exp(-k*t*t/4))
        quad_test(simpson(lambda t: t*t*exp(-k*t*t/4), 0, 15, 4096),
                  2*sqrt(pi)/(k**1.5))
        f = lambda t: psi(t)**k
        center = avg(dist, lambda s: triangle(s/sqrt(v)))
        for j in range(1, 6):
            b = a*(j+.5)
            shifted = avg(dist, lambda s: cos(b*s/sqrt(v))*triangle(s/sqrt(v)))
            le(shifted, center)
            mass = simpson(f, j*a, (j+1)*a)
            le(mass, 2*shifted)
            le(mass, 4*sqrt(pi/k))
            num = simpson(lambda t:q(t-b)*f(t), b-a, b)
            num += simpson(lambda t:q(t-b)*f(t), b, b+a)
            quad_test(num, shifted)
        check(4*sqrt(pi/k)*pi**2/6/a**2, pi**2*M*sqrt(pi)/(3*sqrt(k)))
check(cos(pi), -1)
printed(sqrt(4.5/(2*pi)), '0.84628')
printed(sqrt(1.5/(2*pi)), '0.48860')
printed(6*L, '4.159')
printed(sqrt(3/pi), '0.9772')
printed(sqrt(5/pi), '1.2616')
check(avg(sign, pos), .5)
check(avg(convolution_step(sign, sign), pos), .5)
for c in [.1, 1., 1.999, 2., 2.1, 3.5, 4., 7., 64., 100., 1001.]:
    if c < 2:
        B = sqrt(kappa*c)/2-G(c)
        le(0, B)
        check(G(c)+B, sqrt(kappa*c)/2)
        continue
    k = 2*int(c/2)
    d = c/k
    assert k%2 == 0 and 1 <= d < 2
    B = G(c)*(sqrt(1+1/(2*k))-1)
    le(0, B)
    le(B, G(c)/(4*k))
    check(G(c)+B, sqrt((k+.5)*kappa*d/(2*pi)))
    le(gap(c), 2*Ce*sqrt(kappa/pi)/sqrt(c))
    if c == 64:
        printed(B, '0.01692')
        printed(G(c)/(4*k), '0.01695')
    if c == 3.5:
        check(d, 7/4)
        check((G(c)+B)/G(c), sqrt(5)/2)

# Section 34.6. The measured labels are retained in the product.
for n in range(1, 9):
    N = 2**n
    ref = (1/N)**2
    H = sqrt(1/N)/(ref+ref)**.25
    check(N*H**4, N/2)
    check(log((1/N)/ref), n*L)
    for i in range(5):
        p, q = rng.uniform(.2,.8), rng.uniform(.2,.8)
        seed = p*log(p/q)+(1-p)*log((1-p)/(1-q))
        value = 0.
        trace = 0.
        for bits in product((0,1), repeat=n):
            k = sum(bits)
            actual = p**k*(1-p)**(n-k)
            reference = q**k*(1-q)**(n-k)
            value += actual*log(actual/reference)
            trace += exp(-k)
        check(value, n*seed)
        check(trace, (1+exp(-1))**n)
for n in range(1, 151):
    r = n%2
    upper = G(n)*sqrt(1+(r+.5)/n)
    check(upper, sqrt(kappa*(n+r+.5)/(2*pi)))
    if n == 65:
        printed(upper, '4.42301')
        printed(n*L-6*L-upper, '36.47267')
print('Equalities', len(tests), 'largest discrepancy', max(tests), 'tolerance', tol)
print('Quadratures', len(integrals), 'largest discrepancy', max(integrals),
      'tolerance', quad_tol)
print('Bounds', bounds, 'printed values', rounded)
print('PASS', len(tests)+len(integrals)+bounds+rounded, 'scalar comparisons')
