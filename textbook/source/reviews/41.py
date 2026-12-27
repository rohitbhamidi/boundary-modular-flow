"""Numerical appendix to Chapter 41. Run with Python 3, standard library only."""
from math import (acosh, cosh, exp, factorial, fsum, isclose, log, log1p,
                  pi, prod, sinh, sqrt)
from random import Random

tests = 0


def close(a, b):
    global tests
    assert isclose(a, b, rel_tol=2e-10, abs_tol=2e-11), (a, b)
    tests += 1


def hinge(y, z):
    return max(y - z, 0.)


def threshold_tests():
    b = log(2)
    trial = lambda y: .5*(hinge(y, -b)+hinge(y, b))
    for y, value in [(-2*b, 0), (0, b/2), (2*b, 2*b)]:
        close(trial(y), value)
    close(2*trial(0), log(2))
    close(trial(0) - log(2), -b/2)
    # Figure 41.1, x pixels per b = 125 and vertical pixels per b = 115.
    for step, pixel in [(-2, (74, 261)), (-1, (199, 261)),
                        (0, (324, 203.5)), (1, (449, 146)), (2, (574, 31))]:
        close(324+125*step, pixel[0])
        close(261-115*trial(step*b)/b, pixel[1])
    for u, v, odds in [(0, 2, 1), (.5, 2, 2), (0, 3, 2), (.5, 3, 4)]:
        x = (v-1)/(v-u)
        close(x/(1-x), odds)
    close(2/.25, 8)
    close(1/.25, 4)
    close(log(8)-log(4), log(2))
    law = [-b, 0., b]
    close(sum(z < 0 for z in law)/3, 1/3)
    close(sum(z <= 0 for z in law)/3, 2/3)
    close(sum(-b < z < b for z in law)/3, 1/3)
    close(sum(hinge(0., z) for z in law), b)
    rng = Random(411)
    for _ in range(1600):
        y = rng.uniform(-7, 7)
        h, k = rng.random()*4, rng.random()*4
        z = rng.choice(law)
        a = rng.random()*2
        close(sum(hinge(y, u) for u in law), 2*trial(y)+max(y, 0))
        close(trial(y)-trial(-y), y)
        delta = hinge(y+h+k, z)-hinge(y+k, z)-hinge(y+h, z)+hinge(y, z)
        close(delta, max(0, min(h,z-y)-max(0,z-y-k)))
        close(max(abs(z)-a, 0), hinge(-a,z)+hinge(-a,-z))
        g = log1p(exp(y))
        x = exp(y-g)
        p = rng.random()
        h2 = -p*log(p)-(1-p)*log1p(-p)
        kl = p*log(p/x)+(1-p)*log((1-p)/(1-x))
        close(h2+kl, g-p*y)
        # The lower envelope over the two knots gives the intercept.
        def intercept(p):
            return min(p*b, (1-p)*b)
        close(trial(y), max(y*p+intercept(p) for p in (0,.5,1)))
    for n in range(1, 601):
        close(n*(1/(2*n)), .5)
        if n >= 4:
            assert log(factorial(n)) >= n*log(n)/6
    print(tests, 'threshold identities and geometric readings')


def heat_tests():
    close(acosh(sqrt(2)), log(1+sqrt(2)))
    close(4*.25/1.25**2, 16/25)
    close(1+2*exp(-2*log(4)), 9/8)
    close(4*(1/3)/(1+1/3)**2, .75)
    close(exp(-2*log(3)), 1/9)
    x0 = cosh(pi/2)**-2
    close(4*acosh(1/sqrt(x0)), 2*pi)
    close(log(x0/(1-x0)), -2*log(sinh(pi/2)))
    assert x0 < .5
    # Ising vacuum and energy sum, as integer and half-integer occupations.
    beta = 4*log(1+sqrt(2))
    q = exp(-beta)
    a = prod(1+q**(i+.5) for i in range(100))
    b = prod(1-q**(i+.5) for i in range(100))
    c = prod(1+q**i for i in range(1,101))
    trace = (a*a+b*b)/2 + q**(1/8)*c*c
    r = sqrt(q)
    u = q**(1/8)
    t = r*q/(1-q)
    h = q/(1-q)
    even, odd = t*t/(1-t), t/(1-t)
    e0, e1 = even+r*odd, odd+r*even
    upper = 1+q+u+e0*(2+e0)+e1*(2*r+e1)+u*((1-h)**(-2)-1)
    assert 1+q+u < trace < upper < 1.7183
    assert log(trace) < log(2)
    print('Ising trace at the tie', trace)
    for i in range(1, 901):
        r = i/901
        x = 4*r/(1+r)**2
        beta = 4*acosh(1/sqrt(x))
        close(exp(-beta), r*r)
        close(x/(1+sqrt(1-x))**2, r)
        assert (x < x0) == (beta > 2*pi)
    for t in (1., 1.1, 3., 8.):
        for j in range(2, 31):
            for d in range(2, j+1):
                if j%d:
                    continue
                u = j//d
                for v in range(d):
                    if (u, v) == (1, 0):
                        continue
                    for h in range(-3,4):
                        for k in range(-3,4):
                            if h or k:
                                height = j*t/((h*v+k*d)**2+(h*u*t)**2)
                                assert height <= j*t/2
    # The two sample poles via n Z_n = sum B_j Z_{n-j}.
    seq = [1.]
    for n in range(1, 151):
        seq.append((2*fsum(seq)+seq[-1])/n)
        close(seq[-1], fsum((n+1-i)/factorial(i) for i in range(n+1)))
    close(seq[2], 11/2)
    close(seq[-1]/150, exp(1))
    # The two operations are odd in one leg and even under joint exchange.
    for x in (-1, 0, 1):
        for y in (-1, 0, 1):
            close((-x)*(-y), x*y)
            close((-x)*y, -x*y)
    for beta in (.5, 1., 2., 3., 9.):
        w = [exp(-beta*d) for d in (.125,1,2,2,3,3)]
        K = -log(prod(1-z for z in w))
        close(K, fsum(fsum(z**m for z in w)/m for m in range(1,1001)))
        assert sum(w) <= K <= sum(w)/(1-max(w))
    x = 1.e-7
    q = (x/(1+sqrt(1-x))**2)**2
    assert abs(-2*log1p(-q*q)/x**4-1/128) < 3.e-9
    assert 2/4**4 == 1/128 > 1/630
    print(tests, 'checks through the determinant')


