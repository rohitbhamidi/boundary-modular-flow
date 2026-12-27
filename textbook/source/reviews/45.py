"""Chapter 45. Python 3, standard library only."""
import cmath
from functools import lru_cache
from itertools import permutations, product
from math import (cos, exp, factorial, fsum, gcd, isclose, log, log1p, pi,
                  prod, sin, sqrt)

checks = 0


def check(ok):
    global checks
    assert ok
    checks += 1


def near(x, y, eps=3.e-11):
    check(isclose(x, y, rel_tol=eps, abs_tol=eps))


def printed(x, digits):
    check(f"{x:.{len(digits.split('.')[1])}f}" == digits)


def K(x):
    # Integrate in angle. All test points are well away from x = 1.
    n = 2048
    return pi/(2*n)*fsum(1/sqrt(1-x*sin(pi*(i+.5)/(2*n))**2)
                          for i in range(n))


k = pi/12


def channel(y):
    x = 1/(1+exp(-y))
    r = K(1-x)/K(x)
    t = max(r, 1/r)
    U = k*t-log(256*(1-x)/x**2)/24
    s = (log(1+x**.25+(1-x)**.25)-2*log(2)/3
         -log(x*(1-x))/12-k*t)
    return x, r, t, U, s


def root(R):
    a, b = 0., 3.
    check(channel(a)[4] > R > channel(b)[4])
    for _ in range(54):
        t = (a+b)/2
        if channel(t)[4] < R:
            b = t
        else:
            a = t
    return (a+b)/2


@lru_cache(maxsize=None)
def ising(tau):
    # Full shifted Ising trace. Use the three characters directly.
    # At half-integral spins the signs of the two NS products differ.
    # Absolute values of the characters are unchanged by overall phase.
    z = tau
    check(z.imag > 0)
    for _ in range(100):
        z -= round(z.real)
        if abs(z) >= 1-1.e-14:
            break
        z = -1/z
    check(z.imag > .866)
    def q(a):
        return cmath.exp(2j*pi*z*a)
    plus = prod(1+q(n-.5) for n in range(1, 16))
    minus = prod(1-q(n-.5) for n in range(1, 16))
    ramond = prod(1+q(n) for n in range(1, 16))
    return ((abs(plus+minus)**2+abs(plus-minus)**2)*exp(k*z.imag)/4
            +abs(ramond)**2*exp(-2*k*z.imag))


kap = log(2**.25+2**(-.5))-k
printed(kap, "0.378112559392")
near(channel(0)[4], kap)
near(channel(0)[3], k-3*log(2)/8)
for R, digits in [(.30,"1.3105965573"), (.34,"0.6349490873"), (.37,"0.1354358682")]:
    y = root(R)
    printed(y, digits)
    near(channel(y)[4], R)
    check(channel(y-.001)[4] > R > channel(y+.001)[4])

for j in range(-60, 61):
    y = j/10
    x, r, t, U, s = channel(y)
    xc, rc, tc, Uc, sc = channel(-y)
    near(x+xc, 1)
    near(r*rc, 1)
    near(t, tc)
    near(s, sc)
    near(U-Uc, y/8)
    near(s, log(ising(1j*t))-k*t)
    near(ising(1j*r), ising(1j*t))
    if j > 0:
        check(s < channel(y-.05)[4])
    for R in (.05, .3, .34, .37, kap, .4, 1.):
        v = k*(t-r)
        w = log(ising(1j*r))-k*r
        near(w, s+v)
        near(k*t+max(s-R, 0)-k*r-max(w-R, 0), min(v, max(R-s, 0)))
        if j>0 and R>kap:
            check(min(v, max(R-s, 0)) > 0)


def compose(g, h):
    return tuple(g[i] for i in h)


def wreath(b, m):
    for order in permutations(range(b)):
        for rot in product(range(m), repeat=b):
            yield tuple(order[i]*m+(j+rot[i])%m for i in range(b) for j in range(m))


