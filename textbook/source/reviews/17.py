"""Chapter 17. Run with python3. No external packages or input files.
Finite tests check signs, labeling, and normalization. Neither finite levels
nor the arbitrary complex tables are asserted to realize the field hypotheses.
"""
from cmath import exp, log as clog
from math import cos, sin, sqrt, pi, log
from random import Random

rng = Random(170315)
count = 0

def test(ok, name):
    global count
    if not ok:
        raise AssertionError(name)
    count += 1

def near(x, y, name, tol=2e-10):
    test(abs(x-y) <= tol*max(1, abs(x), abs(y)), (name, x, y))

def transpose(a):
    return [list(col) for col in zip(*a)]

def adj(a):
    return [[x.conjugate() for x in col] for col in zip(*a)]

def mul(a, b):
    test(len(a[0]) == len(b), 'product dimensions')
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def trace(a):
    test(len(a[0]) == len(a), 'square trace')
    return sum(row[i] for i,row in enumerate(a))

def scale(a, c):
    return [[c*z for z in row] for row in a]

def sub(a, b):
    return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]

def dot(a, b):
    return sum(x.conjugate()*y for r,s in zip(a,b) for x,y in zip(r,s))

def norm2(a):
    return sqrt(dot(a,a).real)

def norm4(a):
    return sqrt(norm2(mul(a,adj(a))))

