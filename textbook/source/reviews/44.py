"""Chapter 44. Python 3, standard library only."""
from itertools import product, permutations
from math import (exp, factorial, fsum, hypot, isclose, log, log1p, log2, sqrt,
                  sin, cos, ceil)
from random import Random

checks = 0


def check(ok):
    global checks
    assert ok
    checks += 1


def near(a, b, eps=2.e-11):
    check(isclose(a, b, abs_tol=eps, rel_tol=eps))


def shown(value, digits):
    check(f"{value:.{len(digits.split('.')[1])}f}" == digits)


def mean(values):
    a = tuple(values)
    return fsum(a)/len(a)


# The matched bit and the unrelated bit with a hidden swap.
pairs = [(u, (u, v)[::step]) for u, v in product(range(2), repeat=2)
         for step in (-1, 1)]
info = mean(log(2*pairs.count((u, w))/sum(z == w for _, z in pairs))
            for u, w in pairs)
near(info, .5*log(2))
shown(info, "0.34657")
shown(log(3**2*factorial(2))/6, "0.48173")
shown(log(2)/3, "0.23105")

# Two noisy bits. The first term is the likelihood of an equal pair.
def moment(s):
    return log(.75*1.5**s+.25*.5**s)


D = .75*log(1.5)+.25*log(.5)
V = .75*.25*log(3)**2
shown(D, "0.13081")
near(exp(moment(1)), 1.25)
near((moment(1.e-5)-moment(-1.e-5))/2.e-5, D)


def rate(R):
    # Choose the maximizer by the probability of equality under the tilt.
    a = (R+log(2))/log(3)
    s = 1 if a >= 1 else min(1., max(0., log(a/(3*(1-a)))/log(3)))
    return s*R-moment(s)


for R in (D+.0001, .16, .2, .28, .3, .6):
    E = rate(R)
    check(E > 0)
    for k in range(5001):
        s = k/5000
        check(E+1.e-12 >= s*R-moment(s))
near(rate(D+1.e-5)*2*V/1.e-10, 1, 5.e-5)

# Enumerate every placement and row rotation. Under the product reference
# the two strings are independent and uniform. The likelihood ratio of
# the hidden-label law is the arithmetic mean over the group.
def likelihood(x, y):
    return .5**len(x)*3**sum(u == v for u, v in zip(x, y))


def rotations(y):
    return tuple(y[k:]+y[:k] for k in range(len(y)))


def divergence(ratios):
    a = tuple(ratios)
    near(mean(a), 1)
    return mean(w*log(w) for w in a)


def finite_array(b, m):
    words = list(product(range(2), repeat=m))
    arrays = list(product(words, repeat=b))
    orders = list(permutations(range(b)))
    near(len(orders)*m**b, factorial(b)*m**b)
    r = {(x, y): likelihood(x, y) for x in words for y in words}
    t = {(x, y): mean(r[x, z] for z in rotations(y))
         for x in words for y in words}
    def ratio(X, Y, table):
        vals = []
        for order in orders:
            val = 1
            for i, j in enumerate(order):
                val *= table[X[i], Y[j]]
            vals.append(val)
        return mean(vals)
    full = divergence(ratio(X, Y, r) for X in arrays for Y in arrays)
    lost = divergence(ratio(X, Y, t) for X in arrays for Y in arrays)
    single = divergence(mean(t[x, y] for y in Y)
                        for Y in arrays for x in words)
    U = []
    for n in range(1, b+1):
        ratios = [mean(r[x, y] for y in Y)
                  for Y in product(words, repeat=n) for x in words]
        U.append(divergence(ratios))
        for s in (.1, .38, .95):
            l = log(mean(z**(1+s) for z in ratios))/s
            check(U[-1] <= l+1.e-12)
            check(l <= 4*n**(-s)*exp(m*moment(s))/s)
    near(U[0], m*D)
    check(b*single <= lost+1.e-12)
    check(lost <= full+1.e-12)
    check(full <= fsum(U)+1.e-12)
    check(b*m*D-lost <= log(factorial(b)*m**b)+1.e-12)


for b, m in ((2, 1), (2, 2), (2, 3), (3, 2), (1, 4)):
    finite_array(b, m)

# Noncommuting positive 2 by 2 matrices, stored as (11,12,22).
def state(p, angle):
    co, si = cos(angle), sin(angle)
    return (p*co**2+(1-p)*si**2, (2*p-1)*co*si,
            p*si**2+(1-p)*co**2)


def eigen(A):
    x, z, y = A
    return ((x+y+hypot(x-y, 2*z))/2, (x+y-hypot(x-y, 2*z))/2)


def trpow(A, p):
    return fsum(abs(v)**p for v in eigen(A))


def sandwich(A, q, s):
    x, z, y = A
    t = -s/(1+s)
    B = x*q**t, z*(q*(1-q))**(t/2), y*(1-q)**t
    return log(trpow(B, 1+s))


