"""Worked finite tests for Chapter 10D. Run with Python 3, no packages."""
from cmath import exp as phase
from math import cos, exp, fsum, log, pi, sin, sqrt
from random import Random

count = 0
worst = 0.
rng = Random(1042026)


def check(x, y, name, tol=2.e-12):
    global count, worst
    if isinstance(x, (tuple, list)):
        if len(x) != len(y):
            raise AssertionError(name)
        for a, b in zip(x, y):
            check(a, b, name, tol)
        return
    err = abs(x-y)
    if not err <= tol:
        raise AssertionError((name, x, y, err))
    count += 1
    worst = max(worst, err)


def le(x, y, name):
    check(max(0., x-y), 0., name)


def unit(i, j):
    return [int(r == i and c == j) for r in range(2) for c in range(2)]


def diag(weights, s=1):
    return [weights[0]**s, 0, 0, weights[1]**s]


def times(a, b):
    return [sum(a[2*i+k]*b[2*k+j] for k in range(2))
            for i in range(2) for j in range(2)]


def adj(a):
    return [a[i].conjugate() for i in (0, 2, 1, 3)]


def inn(a, b):
    return sum(x.conjugate()*y for x, y in zip(a, b))


def norm2(a):
    return inn(a, a).real


def plus(a, b, c=1):
    return [x+c*y for x, y in zip(a, b)]


def reading(p, a):
    return p[0]*a[0]+p[1]*a[3]


def div(p, q):
    return fsum(x*log(x/y) for x, y in zip(p, q) if x)


def gain(p, q, y, exponent=1):
    return times(times(diag(p, exponent), y), diag(q, -exponent))


def random_table():
    return [complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for _ in range(4)]


def objective(p, q, a, t):
    return (2*reading(p, a).real-t*reading(p, times(adj(a), a)).real
            -reading(q, times(a, adj(a))).real)


p, q, fair = (.8,.2), (.2,.8), (.5,.5)
omega, eta = diag(p,.5), diag(q,.5)
one = diag((1,1))
up, down = unit(0,0), unit(1,1)
flip = unit(0,1)
check(div(p,q), 3*log(4)/5, 'two outcomes')
check(round(div(p,q),3), .832, 'nats')
le(abs(div(p,q)-.832), .0003, 'rounding envelope')
check(div(p,p), 0, 'no information')
check(round(log(2),3), .693, 'doubled denominator')
check(round(2*pi*log(2),3), 4.355, 'negative phase example')

# Positive vectors, positive extension and Gaussian regularization.
a = [1]*4
z = gain(p,p,times(a,omega),.25)
check(z, [2/sqrt(5),sqrt(.4),sqrt(.4),1/sqrt(5)], 'sandwich entries')
check(z[0]*z[3]-z[1]*z[2], 0, 'singular output')
check(1/(1+4), 1/5, 'up contraction')
check(1/(1+1), 1/2, 'down contraction')
for n, delta in ((2,16/5),(4,0),(9,0)):
    full = times(diag((4,1)), omega)
    clipped = times(diag((min(4,n),1)), omega)
    check(norm2(plus(full,clipped,-1)), delta, 'truncated response')
for n, target in ((1,.1463),(4,.6185)):
    exact = exp(-log(4)**2/n)
    check(round(exact,4),target,'Gaussian value')
    approx = fsum(exp(-n*(j/64)**2/4)*cos(j*log(4)/64)
                  for j in range(-1280,1281))*sqrt(n/(4*pi))/64
    check(approx,exact,'time integral of modular Gaussian')
# Projecting a sign test, then transporting between two GNS columns.
diff = plus(omega,eta,-1)
check(norm2(diff),2/5,'distance of representatives')
check(round(2*sqrt(norm2(diff)),3),1.265,'distance upper bound')
sign_test = diag((1,-1))
distance = reading(p,sign_test)-reading(q,sign_test)
check(distance, 6/5, 'optimal sign test')
check(.5+.25*distance,4/5,'equal-prior success')
for eps in (1.,.01,.0001):
    state = [1+eps*p[0], eps*p[1]]
    root = diag(state,.5)
    check(norm2(root),1+eps,'perturbed mass')
    le(norm2(plus(root,up,-1)),eps,'positive perturbation')
