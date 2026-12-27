"""Chapter 26. Natural logarithms. Python 3 standard library only."""
from math import (atan, cos, cosh, exp, fsum, hypot, log, pi, sin, sinh,
                  sqrt, tan, tanh, acosh, asinh)
from cmath import exp as cexp

checks = 0


def close(x, y, eps=1e-10):
    global checks
    assert abs(x-y) <= eps * max(1, abs(x), abs(y)), (x, y, eps)
    checks += 1


def integral(f, length, n=1024):
    """Composite Simpson rule, also for complex f."""
    h = length / n
    return h/3*(f(0)+f(length)
                + sum((2 if i % 2 == 0 else 4)*f(i*h) for i in range(1, n)))


def chord(u, t):
    if u == 0:
        return t
    k = sqrt(abs(u))
    return 2*(sinh if u > 0 else sin)(k*t/2)/k


def slope(u, t):
    if u == 0:
        return 2/t
    k = sqrt(abs(u))
    return k/(tanh if u > 0 else tan)(k*t/2)


def profile(u, length, t):
    return chord(u, t)*chord(u, length-t)/chord(u, length)


def profile_area(u, length):
    return (length*slope(u, length)-2)/u if u else length**2/6


def spatial(u, length, n=10000):
    other = 2*pi-length
    jump = slope(u, length)+slope(u, other)
    m = log(chord(u, length)/chord(u, other))/3
    f = lambda j: 2*jump**2*sin(j*length/2)**2/(3*j*(j*j+u))
    v = fsum(f(j) for j in range(1, n+1))
    tail = jump**2/(3*n*n*min(1, 1+u/(n+1)**2))
    return m, jump, f(1), v, tail


def chart(u, x):
    if u == 0:
        return x, 1.
    k = sqrt(abs(u))
    if u > 0:
        return exp(k*x), k*exp(k*x)
    return tan(k*x/2), k/(2*cos(k*x/2)**2)


def verify_profiles():
    for u in (-1, -.25, 0, .25, 1, 23):
        for length in (pi/2, pi, 3*pi/2):
            other = 2*pi-length
            lo = chart(u, -length/2)[0]
            hi = chart(u, length/2)[0]
            for j in range(17):
                t = length*j/16
                a, b = chart(u, t-length/2)
                close(profile(u, length, t), (a-lo)*(hi-a)/(b*(hi-lo)))
            area = integral(lambda t: profile(u, length, t), length, 4096)
            close(area, profile_area(u, length))
            step = .00001
            if u > -1:
                deriv = log(chord(u+step, length)/chord(u-step, length))
                close(2*deriv/step, area, 1e-9)
            # Calibrate by integrating I by parts from the vacuum.
            def shift(t):
                return profile_area(t-1, length)
            a = (integral(shift, 1+u, 12000)-(1+u)*area)/12
            close(a+(1+u)*area/12,
                  log(chord(u, length)/chord(-1, length))/3, 2e-9)
            if u == -1:
                close(slope(u, length)+slope(u, other), 0)
                continue
            m, jump, first, v, tail = spatial(u, length)
            close(m, -spatial(u, other)[0])
            close(v, spatial(u, other)[3])
            for j in range(1, 7):
                p = integral(lambda t: profile(u, length, t)*cexp(1j*j*t),
                             length, 4096)
                p -= integral(lambda t: profile(u, other, t)
                              *cexp(1j*j*(t+length)), other, 4096)
                close(p*1j*j*(j*j+u), jump*(cexp(1j*j*length)-1), 2e-7)
                if j == 1:
                    close(first, abs(p)**2*(1+u)/6)
            for n in (1, 4, 16, 101):
                _, _, _, lo_v, width = spatial(u, length, n)
                assert lo_v <= v <= lo_v+width
            print('u,L/pi,m/c,J,first/c,v/c,tail/c,H(0,s)/sqrt(c)',
                  u, length/pi, m, jump, first, v, tail, sqrt(v/(2*pi)))
            if u > 0:
                eps = 0.00001
                dist = acosh(1+chord(u, length)**2/(2*eps**2))
                close(dist, 2*asinh(chord(u, length)/(2*eps)))
                close(dist+2*log(eps), 2*log(chord(u, length)), 1e-8)


def printed_values():
    for length, mean, width in [(pi/2, -.598271, 1.280264),
                                (pi, 0, 1.317695),
                                (3*pi/2, .598271, 1.280264)]:
        m, j, first, v, err = spatial(1, length)
        close(m, mean, 5e-7)
        for b in (v, v+err):
            close(sqrt(b), width, 5e-7)
    for u, values in ((1, (2.180663, 1.585097, 1.736319, .525684)),
                      (-.25, (1, 8/9, .924196, .383524)),
                      (23, (9.591669, 2.555558, 3.774160, .775033))):
        m, j, first, v, err = spatial(u, pi)
        close(m, 0)
        for b in (v, v+err):
            for x, y in zip((j, first, b, sqrt(b/(2*pi))), values):
                assert abs(x-y) < .0000005
    close(profile_area(1, pi)/12, .118781, 5e-7)
    close(chord(-.25, pi), 2*sqrt(2))
    close(log(1+sqrt(2))/3, .293791, 5e-7)
    close(log(3)*0.5, .549306, 5e-7)
    close(.5*log(4/3), .143841, 5e-7)
    close(2*log(2)-log(3), log(4/3))
    # Jezouin et al., Eq. (4), in units of pi^2 k_B^2/(6h).
    close(1.06-1, .06)
    close((1.06-1)/.07, 6/7)
    close((1.06-.07), .99)
    close((1.06+.07), 1.13)
    close(1*(1+23)/24, 1)
    close(100*(1+23)/24, 100)