def power(a, n):
    b = [[int(i == j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(n):
        b = mul(b,a)
    return b

def diag(values):
    return [[x if i==j else 0 for j in range(len(values))] for i,x in enumerate(values)]

def thermal(w, levels, c=0):
    return sum(exp(-2*pi*w*(d-c/12)) for d in levels)

# 17.1. Experimental inputs from Islam et al. 1509.01160v1 pp. 3–4.
p_split, err = .05, .02
parity = {1:1-p_split, -1:p_split}
near(sum(i*y for i,y in parity.items()), .90, 'parity')
near(2*err, .04, 'statistical error')
near(sum(i*j*y*z for i,y in parity.items() for j,z in parity.items()), .81, 'independent')
trial = diag([.75,.25])
near(trace(trial)**2, 1, 'two separate traces')
near(trace(power(trial,2)), 5/8, 'two cells')
a,b = [[1],[1j]], [[2],[1]]
near(trace(mul(a,adj(b))), 2+1j, 'columns')
near(trace(mul(adj(b),a)), 2+1j, 'cycle')
near(dot(a,b), 2-1j, 'opposite order')

def weights(n):
    v = [rng.uniform(.2,2) for _ in range(n)]
    return [x/sum(v) for x in v]

def leg(m, p, q, r):
    return [[z*p[i]**(-r)*q[j]**(r-.25) for j,z in enumerate(row)]
            for i,row in enumerate(m)]

def rows(m, p, q, r):
    y = lambda i: leg(m,p,q,r[i])
    yr = lambda i: leg(m,p,q,r[i].conjugate())
    return mul(y(0),adj(yr(1))), mul(yr(3),adj(y(2)))

def sharp(y, w):
    return adj(y(w.conjugate()))

# Choose tensor labels on each side. Realignment of an endomorphism of
# a tensor product lists the first input/output pair as row indices.
def realign(z, a, c):
    return [[z[i*c+k][j*c+l] for k in range(c) for l in range(c)]
            for i in range(a) for j in range(a)]

def join(u, v, a, c):
    return mul(realign(u,a,c),adj(realign(v,a,c)))

def entries():
    return rng.uniform(-1,1)+1j*rng.uniform(-1,1)

for a,c,b,d in [(1,2,3,1),(2,3,4,2),(3,2,2,2)]:
    m = [[entries() for _ in range(b*d)] for _ in range(a*c)]
    m = scale(m,1/norm2(m))
    p,q = weights(a*c),weights(b*d)
    for run in range(8):
        r = [.125]*4 if run==0 else [rng.uniform(.02,.23)+1j*rng.uniform(-1,1) for _ in range(4)]
        u,v = rows(m,p,q,r)
        rdir = join(u,v,a,c)
        y = lambda w: leg(m,p,q,w)
        factors = [y(r[0]),sharp(y,r[1]),y(r[2]),sharp(y,r[3])]
        z = mul(u,adj(v))
        f = trace(z)
        near(trace(rdir), f, 'direct realignment')
        near(dot(v,u), f, 'second argument linear')
        test(abs(f) <= norm2(u)*norm2(v)+1e-9, 'pair bound')
        for k,h in [(0,u),(2,v)]:
            test(norm2(h) <= norm4(factors[k])*norm4(factors[k+1])+1e-9, 'fourth bound')
        lam = entries()
        near(norm2(sub(join(u,scale(v,lam.conjugate()),a,c),scale(rdir,lam))),0,'bilinear')
        # A fixed diagonal phase at each input label must cancel.
        phase = diag([exp(1j*rng.random()) for _ in range(c*c)])
        aa, bb = mul(realign(u,a,c),phase), mul(realign(v,a,c),phase)
        near(norm2(sub(mul(aa,adj(bb)),rdir)),0,'common unitary')
        # 17.2. Opposite leg group and both rows using the exchanged references.
        ry = lambda s: leg(transpose(m),q,p,s)
        for w in r:
            near(norm2(sub(ry(.25-w),transpose(y(w)))),0,'complemented leg')
            near(norm2(sub(sharp(ry,.25-w),transpose(sharp(y,w)))),0,'reflected adjoint')
        i,j = 0, b*d-1
        t = rng.uniform(-3,3)
        near(p[i]**(1j*t)*m[i][j]*q[j]**(-1j*t),
             exp(-1j*t*log(q[j]/p[i]))*transpose(m)[j][i], 'generator sign')
        rp = [.25-r[i] for i in (0,3,2,1)]
        u2,v2 = rows(transpose(m),q,p,rp)
        near(norm2(sub(u2,transpose(mul(factors[3],factors[0])))),0,'new row 1')
        near(norm2(sub(v2,transpose(mul(adj(factors[2]),y(r[1].conjugate()))))),0,'new row 2')
        near(trace(join(u2,v2,b,d)), f, 'transverse one-cell trace')
        # Bilinear series evaluated on finite grids of coefficients.
        coefs = [y(w) for w in r]
        t1,t2 = .2,.3
        lhs = sum(norm2(mul(u0,adj(v0)))*t1**i*t2**j for i,u0 in enumerate(coefs)
                  for j,v0 in enumerate(coefs))
        def series(t):
            return sum(norm4(x)*t**i for i,x in enumerate(coefs))
        test(lhs <= series(t1)*series(t2)+1e-9, 'finite series estimate')

for z in (.15, .9, 1, 2):
    for s in (-2.4,0,.3,1.5):
        w = lambda s,v: s/4+1j*z*v/4
        near(w(s,-2), w(s,2).conjugate(), 'reflection')
        near(w(s+4,2)-w(s,2), 1, 'first increment')
        near(w(s,2)-w(s,-2), 1j*z, 'second increment')
        near(w(s,2).imag,z/2,'second midline')
        for n in range(8):
            h = z*n/8
            fixed = abs(2*h/z-round(2*h/z)) < 1e-12
            test(fixed == (n in (0,4)), 'fixed set')
    near(pi*z+pi*z,2*pi*z,'full heat time')

# At a corner the derivatives may grow only logarithmically on each branch.
near(2-1,1,'slope jump')
near(exp(1j*pi),-1,'two right angles')
near(exp(2j*pi),1,'four right angles')
for kappa in (0, .3+.2j, -.4j):
    bstar = kappa/(2j*pi)
    for j in range(2,10):
        xi = 10**(-j)*exp(.4j)
        u = xi
        for _ in range(30):
            u = xi/(1-bstar*xi*clog(u))
        near(1/xi,1/u+bstar*clog(u),'sector inverse')
        gx = xi/(1+kappa*xi)
        near(1/gx,1/u+bstar*(clog(u)+2j*pi),'branch return')
        first = (u/xi)**2/(1-bstar*u)
        second = 2*(u/xi)*(xi*first-u)/xi**2/(1-bstar*u)+(u/xi)**2*bstar*first/(1-bstar*u)**2
        r,L = abs(xi),1+abs(log(abs(xi)))
        test(abs(u-xi)<=r*r*L and abs(first-1)<=r*L and abs(second)<=2*L,'sample jet bounds')

# Positive time cylinder tests. Split a heat product at four positive lengths,
# inserting inverse unitary label changes at both inner seams.
z0 = log(2)/(2*pi)
near(thermal(z0,[0,1]),1.5,'unshifted trial')
near(thermal(z0,[0,1],12),3,'shifted trial')
near(thermal(2*z0,[0,1],12),5,'two traversals')
near(thermal(z0,[0,1],12)**2,9,'independent closures')
levels = [0,1,2,2,4]
def heat(s):
    return diag([exp(-s*d) for d in levels])

def fourier(n):
    return [[exp(2j*pi*i*j/n)/sqrt(n) for j in range(n)] for i in range(n)]

def factors(s, phase):
    v = mul(fourier(len(levels)),diag([exp(1j*j*phase) for j in levels]))
    return mul(v,heat(.4*s)), mul(heat(.6*s),adj(v))

for z in (z0,.3,.7,1,1.5,2):
    for time in (z,1/z):
        alpha = 2 if z==z0 else 1.3-.25j
        charge = 12 if z==z0 else .5
        beta = alpha*exp(-2*pi*time*charge/12)
        x2,x3 = factors(pi*time,.35)
        x4,x1 = factors(pi*time,-.7)
        x1 = scale(x1,alpha)
        old = mul(mul(x4,x3),mul(x2,x1))
        cut = mul(mul(x1,x4),mul(x3,x2))
        near(cut[0][0],alpha,'vacuum entry')
        near(trace(old)/thermal(time,levels,charge),beta,'shifted amplitude')
        near(norm2(sub(cut,scale(heat(2*pi*time),alpha))),0,'round comparison')
        for n in (1,2,3,5):
            near(trace(power(old,n)),trace(power(cut,n)),'cyclic cut')
            near(trace(power(old,n)),beta**n*thermal(n*time,levels,charge),'positive powers')
            pert = sub(old,scale(heat(2*pi*time),.001))
            diff = sub(power(pert,n),power(old,n))
            terms = [mul(mul(power(pert,n-1-j), sub(pert,old)),power(old,j)) for j in range(n)]
            for term in terms:
                diff = sub(diff,term)
            near(norm2(diff),0,'telescope')
for scale0 in (2,1,0.5):
    v = heat(scale0)
    near(dot(v,scale(v,scale0))/dot(v,v),scale0,'scalar via nonzero entry')

# Tilt and edge labels, including the numerical example and Exercise 2.
near(leg([[1j],[0]],[1/16,15/16],[1],1/16)[0][0],2**.25*1j,'old entry')
near(leg([[1j,0]],[1],[1/16,15/16],3/16)[0][0],2**.25*1j,'new entry')
for x in (.08,.25,.47,.5,.8,.95):
    r, rp = 1/x,1/(1-x)
    g = lambda v: rp*(v-1)/v
    h = lambda v: v/(1-v)
    j0 = lambda v: (v-1)/(r-v)
    j1 = lambda v: (v-1)/(rp-v)
    iota = lambda v: (v-r)/(v-1)
    near(g(1),0,'first mark')
    near(g(r),1,'second mark')
    if x==.25:
        near(j0(2.5),1,'old midpoint')
        near(g(2.5),.8,'new midpoint')
        near(h(g(2.5)),4,'new ratio')
        near(h(1/3),.5,'first ratio')
        near(iota(1/3),11/2,'opposite point')
        near(g(11/2),12/11,'opposite image')
        near(j1(12/11),3/8,'new second ratio')
    for _ in range(50):
        v = entries()+.73j
        near(h(g(v)),r*j0(v),'first origin')
        near(j1(g(iota(v))),(1-x)*h(v),'second origin')
        theta = rng.uniform(.05,1.5)
        theta2 = pi/2-theta
        def ray(label):
            return (1+label)/(1-label)
        u,v = rng.uniform(-.95,.95),rng.uniform(-.95,.95)
        H = exp(1j*theta)*ray(-u)/sqrt(1-x)
        J = exp(1j*theta2)*sqrt(x)*ray(v)
        second = (1+r*J)/(1+J)
        first = H/(1+H)
        near(h(g(second)),exp(1j*theta2)*ray(v)/sqrt(x),'u prime')
        near(j1(g(iota(first))),exp(1j*theta)*sqrt(1-x)*ray(-u),'v prime')
        a = lambda x,t,u: sqrt(1-x)*(1+u*u)+cos(t)*(1-u*u)
        b = lambda x,t,v: sqrt(x)*(1+v*v)+sin(t)*(1-v*v)
        near(a(1-x,theta2,v),b(x,theta,v),'length vertical')
        near(b(1-x,theta2,-u),a(x,theta,u),'length horizontal')
        period = rng.uniform(.05,8)
        near((-1/(1j*period))/1j,1/period,'cycle exchange')
centers = [(0,0),(2,0),(2,-2),(0,-2)]
order = [(v%4,-s) for s,v in centers]
test([order.index(p)+1 for p in centers]==[1,4,3,2],'face order')
near(.25-1/128,31/128,'exchanged tilt')
near(.25-31/128,1/128,'exchanged distance')
near(2*pi*3/2,3*pi,'exchanged time')
near(3/1,3*1,'square periods')

# Inversion at the square needs no truncation of an inversion-symmetric
# infinite spectrum. Away from the square these synthetic scalar checks
# simply use equal input values for the two traces as in the hypothesis.
for zval in (.4,1,1.9):
    shifted = lambda t: 1+t+1/t
    F = .3+.8j
    D = shifted(zval)
    beta = F/D
    near(F/shifted(1/zval),beta,'common quotient')
    for p in (1,2,3):
        for arg in (p*zval,p/zval):
            tr = beta**p * shifted(arg)
            near(D**p*tr, F**p*shifted(arg),'cleared denominator')

# Complex frequencies, vacuum dominance, local removability.
w0 = z0+.5j
B = lambda w: thermal(w,[0,1,1])
near(exp(-2*pi*w0),-.5,'complex time')
near(B(w0),0,'first cancellation')
near(B(3*w0),.75,'third degree')
near(B(2*w0),1.5,'second degree')
for p in range(1,25):
    test((2**(1-p)<.5)==(p>=3),'strict half bound')
    for w in (w0,z0, .75+.25j, z0+.333j):
        test(abs(B(p*w)-1)<=2**(1-p)+1e-12,'vacuum remainder')
        if p>=3:
            test(abs(B(p*w))>.5,'nonzero higher degree')
        near(thermal(p*w,[0,1,1],1)*exp(-2*pi*p*w/12),B(p*w),'undo shift')
        test((1/w).real>0,'reciprocal real part')

# Cauchy sums on parallel circles, including a parameter-dependent zero.
for w in (0,.25j,.333,-.41+.1j):
    for t in (w,0,.2+.1j):
        total = 0j
        for k in range(128):
            xi = exp(2j*pi*k/128)
            test(abs(xi-w)>.5,'rim')
            total += xi*(xi**2-w**2)/((xi-w)*(xi-t))
        near(total/128,t+w,'filled quotient')
        if w==.25j and t==w:
            near(total/128,.5j,'exercise four')
# Four circles as in the joint extension. Polynomial quotient t+w1+w2+w3.
def contour_moments(x, n=20):
    nodes = [exp(2j*pi*k/n) for k in range(n)]
    return [sum(u**(d+1)/(u-x) for u in nodes)/n for d in (0,1)]
for h in ((0,.1j,.125,-.25),(.2,-.2,.2j,-.2j)):
    moments = list(map(contour_moments,h))
    val = 0j
    for j in range(4):
        term = 1
        for k in range(4):
            term *= moments[k][int(k==j)]
        val += term
    near(val,sum(h),'four-circle integral')
# Extra checks for label reflection and norm comparisons in the cut argument.
for _ in range(30):
    vals = [rng.random() for _ in range(rng.randrange(1,10))]
    test(norm2(diag(vals))<=sum(vals),'second norm bounded by trace norm')
    V = [[entries() for _ in range(3)] for _ in range(2)]
    Mt = transpose(V)
    near(norm2(sub(mul(adj(Mt),Mt),transpose(mul(V,adj(V))))),0,'absolute squares')
    for k in (1,2):
        new = trace(power(mul(adj(Mt),Mt),k))
        old = trace(power(mul(adj(V),V),k))
        near(new,old,'transposed power trace')
        norm = norm2 if k==1 else norm4
        near(norm(Mt),norm(V),'transpose norm')
    u,v = rng.uniform(-1,1),rng.uniform(-1,1)
    turn = lambda u,v: (v,-u)
    for a,b in [(-1,1),(1,-1),(-1,-1)]:
        test(turn(a*u,b*v)==(b*v,-a*u),'reflected face')
for row,expected in [([[1,1j]],3+4j),([[1,-1j]],3-4j)]:
    col = [[2],[1]]
    for prod in [mul(row,col),mul(col,row)]:
        near(trace(power(prod,2)),expected,'rectangular square')
print(f'PASS Chapter 17: {count} checks.')