for i in range(2):
    for j in range(2):
        for k in range(2):
            for l in range(2):
                check(times(unit(i,j),unit(k,l)),
                      unit(i,l) if j==k else [0]*4, 'matrix units')
check(times(times(adj(flip),up),flip),down,'move between diagonal positions')
check(times(times(flip,down),adj(flip)),up,'move reading back')
check(norm2(times(adj(flip),eta))/norm2(times(flip,omega)),1,
      'relative reversal of transition')
check(norm2(times(adj(flip),omega))/norm2(times(flip,omega)),4,
      'same-state reversal')
for i, ratio in enumerate((4.,1.,1.,.25)):
    y = unit(i//2,i%2)
    check(gain(p,q,y)[i],ratio,'spatial ratio')
    check(gain(p,q,y,.5)[i]**2,ratio,'half power')
    check(gain(q,p,adj(y))[2*(i%2)+i//2],1/ratio,'opposite ratio')
check(norm2(gain(p,q,times(up,eta),.5)),.8,'spatial projection form')
# The forbidden column must be projected out.
check(times(flip,up),[0]*4,'zero input')
check(norm2(times(adj(flip),diag(fair,.5))),.5,'ambiguous unsupported output')
check(times(up,times(adj(flip),diag(fair,.5))),[0]*4,'projected output')
check(norm2(times(up,diag(fair,.5))),.5,'actual support')
check(norm2(times(up,down)),0.,'zero numerator reading')

def ureal(angle):
    return [cos(angle),-sin(angle),sin(angle),cos(angle)]


def test_cone_and_trials():
    for _ in range(20):
        a,b,y = random_table(),random_table(),random_table()
        x = times(a,adj(a))
        z = times(b,adj(b))
        test = gain(p,p,times(x,omega),.25)
        other = gain(p,p,times(omega,z),-.25)
        check(test,adj(test),'fixed under conjugation')
        check(inn(test,other),norm2(times(times(adj(a),omega),b)),
              'cone pairing')
        shifted = gain(p,p,a,-.25)
        check(times(times(a,omega),adj(a)),
              gain(p,p,times(times(shifted,adj(shifted)),omega),.25),
              'imaginary shift of the two factors')
        le(norm2(gain(p,p,times(a,omega),.25)),
           sqrt(norm2(times(a,omega))*norm2(times(adj(a),omega))),
           'quarter-power bound')
        S = times(times(diag(q,-.5),adj(y)),omega)
        check(adj(S),gain(p,q,y,.5),'matrix reversal')
        check(norm2(S),reading(p,times(times(y,diag(q,-1)),adj(y))),
              'spatial quadratic form')
        check(gain(q,p,adj(gain(p,q,y))),adj(y),'reciprocity')
        t = rng.uniform(.1,3)
        levels = [q[i]/p[j] for i in range(2) for j in range(2)]
        w = [v/(r+t) for v,r in zip(a,levels)]
        lhs = inn(a,w)-fsum((r+t)*abs(v-u)**2 for r,v,u in zip(levels,y,w))
        rhs = 2*inn(a,y).real-t*norm2(y)-norm2(gain(q,p,y,.5))
        check(lhs,rhs,'shifted trial at arbitrary input')
        opt = diag([1/(t+qi/pi0) for pi0,qi in zip(p,q)])
        val = sum(pi0/(t+qi/pi0) for pi0,qi in zip(p,q))
        check(objective(p,q,opt,t),val,'optimal diagonal trial')
        le(objective(p,q,a,t),val,'arbitrary trial')
        check(objective(p,q,diag([a[0],a[3]]),t)-objective(p,q,a,t),
              (t*p[1]+q[0])*abs(a[1])**2+(t*p[0]+q[1])*abs(a[2])**2,
              'improvement from conditional expectation')
        check(times(adj(a),a)[0]-abs(a[0])**2,abs(a[2])**2,
              'discarded diagonal component')
        # Noncommuting left and right density bases.
        U,V = ureal(rng.random()),ureal(rng.random())
        def power(basis,weights,r):
            return times(times(basis,diag(weights,r)),adj(basis))
        def W(B,C,L,R,Z,t):
            return times(times(power(B,L,1j*t),Z),power(C,R,-1j*t))
        # Use a nonuniform Q to check that the whole column cancels.
        r = (.3,.7)
        left = W(U,V,q,r,W(one,V,p,r,y,-t),t)
        right = W(U,one,q,p,W(one,one,p,p,y,-t),t)
        check(left,right,'common column cancellation')
        check(W(one,one,p,p,omega,-t),omega,'actual vector fixed')
        check(W(U,V,q,r,W(one,V,p,r,omega,-t),t),
              W(U,one,q,p,omega,t),'vacuum cancellation')
        for d in (t,-t):
            check(log(1+exp(d))-log(1+exp(-d)),d,'soft logarithms')
            le(log(1+exp(d)),log(2)+abs(d),'finite bound')
        s = rng.uniform(-3,3)
        le(abs(phase(1j*t*s)-1),min(2,abs(t*s)),'phase increment')
        le(abs(phase(1j*t*s)-1)**2/abs(t),2*abs(s),'moment domination')


test_cone_and_trials()
check(objective(p,q,diag(p),1),17/25,'spin trial')
check(objective(p,q,diag(fair),1),.5,'scalar trial')
check(times(flip,adj(flip))[0],1,'lowering the output norm')
check(round(div(p,fair),3),.193,'fair reference entropy')
check(div(p,fair),-.8*log(5/8)-.2*log(5/2),'signed mean')
for perm in ([0,1,2,3],[0,2,1,3]):
    # Both ways to pair A,C with B,D. Trace independently over each side.
    M = [[.5*int(perm[i]==j) for j in range(4)] for i in range(4)]
    for i in range(4):
        for j in range(4):
            check(sum(M[i][k]*M[j][k] for k in range(4)),.25*(i==j),
                  'Bell row density')
            check(sum(M[k][i]*M[k][j] for k in range(4)),.25*(i==j),
                  'Bell column density')
    check(div([.25]*4,[.25]*4),0,'both product references')
    check(log(4)-2*log(2),0,'subtracted entropy')
    check(round(-log(1+exp(0)),3),-.693,'Bell residual')
# Exercise 1
for t in (.25,1.,3.):
    pure = (1.,0.)
    optimum = 1/(t+.5)
    check(objective(pure,fair,diag((optimum,0)),t),optimum,'up trial')
    check(objective(pure,fair,diag((1/(t+1),)*2),t),1/(t+1),'scalar up trial')
    for _ in range(8):
        a = random_table()
        u,v,w,z = a
        check(objective(pure,fair,a,t),
              2*u.real-(t+.5)*(abs(u)**2+abs(w)**2)-.5*(abs(v)**2+abs(z)**2),
              'four entries of the lost count')
        le(objective(pure,fair,a,t),optimum,'lost count maximum')
check(div((1,0),fair),log(2),'lost count entropy')
# Exercise 2
actual,opposite = (.75,.25),(.25,.75)
value = div(actual,fair)-div(actual,opposite)
check(div(actual,fair),.75*log(3)-log(2),'moving left')
check(div(actual,opposite),.5*log(3),'moving right')
check(value,.25*log(3)-log(2),'difference')
check(value,-.75*log(2)+.25*log(1.5),'direct mean')
check(round(value,4),-.4185,'printed result')
print(f'Passed {count} scalar comparisons. Largest discrepancy {worst:.3g}.')

# Section 10.5
"""Checks of the interval geometry. No finite simulation of the net is assumed."""
from math import pi, sin, cos, exp, log, sqrt, isclose
from random import Random

tests = 0
def close(x, y, tol=5.e-11):
    global tests
    tests += 1
    assert isclose(x, y, abs_tol=tol, rel_tol=tol), (x,y)

def mul(a, b):
    return tuple(a[2*i]*b[j]+a[2*i+1]*b[j+2] for i in range(2) for j in range(2))

def eq(a, b):
    for x,y in zip(a,b):
        close(x,y)

def inv(a):
    return a[3],-a[1],-a[2],a[0]

def conj(a, b):
    return mul(mul(a,b), inv(a))

def T(u): return (1.,u,0.,1.)
def S(u): return (1.,0.,u,1.)
def D(s): return (exp(s/2),0.,0.,exp(-s/2))
def R(a): return (cos(a/2),sin(a/2),-sin(a/2),cos(a/2))
def W(r): return mul(mul(T(r), S(-1/r)), T(r))
def chart(a,b,x): return sin((x-a)/2)/sin((b-x)/2)

rng=Random(1005104)
for _ in range(250):
    u=rng.uniform(-2,2)
    t=rng.uniform(-.5,.5)
    d=exp(-2*pi*t)
    eq(conj(R(pi), T(u)),S(-u))
    eq(conj(D(-2*pi*t),T(u)),T(d*u))
    eq(conj(D(-2*pi*t),S(u)),S(u/d))
    r=rng.uniform(.25,2)
    B,C=rng.uniform(-1,1),rng.uniform(-1,1)
    diag=mul(W(r), inv(W(1)))
    eq(mul(mul(S(C/r),diag),T(B/r)),(r,B,C,(1+B*C)/r))
    a=rng.uniform(-6,6)
    b=a+rng.uniform(.1,2*pi-.1)
    x=a+rng.uniform(.05,.95)*(b-a)
    close(chart(b,a+2*pi,x),-1/chart(a,b,x))
    close(chart(-a-2*pi,-b,-x),-1/chart(-b,-a,-x))
    close(chart(-b,-a,-x),1/chart(a,b,x))
    close(exp(2*pi*(u-t)),exp(2*pi*u)*d)

for s in (4,8,12):
    for u in (-2,-1,.25,2):
        A=conj(D(s),R(2*exp(-s)*u))
        error=max(abs(x-y) for x,y in zip(A,T(u)))
        assert error<=4*exp(-2*s)
        tests+=1
k_B=1.380649e-23
h=6.62607015e-34
theta=h*299792458/(4*pi*pi*k_B*1.e-3)
assert round(theta,3)==.364
close(exp(-2*pi*log(2)/(2*pi)),.5)
print(tests,'scalar comparisons passed. Temperature at 1 mm:',theta,'K')

# A smooth window on the negative interval [-3,-1].
# The Fourier transform in cycles and both integrations by parts
# can be checked separately before testing inversion at a few marks.
from cmath import exp as phase
def shape(x):
    r=x+2
    w=1-r*r
    if w<=0:
        return 0.,0.,0.
    h=exp(1-1/w)
    D=-2*r/(w*w)
    E=-(2+6*r*r)/(w*w*w)
    return h,h*D,h*(D*D+E)
def quad(f,lo,hi,n):
    step=(hi-lo)/n
    return step/3*(f(lo)+f(hi)+sum((2+2*(i%2))*f(lo+step*i)
                                    for i in range(1,n)))
def kernel(u,order=0):
    return quad(lambda x:shape(x)[order]*phase(-1j*u*x),-3, -1,768)/(2*pi)
for u in (-30,-8,-.01,0,.7,2*pi,10,48):
    k=kernel(u)
    for j in (1,2):
        close(abs((1j*u)**j*k-kernel(u,j)),0.)
    cycles=quad(lambda x:shape(x)[0]*phase(-2j*pi*x*u/(2*pi)), -3,-1,928)
    close(abs(2*pi*k-cycles),0.)
# Integrate a real window and its transform on a broad symmetric grid.
# The Fourier samples agree in conjugate pairs, so take the real part.
U=400
n=1600
values=[kernel(i*U/n) for i in range(n+1)]
for x in (-3.5,-2.2,-2.,-1.25,0.,1.,2.25):
    integral=quad(lambda u:(values[round(u*n/U)]*phase(1j*u*x)).real,0,U,n)
    close(2*integral,shape(x)[0],3.e-9)
print(tests,'scalar comparisons after Fourier checks')