def hill(k, length, perturb, n=12000):
    # Midpoint propagation, using exact constant-coefficient substeps.
    y, dy = 0., 1.
    h = length/n
    for j in range(n):
        r = sqrt(k*k/4+perturb((j+.5)*h))
        a, b = cosh(r*h), sinh(r*h)
        y, dy = a*y+b*dy/r, r*b*y+a*dy
    return y


def vary():
    for a, length in ((0., pi), (.4, 2.3), (pi/2, 3*pi/2)):
        for test in (lambda x: .25, lambda x: sin(x), lambda x: cos(2*x)):
            h = .0003
            plus, minus = (hill(1., length, lambda t: d*h*test(t+a))
                           for d in (1., -1.))
            finite = log(plus/minus)/(2*h)
            predicted = integral(lambda t: profile(1., length, t)*test(t+a),
                                 length, 4096)
            close(finite, predicted, 2e-7)


def finite_tables():
    for p in (.25, .4, .5, .84):
        for q in (.19, .5, .82):
            for r in (0., .25, .5, .75, 1.):
                rows = [(p, q, r), (1-p, 1-q, 1-r)]
                I = sum(z*log(z/x) for x, y, z in rows if z)
                soft = sum(z*log(1+y/x) for x, y, z in rows)
                pos = sum(z*max(0, log(y/x)) for x, y, z in rows)
                ta = sum(z*z/x for x, y, z in rows if x >= y)
                tb = sum(z*z/y for x, y, z in rows if x < y)
                assert pos-1e-12 <= soft <= I+log(2)+1e-12
                K = ta**.25+tb**.25
                assert I <= pos+4*log(K)+1e-12
                for t in (0, .2, 1.2):
                    for a in (0., .125, .25):
                        w = complex(a, t)
                        upper = sum(z*cexp(w*log(z/max(x, y)))
                                    for x, y, z in rows if z)
                        lower = sum(z*cexp(w*log((x+y)/z))*x/(x+y)
                                    + z*cexp(w*log((x+y)/z))*y/(x+y)
                                    for x, y, z in rows if z)
                        assert abs(upper) <= K**(4*a)+1e-12
                        assert abs(lower) <= 2**a+1e-12


def teaching_examples():
    close(chord(1, pi/2), 1.737342, 5e-7)
    close(chord(1, 3*pi/2), 10.455944, 5e-7)
    for u, limit in [(1, 1.59e-8), (-.25, 3.34e-9), (23, 3.07e-7)]:
        _, _, first, total, tail = spatial(u, pi)
        assert tail < limit
        for variance in (total, total+tail):
            if u == 1:
                close(first/variance, .913, .0005)
            if u == 23:
                close(sqrt(variance), 1.94, .005/1.94)
                close(10*sqrt(variance/(2*pi)), 7.75033, 5e-6/7.75033)
    close(profile_area(1, pi)/24, .05939, 5e-6)
    close(.5**2/.75, 1/3)
    close((1/.75)/(.5**2/.75), 4)
    close(log(1+exp(0))-log(2), 0)
    close(4*log(1**.25+0**.25), 0)


def damping():
    # Fourier normalization and the signed cancellation in the second pass.
    for r in (1.125, 2, 5):
        for v in (-1.25, -.3, 0, .11, 1.):
            kernel = integral(lambda t: exp(-t*t/(2*r*r))*cos(t*v), 10*r)/pi
            close(kernel, r*exp(-.5*(r*v)**2)/sqrt(2*pi))
    for b in (.4, .125, .02, .001):
        for t in (.0, b, b**.5, .5, 1):
            pair = -1j*t/(b+1j*t)**2+1j*t/(b-1j*t)**2
            close(pair, -4*b*t*t/(b*b+t*t)**2)
        # t = b tan(theta) removes the narrow scale b near zero.
        pair_int = integral(lambda a: -4*sin(a)**2, atan(1/b))
        close(pair_int, -2*atan(1/b)+2*b/(1+b*b))
        assert abs(pair_int) <= pi
        # A finite shift to the right crosses no pole. Check both vertical
        # integrals and the horizontal connectors with complex quadrature.
        for w in (-2, 0, .25, 1.4):
            def J(z):
                return cexp(z*w)/(b+z)**2
            high = 4
            right = .125
            def vertical(x):
                def density(a):
                    t = (b+x)*sinh(a)
                    return 2*J(x+1j*t).real*(b+x)*cosh(a)
                return integral(density, asinh(high/(b+x)), 8192)
            horiz = integral(lambda x: J(x+1j*high)-J(x-1j*high), right)
            close(1j*(vertical(right)-vertical(0)), horiz, 1e-7)


if __name__ == '__main__':
    verify_profiles()
    printed_values()
    vary()
    finite_tables()
    teaching_examples()
    damping()
    print('Chapter 26:', checks, 'numerical comparisons and additional inequalities')