def cover(g, h, tau):
    # The spatial cycle through a point is a list of sheet indices.
    # Count temporal traversals until the list repeats as a set.
    remaining = set(range(len(g)))
    val = 1
    while remaining:
        a = min(remaining)
        cycle = [a]
        while g[cycle[-1]] != a:
            cycle.append(g[cycle[-1]])
        b = a
        u = 0
        while True:
            row = []
            q = b
            for _ in cycle:
                row.append(q)
                q = g[q]
            check(set(row) <= remaining)
            remaining.difference_update(row)
            b = h[b]
            u += 1
            if b in cycle:
                break
        val *= ising((u*tau+cycle.index(b))/len(cycle))
    return val


def direct(group, tau):
    return fsum(cover(g, h, tau) for g in group for h in group
                if compose(g, h) == compose(h, g))/len(group)


@lru_cache(maxsize=None)
def cyclic(m, tau):
    # Arithmetic description of the same covering for a cyclic group.
    terms = []
    for a, h in product(range(m), repeat=2):
        count = gcd(a, m)
        d = m//count
        orbits = gcd(h, count)
        u = count//orbits
        v = next(p for p in range(d) if (a*p-u*h)%m == 0)
        terms.append(ising((u*tau+v)/d)**orbits)
    return fsum(terms)/m


def projected(m, r):
    return fsum(ising(1j*r*m/gcd(a,m))**gcd(a,m) for a in range(m))/m


