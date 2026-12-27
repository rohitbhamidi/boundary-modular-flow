"""Chapter 36. Python 3, no packages. Natural logarithms and one-ray charge."""
from cmath import exp as cexp
from math import (acosh, cos, cosh, tan, tanh, asin, asinh, atan, exp, fsum, isclose, log,
                  pi, prod, sin, sinh, sqrt)


def close(x, y, tol=2e-11):
    assert isclose(x, y, rel_tol=tol, abs_tol=tol), (x, y)


def integral(f, a, b, n=4096):
    h = (b-a)/n
    return h*(f(a)+f(b)+fsum((4 if i%2 else 2)*f(a+i*h)
                              for i in range(1, n)))/3


cat = integral(lambda u: asinh(sin(u)), 0, pi/2)
close(cat, integral(lambda x: atan(x)/x if x else 1, 0, 1))
alpha = 4*cat/(3*pi)
rate = pi/6-alpha
replica = pi/6-3*log(2)/4
assert 3.14/6 > 3*.694/4 and .13485 < rate < .13486
close(replica, pi/6-log(2**9)/12)
print("Catalan, subtraction, rates", cat, alpha, rate, replica)


def domain(t):
    """Full modular invariant f(t) is unchanged by each move."""
    for _ in range(80):
        t -= round(t.real)
        if abs(t) >= 1-1e-14:
            return t
        t = -1/t
    raise ValueError(t)