threshold_tests()
heat_tests()


def check_displacement41():
    from math import log, sqrt, exp, cos, sin, cosh, sinh, pi, isclose
    from cmath import exp as cexp
    def close(z,w):
        assert abs(z-w) < 2.e-8
    def printed(x,y):
        assert format(x, '.'+str(len(y.split('.')[1]))+'f') == y
    close(1-.944,.056)
    for v,word in [(.944,'0.23834'),(.960,'0.20102'),(.928,'0.27082')]:
        printed(sqrt(2-2*sqrt(v)),word)
    for v in (4,4j):
        M = [[x/sqrt(30) for x in row] for row in ((1,2),(3,v))]
        def dot(x,y):
            return sum(a.conjugate()*b for a,b in zip(x,y))
        rho = [[dot(y,x) for y in M] for x in M]
        discrim = sqrt((rho[0][0].real-rho[1][1].real)**2+4*abs(rho[0][1])**2)
        close((15*discrim)**2,221 if v==4 else 173)
        p = [sum(abs(x)**2 for x in row)**2 for row in M]
        q = [sum(abs(x)**2 for x in col)**2 for col in zip(*M)]
        for z,w in zip(p+q,[1/36,25/36,4/36,16/36]):
            close(z,w)
        lo,hi = (1-discrim)/2,(1+discrim)/2
        data = []
        for i in range(2):
            for j in range(2):
                r = sum(rho[i][k]*M[k][j] for k in range(2))
                x = M[i][j]
                for lam,other in ((lo,hi),(hi,lo)):
                    a = x.conjugate()*(r-other*x)/(lam-other)
                    data.append((a,log(2*lam/(p[i]+q[j]))))
        assert len(set(round(t,10) for a,t in data))==8
        close(sum(a for a,t in data),1)
        a = data[0][0]
        if v==4:
            printed(a.real,'-0.009119')
        else:
            printed(a.real,'0.017934')
            printed(a.imag,'0.030411')
        # Direct boundary quadratures against the logarithmic derivative.
        slope = sum(a*t for a,t in data)
        def defect(u,t):
            return 1-sum(a.conjugate()*cexp(-(u+1j*t)*ell)
                         for a,ell in data).real
        dt=.002
        near = far = 0.
        for k in range(-2800,2800):
            t = (k+.5)*dt
            near += pi*dt*defect(0,t)/sinh(pi*t)**2
            far += pi*dt*defect(.5,t)/cosh(pi*t)**2
        assert 0 <= far <= 4 and near >= 0
        close(slope,near+far)
        info = hi*log(hi)+lo*log(lo)
        residual = info-sum(abs(M[i][j])**2*log(p[i]+q[j])
                            for i in range(2) for j in range(2))
        close(slope,residual+log(2))
    close(log(2)-log(1.25),log(8/5))
    print('Photon distances, complex weights and both boundary integrals agree.')


check_displacement41()


def check_profiles41():
    from math import log, pi, cos, sin, sqrt
    from cmath import exp
    from itertools import combinations
    def near(x,y):
        assert abs(x-y) < 2.e-11
    def f(i,j,u):
        return max(0,(u-i)*(j-u)/(j-i))
    def profiles(a,b,d,e,u):
        base = f(b,d,u)+f(a,e,u)
        return f(a,d,u)+f(b,e,u)-base, f(a,b,u)+f(d,e,u)-base
    for u,F,H in [(.5,-1/24,-1/6),(1.5,-.25,-1)]:
        v,w = profiles(0,1,2,3,u)
        near(v,F)
        near(w,H)
    near(-log(.75),log(4/3))
    near(log(1/sqrt(2)),-.5*log(2))
    def s(i,j):
        return log((j-i)/sqrt((1+i*i)*(1+j*j)))
    n = 0
    for a,b,d,e in combinations(range(-6,7),4):
        x = (b-a)*(e-d)/((d-a)*(e-b))
        gap = s(b,d)+s(a,e)
        near(s(a,d)+s(b,e)-gap,-log(1-x))
        near(s(a,b)+s(d,e)-gap,log(x/(1-x)))
        for t in range(-14,15):
            F,H = profiles(a,b,d,e,t/2)
            near(F,x*H)
            n += 1
    # Angular interval (-h,h). Direct Fourier integral of the cosine.
    for h in (.45,pi/2,1.87):
        def c(j):
            return sin(j*h)/j
        v = 0.
        for j in range(2,8193):
            b = ((c(j-1)+c(j+1))/2-cos(h)*c(j))/(pi*sin(h))
            lead = -(exp(-1j*j*h)+exp(1j*j*h))/(2*pi*j*j)
            assert j**3*abs(b-lead)<4
            v += (2*pi)**2*(j**3-j)*b*b/12
            if j==2048:
                start = v
        assert abs(v-start-log(4)/6)<.001
    print(n,'profile checks and three stress cutoffs agree.')


check_profiles41()