def two_stage(b, m, r, full=True):
    terms = [0.]
    out = [1.]
    for j in range(1, b+1):
        if full:
            B = fsum(cyclic(m, (v+1j*(j//d)*r)/d)
                     for d in range(1, j+1) if j%d==0 for v in range(d))
        else:
            B = projected(m, j*r)
        terms.append(B)
        out.append(fsum(terms[q]*out[j-q] for q in range(1,j+1))/j)
    return out[-1]


for b,m in [(1,2), (1,4), (2,2), (2,3), (3,2)]:
    group = tuple(wreath(b,m))
    check(len(set(group)) == factorial(b)*m**b)
    g = tuple(range(b*m))
    for r in (.56, 1., 1.31):
        Z = direct(group, 1j*r)
        inv = fsum(cover(g, h, 1j*r) for h in group)/len(group)
        near(Z, two_stage(b, m, r))
        near(inv, two_stage(b, m, r, False))
        near(Z, two_stage(b, m, 1/r))
        check(Z >= inv)
    for q in range(1, m+1):
        if m%q == 0:
            # Refinement uses the residue modulo q as the subrow.
            def reindex(i):
                row,j = divmod(i,m)
                return (q*row+j%q)*(m//q)+j//q
            for h in group:
                rows = [[] for _ in range(b*q)]
                for i in range(b*m):
                    a,j = divmod(reindex(i),m//q)
                    z,w = divmod(reindex(h[i]),m//q)
                    rows[a].append((z,(w-j)%(m//q)))
                check(all(len(set(row))==1 for row in rows))
                check(len(set(row[0][0] for row in rows)) == b*q)

for r in (.55, .88, 1., 1.2, 1.6):
    t = max(r,1/r)
    for b in (2,4,7,10):
        for m in (2,3,5,8):
            for full, h in [(True,t), (False,r)]:
                S = log(ising(1j*h))-k*h
                logZ = log(two_stage(b,m,h,full))-b*m*k*h
                top = b*max(m*S-log(b), 0)
                check(logZ >= top-b*log(m)-1.e-11)
                check(logZ <= top+2*b*log(m)+(b/m)/(1-1/m**2)**2)

# Noncentral inverse-pair proposal with a transposition in S3.
g = (1,0,2)
h = (0,2,1)
check(compose(compose(h,g),h) != g)
check(compose(g,g)==(0,1,2))
check(compose(compose(compose(h,g),h),g)!=(0,1,2))

# Explicit deletion example in the original channel.
x,r,t,U,s = channel(1)
for number, expected in [(x,"0.73106"), (r,"0.79861"), (t,"1.25217"),
                         (U,"0.12538"), (s,"0.31823"), (k*(t-r),"0.11874"),
                         (min(k*(t-r), .4-s),"0.08177"),
                         (channel(0)[3],"0.00186920")]:
    printed(number, expected)

# Experimental parity as a purity under the two-copy assumptions.
# Islam et al. Fig. 3b and accompanying discussion. Endpoints here
# are direct transformations of the reported range.
for p, expected in [(0.9,"0.10536"), (.94,"0.06188"), (.86,"0.15082")]:
    printed(-log(p), expected)

# Keep the energy convention fixed in the two comparisons.
printed(cyclic(2, 1j)*exp(-2*k), "2.834668")
printed(projected(2, 1)*exp(-2*k), "1.669052")
printed(kap-.3, "0.07811")
check(kap < .4 < .6)
printed(log(ising(1j*r))-k*r, "0.43697")
printed(s+k*(t-r)-.4, "0.03697")
printed(log(.94/.90), "0.04349")
printed(log(.90/.86), "0.04546")
near((1-.9)/2, .05)
near(.04/2, .02)

from math import ceil
for m in range(2, 81):
    near(1+2**m*exp(-m*log(2)), 2)
    for a in (-1,1):
        B = exp(m*kap+a*sqrt(m))
        u = log(ceil(B))
        check(-1.e-13 <= u-log(B) <= 1/B+1.e-13)
        near(max(0, m*kap-u)/sqrt(m),
             max(0, -a-(u-log(B))/sqrt(m)))
    for b in (2,3,10,ceil(exp(.30*m+sqrt(m)))):
        z = m**(-2)*min(1,b*exp(-m*kap))
        near(-log(z), 2*log(m)+max(m*kap-log(b),0))
        check(z*m*exp(m*kap)/(1-z)**2 <= 16*b/(9*m)+1.e-13)
        check(abs(max(kap-log(b)/m,0)-max(kap-.30,0)) <=
              abs(.30-log(b)/m)+1.e-13)
        for q in (2,3,6):
            near(log(b*q)/(m/q), q*(log(b)/m+log(q)/m))
            check(max(0,kap-log(b*q)/(m/q)) <= max(0,kap-log(b)/m))

# Count zero-total-shift outer cycles by enumeration.
check(len(set(wreath(3,3))) == 162)
check(factorial(3)**3*3 == 648)
for b,m in [(3,2), (3,3), (4,2), (5,3)]:
    for l in range(2,b+1):
        cnt = sum(c[0] == min(c) and sum(r)%m == 0
                  for c in permutations(range(b), l)
                  for r in product(range(m), repeat=l))
        check(cnt == factorial(b)//factorial(b-l)//l*m**(l-1))
        if l == b:
            check(cnt*b*m == factorial(b)*m**b)

# Two independent permutations of the same two-element subset.
from collections import Counter
for n in (3,4):
    perm = list(permutations(range(n)))
    counts = Counter((tuple(sorted(a[:2])),tuple(sorted(b[:2])))
                     for a,b in product(perm,repeat=2))
    K0 = n*(n-1)//2
    check(len(counts)==K0**2)
    near(sum(u for (a,b),u in counts.items() if a==b)/len(perm)**2, 1/K0)
    dist = fsum(((a==b)/K0-u/len(perm)**2)**2 for (a,b),u in counts.items())
    near(dist, (K0-1)/K0**2)
    if n==4:
        near(dist, 5/36)

cat = fsum((-1)**i/(2*i+1)**2 for i in range(10000))
printed(pi/6-4*cat/(3*pi), "0.134851")
printed(2*exp(-10), "0.00009080")
printed(2*exp(10), "44052.93")
printed(18+2*log(200), "28.60")
near(2*exp(-log(200))+.01, .02)
printed(log(1.e6), "13.82")
printed(sqrt(5.e5), "707.11")
for m in range(6,241,6):
    for j in range(m):
        sub,a = divmod(j,2)
        row,c = divmod(sub,3)
        check(divmod(j,6) == (row,2*c+a))
for d in (.1,1.,2.,100.):
    def centers(z):
        return max(z,0)
    def edges(z):
        return (max(z-d,0)+max(z+d,0))/2
    near(centers(-d/2),0)
    near(edges(-d/2),d/4)
    for F in (centers,edges):
        near(F(0)-2*F(-d)+F(-2*d),F(0))

print(checks, "checks passed")