def reduced(t, seed, length=14):
    """Return log f(t), keeping the vacuum exponent separate."""
    t = domain(t)
    assert t.imag >= sqrt(3)/2-1e-12
    q = cexp(2j*pi*t)
    D = prod(1-q**j for j in range(1, length+1))
    if seed == .5:
        a = 2*cexp(.25j*pi*t)*sum(q**(j*(j+1)//2)
                                     for j in range(length))
        b = 1+2*sum(cexp(1j*pi*t*j*j) for j in range(1, length))
        d = 1+2*sum((-1)**j*cexp(1j*pi*t*j*j)
                    for j in range(1, length))
        return pi*t.imag/12+log((abs(a)+abs(b)+abs(d))/(2*abs(D)))
    assert seed == 24
    E4 = 1+240*sum(j**3*q**j/(1-q**j) for j in range(1, length+1))
    qJ = E4**3/D**24-744*q
    return 4*pi*t.imag+2*log(abs(qJ))


def traces(seed, N, y=1):
    """z_n(y)=Z_n(y) exp(-lambda n), including every projected cycle."""
    lam = pi*seed/6
    h = [0]
    z = [1]
    for j in range(1, N+1):
        h.append(fsum(exp(reduced((r+1j*(j//d)*y)/d, seed)-lam*j)
                      for d in range(1, j+1) if j%d == 0
                      for r in range(d)))
        z.append(fsum(h[k]*z[j-k] for k in range(1, j+1))/j)
    return z


close(exp(reduced(1j,.5)), 2**(-.5)+2**.25)
close(exp(reduced(1j,24)), 984**2)
for s in (.5, 24):
    for t in (1j, .5+.3j, .37+.83j):
        close(reduced(t,s), reduced(-1/t,s,22))
    z = traces(s, 12)
    f = lambda t: exp(reduced(t,s))
    block = (f(1j)**2+f(2j)+f(.5j)+f(.5+.5j))/2
    close(z[2]*exp(pi*s/3), block)
    for N in (1, 2, 12):
        c = s*N
        square = rate*c+log(z[N])
        two = replica*c+log(z[N])
        close(square-two, c*(.75*log(2)-alpha))
        old = square+5*log(2)+sqrt(4*c*log(2)/(3*pi))
        if c >= 2:
            k = 2*int(c/2)
            G = sqrt(4*c*log(2)/(3*pi))
            old += G*(sqrt(1+1/(2*k))-1)
        else:
            old = None  # outside the stated range of the earlier ceiling
        if N == 12:
            assert old < (9.834 if s == .5 else 55.346)
            assert square < (4.985 if s == .5 else 42.667)
            assert round(two, 3) == (4.198 if s == .5 else 4.906)
        print("seed, N, z, log F0, log(F0/2), second replica, earlier bound",
              s, N, z[N], square, square-log(2), two, old)


def period(t):
    d = sqrt(sin(4*pi*t))
    return asin(d)/asinh(d)


close((1-period(1e-6))/1e-6, -4*pi/3, 1e-5)
close(sinh(pi/6)/(pi/6), 1.0463230615, 1e-10)
for delta in (.02, .1, .25):
    # Changing variables to a fixed support avoids missing a narrow band.
    J = 18*delta/pi**2*integral(lambda t: (1-t*t)**12, 0, 1)
    close(J, 18*delta/pi**2*prod(2*i/(2*i+1) for i in range(1,13)))
    print("delta, retained fraction, lower rate", delta, J, rate-delta/2)

for n in (2,3,6):
    # Diagonal Schmidt pairs across AC : BD, mixed with a uniform table.
    for t in (0., .02, .3, 1.):
        probs = [t/n**2+((1-t)/n if i==j else 0)
                 for i in range(n) for j in range(n)]
        F = n**2*fsum(p*p for p in probs)
        I = fsum(p*log(p*n**2) for p in probs if p)
        assert I <= log(F)+1e-12
        if not t:
            close(I, log(n))
            close(F, n)
        if n == 2:
            print("mix, ordinary, log F0",t,I,log(F))
print("ten-ion purity, central and endpoints",
      [-log(x) for x in (.74,.81,.67)])
close(log(256/16), 4*log(2))
for seed in (.5,24):
    close(log(256*seed)-log(16*seed),4*log(2))

m, i = traces(24, 12)[12], traces(.5, 12)[12]
slope, numerator = 282*replica, log(m/i)
assert [round(d, 6) for d in (slope, numerator, slope+numerator)] == [
    1.054226, -.345860, .708366]
print("replica gap, contribution of slope, finite numerator",
      slope+numerator, slope, numerator)

for c0 in (.5, 24):
    for d in range(1, 41):
        for h, hb in ((0, 0), (2*d, d), (d+1/16, 1/16)):
            l, r = (h-c0/24)/d, (hb-c0/24)/d
            close(l+r, (h+hb-c0/12)/d)
            close(l+r+d*c0/12, (h+hb)/d+c0*(d-1/d)/12)
            close(l-r, round(l-r))


def angles(x, theta):
    """Period and both theta derivatives, using the real formulas on each side."""
    s, t = sin(theta), cos(theta)
    q = x-s*s
    w = log(x/(1-x))/2
    if abs(q) < 1e-13:
        return sqrt((1-x)/x), -1/(3*x), -8*w/pi**2
    d = sqrt(abs(q))
    if q > 0:
        phi, k = asin(min(1, d/sqrt(x))), asinh(d/sqrt(1-x))
        a, b = k/tanh(k), phi/tan(phi)
    else:
        phi, k = asinh(d/sqrt(x)), asin(min(1, d/sqrt(1-x)))
        a, b = k/tan(k), phi/tanh(phi)
        d = -d  # three imaginary factors below, one above
    return phi/k, (phi*s-k*t)/(d*k*k), 4*(a-b-2*w)/pi**2


xmin = cosh(pi/2)**-2
worst = [0., 0., 0.]
for j in range(101):
    x = xmin+(.5-xmin)*j/100
    close(angles(x, 0)[0], pi/(2*acosh(1/sqrt(1-x))), 3e-8)
    close(angles(x, pi/2)[0], 2*acosh(1/sqrt(x))/pi, 3e-8)
    for k in range(1, 100):
        t = k*pi/200
        z, dz, de = angles(x, t)
        h = 1e-5
        close(dz, (angles(x,t+h)[0]-angles(x,t-h)[0])/(2*h), 5e-8)
        worst[0], worst[1] = max(worst[0], abs(dz)), max(worst[1], abs(de))
    low, high = 0., .25
    for _ in range(45):
        mid = (low+high)/2
        if angles(x, 2*pi*mid)[0] > 1:
            low = mid
        else:
            high = mid
    close(angles(x, 2*pi*mid)[0], 1, 3e-8)
    for c in (8, 10, 20, 36):
        eta = c**-2
        clipped = max(eta, min(mid, .25-eta))
        change = abs(angles(x, 2*pi*clipped)[0]-1)
        assert change < 20*eta
        worst[2] = max(worst[2], change/eta)
        if j == 0:
            close(asinh(1/eta), log((1+sqrt(1+eta*eta))/eta))
print("sample maxima of period and exponent derivatives, scaled clipping error",
      worst)
print("PASS. Thermal values check the bounds. The weighted norm itself is not evaluated at finite rank.")