def ordinary(p, a, q, s):
    x, _, y = state(p**(1+s)/(p**(1+s)+(1-p)**(1+s)), a)
    return log((p**(1+s)+(1-p)**(1+s))*(x*q**(-s)+y*(1-q)**(-s)))


rng = Random(4401)
for _ in range(500):
    p, q = (rng.uniform(.03, .97) for _ in range(2))
    a = rng.uniform(-3, 3)
    A = state(p, a)
    B = tuple(rng.uniform(-2, 2) for _ in A)
    plus = tuple(x+y for x, y in zip(A, B))
    minus = tuple(x-y for x, y in zip(A, B))
    for s in (.03, .37, .8, 1.):
        check(trpow(plus, 1+s)+trpow(minus, 1+s)
              <= 2*(trpow(A, 1+s)+trpow(B, 1+s))+1.e-11)
        # Independent bounds through the middle positive square.
        def square(a):
            x,z,y = a
            return x*x+z*z,z*(x+y),z*z+y*y
        S = tuple(x+y for x,y in zip(square(A),square(B)))
        middle = trpow(S, (1+s)/2)
        check(trpow(plus, 1+s)+trpow(minus, 1+s) <= 2*middle+1.e-11)
        check(middle <= trpow(A,1+s)+trpow(B,1+s)+1.e-11)
        lam = sandwich(A, q, s)
        check((1+s)*ordinary(p, a, q, s/(1+s)) <= lam+1.e-11)
        check(lam <= ordinary(p, a, q, s)+1.e-11)


def seed(y):
    return log1p(exp(y))/6


d = log(3)
R = log(4)/6
near(seed(d), R)
shown(seed(0), "0.11552")
shown(R, "0.23105")
shown(R-seed(0)-d/12, "0.02397")
shown(d/2, "0.54931")
shown(d/12, "0.09155")
near(exp(d)/(1+exp(d)), .75)
near(exp(-d)/(1+exp(-d)), .25)


def center(y):
    return max(y, 0.)


def ends(y):
    return (max(y+d, 0.)+max(y-d, 0.))/2


def increment(F, y, h, k):
    return F(y+h+k)-F(y+h)-F(y+k)+F(y)


for i in range(401):
    y = (i-200)*d/100
    near(seed(y)-seed(-y), y/6)
    near(ends(y)-ends(-y), y)
    if abs(i-200) >= 100:
        near(ends(y), center(y))
    else:
        check(R-seed(abs(y)) > (d-abs(y))/12)
        check(center(y) <= ends(y))
        near(ends(y), (d+y)/2)
for F in (center, ends):
    near(increment(F, -d/2, d/4, d/4), 0)
    near(increment(F, -2*d, d, d), F(0))
    for _ in range(100):
        y = -d*rng.random()
        h, k = (-y*rng.random()/2 for _ in range(2))
        near(increment(F, y, h, k), 0)
for a in (.05, .4, 1, 100):
    for i in range(-100, 100):
        z = a*i/10
        check(max(0, -a-z) <= z*z/(4*a)+1.e-12)

# Figure coordinates are affine transformations of the two functions.
for x, low, high in [(76,207,207), (154,207,207), (284,207,153),
                     (414,99,99), (492,34.2,34.2)]:
    y = d*(x-284)/130
    near(207-108*center(y)/d, low)
    near(207-108*ends(y)/d, high)

# The centered equality test and both directions of the shifted-penalty
# estimate in a classical pair. Each leg has a visible bit and a hidden
# label. The two separate expectations average the label on that leg.
near((3/4)**2/4+3*(1/4)**2/4, 3/16)
near(exp(-log(8))/.5**2, .5)
for g in (2, 3, 4, 6, 12):
    H = log(g)
    labels = tuple(range(g))
    states = tuple(product(range(2),labels,labels))
    for _ in range(8):
        theta = [.1+rng.random()*.86 for a in range(2)]
        eta = [(.2 if a==0 else .8)/g**2 for a,i,j in states]
        rho = [p*(1-theta[a]+g*theta[a]*(i==j))
               for p,(a,i,j) in zip(eta,states)]
        def expect(dist, z):
            return fsum(w*t for w,t in zip(dist,z))
        near(fsum(rho), 1)
        near(fsum(eta), 1)
        ratios = [p/q for p,q in zip(rho,eta)]
        check(max(ratios) <= g)
        ent = expect(rho, map(log,ratios))
        # Integrate the linear-in-exp(v) profiles before summation.
        integ = fsum(p*log(p/q)-p+q for p,q in zip(rho,eta) if p>q)
        check(0 <= ent-integ <= 1)
        def cost(v):
            return fsum(max(0,p-exp(v)*q) for p,q in zip(rho,eta))
        near(cost(H), 0)
        for eps in (.1, .25, .5, .8, .9, 1/(1+H)):
            ell = 3*log(1/eps)
            for v in (ell,ell+.07,ell+.31,max(H,ell)):
                q = [float(z>exp(v)) for z in ratios]
                near(expect(rho,q)-exp(v)*expect(eta,q),cost(v))
                a0 = [mean(q[a*g*g:(a+1)*g*g]) for a in range(2)]
                p = [a0[a] <= eps for a,i,j in states]
                clipped = [u*w for u,w in zip(q,p)]
                check(1-expect(rho,p) <= eps**2+1.e-12)
                check(expect(eta,clipped) <= expect(eta,q)+1.e-12)
                check(expect(rho,clipped)+2*eps+1.e-12 >= expect(rho,q))
                def at(a,i,j):
                    return clipped[(a*g+i)*g+j]
                left = [[mean(at(a,i,j) for i in labels) for j in labels]
                        for a in range(2)]
                right = [[mean(at(a,i,j) for j in labels) for i in labels]
                         for a in range(2)]
                both = [mean(left[a]) for a in range(2)]
                X = [(u-left[a][j]-right[a][i]+both[a])/(1+eps)
                     for u,(a,i,j) in zip(clipped,states)]
                for a in range(2):
                    for k in labels:
                        near(fsum(X[(a*g+k)*g+j] for j in labels),0)
                        near(fsum(X[(a*g+i)*g+k] for i in labels),0)
                check(-2 <= min(X) <= max(X) <= 1+1.e-12)
                check(expect(eta,[x*x for x in X]) <= exp(-v)+1.e-12)
                check(expect(rho,X) >= cost(v)-3*eps-1.e-12)
                q2 = [u>eps for u in X]
                check(expect(eta,q2) <= exp(-v)/eps**2+1.e-12)
                check(expect(rho,X) <= cost(v-ell)+2*eps+1.e-12)
    # Independent orbit averaging of centered matched signs.
    near(mean(float(i==j) for i,j in product(labels, repeat=2)),1/g)

# A commuting square with visible, retained and discarded variables.
# This checks the expectation chain algebra, without modeling irreducibility.
def rel(p,q):
    return fsum(a*log(a/b) for a,b in zip(p,q))


for _ in range(200):
    v = [rng.uniform(.01,1.) for _ in range(8)]
    rho = [x/fsum(v) for x in v]
    sigma = [(rho[i]+rho[i^1])/2 for i in range(8)]
    avg = [(sigma[i]+sigma[i^2])/2 for i in range(8)]
    alt = [(rho[i]+rho[i^2])/2 for i in range(8)]
    ell = rel(sigma,avg)
    near(rel(rho,sigma)+ell,rel(rho,avg))
    loss = rel(rho,sigma)-rel(alt,avg)
    near(rel(rho,alt),loss+ell)
    check(loss>=-1.e-12)

# Ideal conditional probabilities for an antitrine measurement. Compare
# Clarke et al., Table I, row 2. Reported asymmetric errors are inputs.
anti = [[0 if i==j else .5 for j in range(3)] for i in range(3)]
MI = fsum(p*log2(3*p)/3 for row in anti for p in row if p)
near(MI,log2(1.5))
shown(MI,"0.58496")
near(mean(max(row) for row in anti),.5)
near(.491+.011,.502)
near(.491-.027,.464)
near(.491*log(2),.3403352656549331,1.e-6)

# Cyclic shifts of one leg. Exact optimal classical guess and threshold bound.
for N in range(2,10):
    strings = tuple(product((0,1),repeat=N))
    total = 0.
    for x in strings:
        for y in strings:
            total += max(likelihood(x,v) for v in rotations(y))
    guess = total/(N*4**N)
    check(1/N <= guess <= 1)
    for t in (.05,.15,.3,.5):
        for s in (.10,.14,.18,.20,.27,.42):
            bound = exp((N*s-log(N))/2)+exp(-N*(t*s-moment(t))/2)
            check(guess <= bound)
# One rate with both exponents large enough to test a subunit bound.
for N in (20,50,100,500,1000):
    s,t,R = .25,.4,.45
    bound = exp(N*(s-R)/2)+exp(-N*(t*s-moment(t))/2)
    check(bound > 0)
    if N>=50:
        check(bound<1)

shown(moment(.4), "0.069082")
shown(exp(-10), "0.0000454")
shown(exp(-50*(.1-moment(.4))), "0.21312")
for q in range(2,12):
    near(mean(i == j for i,j in product(range(q),repeat=2)),1/q)
    near(mean(((i == j)-1/q)**2 for i,j in product(range(q),repeat=2)),1/q-1/q**2)
    near(mean(log(q) if i==j else log(q/2) for i,j in product(range(q),repeat=2)),
         log(q)-(1-1/q)*log(2))
    u=log(q)/6
    near(exp(-6*u),1/q)
    near(1-exp(-6*u),(q-1)/q)
near(mean(u*v for u,v in product((-1,1),repeat=2)),0)
near(mean((u+v)**2/4 for u,v in product((-1,1),repeat=2)),.5)
print(checks, 'checks passed')
