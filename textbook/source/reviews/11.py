"""Independent finite calculations for Chapter 11, standard library only."""
from cmath import cos, exp, sin, tan
from math import acosh, cosh, log, pi, sinh, sqrt, tanh
from random import Random

from check_two import (adj,basis,combine,eigen2,inner,outer,random_basis,
                       spectral,tensor,times,trace,divergence)

count = 0
rng = Random(11123)


def same(a,b,name,tol=2e-9):
    global count
    if isinstance(a,(tuple,list)):
        for x,y in zip(a,b,strict=True):
            same(x,y,name,tol)
        return
    if not abs(a-b)<=tol:
        raise AssertionError((name,a,b))
    count += 1


def le(a,b,name):
    global count
    if not a<=b+1e-9:
        raise AssertionError((name,a,b))
    count += 1


def mat(n=2):
    return [[complex(rng.uniform(-1,1),rng.uniform(-1,1)) for _ in range(n)]
            for _ in range(n)]


def ep(e,z=1):
    return spectral(e,lambda x:x**z)


def pn2(a,p):
    eigen = eigen2(times(adj(a),a))
    return sum(max(x,0)**(p/2) for x,u in eigen)**(1/p)


def rel(e,f,z,a):
    return times(ep(e,z),a,ep(f,-z))


def kprod(a,b):
    return [tensor(x,y) for x in a for y in b]


def diagonal(vals):
    return list(zip(vals,basis(len(vals))))


def first_examples():
    # Integrate on plateaus, then check by counting eigenvalues separately.
    b = [4/5, 1/5]
    start, next_jump = (log(1/p) for p in b)
    count_steps = (exp(-start) - exp(-next_jump)) + 2*exp(-next_jump)
    same(count_steps, 1, 'integrated count')
    same(count_steps, sum(exp(-log(1/p)) for p in b), 'sum of tails')
    same(sum(exp(-log(4/p)) for p in b), .25, 'root threshold two')
    detector = ep(diagonal([2,3]))
    omega = ep(diagonal([.5,.5]), .5)
    same(inner(omega,times(detector,omega)),2.5,'normalized trace')
    for s,sign in [(0,1),(pi,-1),(-pi/2,-1j)]:
        same(combine([(exp(1j*s),detector)]),
             [[2*sign,0],[0,3*sign]], 'two-level crossed product')
    for shift in [.3,1,pi/2]:
        for p in b:
            h=lambda s: (2*exp(s)*p).real
            same(h(-shift), exp(-shift)*h(0), 'degree one')
            same(h(-shift)**.25, exp(-shift/4)*h(0)**.25,'degree one quarter')
    for threshold in [1,2]:
        weight=sum(.5*exp(-log(threshold**4/(2*p))) for p in b)
        same(weight,1/threshold**4,'two-level fourth root count')
    same(pn2(ep(diagonal(b)),4)**4,257/625,'fourth powers')
    same(round((257/625)**.25,3),.801,'rounded fourth norm')
    for n in range(10):
        le(.5, sum(1/j for j in range(2**n, 2**(n+1))), 'harmonic block')
    output = times([[2, 0], [0, -1]], [[3], [4]])
    same(output, [[6], [-4]], 'two fibers')
    same(inner(output, output), 52, 'field norm')
    same(2**2*(3**2+4**2), 100, 'field upper bound')
    same(exp(1j*pi)*exp(-1j*pi), 1, 'phase cancellation')
    same(exp(-1j*pi/2), -1j, 'translation sign')
    same(exp(-1j*pi), -1, 'shift by pi')
    same([a+2 for a in [0, 1]], [2, 3], 'shifted support')
    same(trace(ep(diagonal([2,3]))), 5, 'finite trace')
    width = log(2)
    mass = exp(width) - exp(-width)
    same(mass, 1.5, 'cutoff trace')
    same(1-exp(-2*width), .75, 'translated cutoff')
    same(exp(-width)*mass, .75, 'scaled cutoff')
    p = [[1,0], [0,0]]
    f = [[0,0], [0,1]]
    same(trace(times(p,p)), 1, 'norming vector')
    same(trace(times(p,f)), 0, 'perpendicular projection')
    same(pn2(combine([(.5,p),(.5,f)]),4)**4, 1/8, 'midpoint')
    same(pn2(combine([(1,p),(-1,f)]),4)**4, 2, 'difference')
    same(times(adj(p),p,adj(p)), p, 'derivative test')
    weights = [.25,.5,.25]
    moment = sum(w*(j/2)**2 for j,w in enumerate(weights))
    same(moment,3/8,'polynomial average')
    same(moment - .25,1/8,'binomial variance')
    signed = [[3,0],[0,-2]]
    same(trace(times(signed,f)), -2,'negative projection')
    same(trace(times(signed,combine([(2,f)]))), -4,'negative part')
    alpha = diagonal(b)
    beta = diagonal([.5,.5])
    unit = [[0,1],[0,0]]
    x = times(unit,ep(beta,.25))
    same(rel(alpha,beta,.25,x), times(ep(alpha,.25),unit), 'one matrix unit')
    same(round(rel(alpha,beta,.25,x)[0][1].real,3), .946, 'unit rounding')
    same(times(combine([(2**.25,unit)]),ep(beta,.25)), unit,'dense example')
    beta = diagonal([1,0])
    same(ep(beta,0),p,'support projection')
    same(times(unit,p), [[0,0],[0,0]], 'absent column')
    same(rel(alpha,beta,.25,times(unit,p)), times(ep(alpha,.25),unit,p),
         'absent column action')
    q = [[.5,.5], [.5,.5]]
    down = [[0], [1]]
    same(times(p,q,down), [[.5],[0]], 'noncommuting cuts pq')
    same(times(q,p,down), [[0],[0]], 'noncommuting cuts qp')
    # The norm of (1-p)Yq tests the only active input direction of q.
    hadamard = [[1/sqrt(2),1/sqrt(2)], [1/sqrt(2),-1/sqrt(2)]]
    discarded = [[0,0],[0,1]]
    same(pn2(times(discarded,q),2), 1/sqrt(2), 'identity loses input')
    rotated = times(discarded,hadamard,q)
    same(inner(rotated, rotated), 0, 'rotation retains input')
    same(sum(v>2 for v in (2,3)), 1, 'strict threshold')
    same([int(1/n>.25) for n in (3,4)], [1,0], 'measure tolerance')
    root = ep(diagonal(b),.5)
    same(pn2(root,2), 1, 'root norm')
    same(pn2(combine([(2,root)]),2), 2, 'scalar multiplier')
    image = times(root, [[1],[2]])
    same(inner(image, image), 8/5, 'square root form')
    same(trace(times(ep(diagonal(b)),p)), .8, 'first-coordinate mass')
    epsilon = .25
    resolvent = 1/(1+epsilon*.5/.5)
    same(resolvent, .8, 'regularized diagonal entry')
    same(1-resolvent, .2, 'distance to limiting entry')


def trace_comparison():
    # Evaluate x*x and xx* separately. In a matrix-unit basis the relative
    # logarithm is log(p_i/p_j). The two integrands are different functions.
    weights = (.8, .2)
    def integrands(s):
        left = weights[1]*exp(-2*s*s)
        shifted = s+log(weights[1]/weights[0])
        right = weights[0]*exp(-2*shifted**2)
        return tuple((exp(-s)*v).real for v in (left,right))
    # x = E_01 times exp[-(s+K)^2] has x Omega supported in E_01.
    # x* Omega lies in E_10, so the K shift there is log(p_1/p_0).
    def integrate(h):
        radius = round(10/h)
        terms = (integrands(j*h) for j in range(-radius,radius+1))
        return [h*sum(column) for column in zip(*terms)]
    approximate = integrate(.025)
    exact = (weights[1]*sqrt(pi/2)*exp(1/8)).real
    print('Core trace quadrature', approximate, 'Gaussian',exact)
    same(approximate, [exact,exact], 'core trace quadrature')
    opposite=.025*sum(.8*exp(-s-2*(s+log(4))**2).real
                      for s in (.025*j for j in range(-400,401)))
    same(opposite/approximate[1],16,'transposed eigenvalue ratio')
    same(opposite,4.5446,'transposed integral',5e-5)


def trace_core():
    # In the spatial model K=log Delta acts diagonally on matrix units.
    # Integrate the two trace expressions independently for a finite sum
    # x_j f_j(r+K) in a two-level example.
    state = [.76,.24]
    om = ep(diagonal(state),.5)
    terms = [(mat(),x,t) for x,t in [(-.9,.3),(.3,-.4),(1.1,2)]]
    v = [times(a,om) for a,x,t in terms]
    u = [times(adj(a),om) for a,x,t in terms]
    def at(r):
        def func(i,z):
            a,x,t = terms[i]
            return exp(-(z-x)**2+1j*t*z)
        left = combine((func(i,r),b) for i,b in enumerate(v))
        right = [[sum(func(i,r+log(state[j]/state[k])).conjugate()*b[j][k]
                      for i,b in enumerate(u)) for k in range(2)] for j in range(2)]
        return inner(left,left),inner(right,right)
    totals = []
    for shift in (0,.43,-.75):
        h = .025
        rows = [tuple(h*exp(-i*h)*x for x in at(i*h-shift)) for i in range(-500,501)]
        a,b = (sum(col) for col in zip(*rows))
        same(a,b,'trace on opposite squares')
        totals.append(a)
        same(a,exp(-shift)*totals[0],'trace scaling')
    for state in [(.8,.2),(1.,0)]:
        for threshold in [.3,.7,2.1]:
            a = mat()
            lhs = 0
            for i,p in enumerate(state):
                for j,q in enumerate([.76,.24]):
                    if p>0:
                        cutoff = log(threshold*q/p)
                        lhs += abs(a[i][j])**2*q*exp(-cutoff)
            same(lhs,trace(times(ep(diagonal(state)),a,adj(a)))/threshold,
                 'degree one spectral tail')


def product_tests():
    for _ in range(12):
        a,b,y = mat(),mat(),mat()
        for p,q in [(4,4/3),(2,2),(4/3,4)]:
            le(pn2(times(a,b),1),pn2(a,p)*pn2(b,q),'conjugate Holder')
            modulus2 = eigen2(times(adj(a),a))
            dual = times(ep(modulus2,(p-2)/2),adj(a))
            same(trace(times(a,dual)),pn2(a,p)**p,'norming partner')
            same(pn2(dual,q),pn2(a,p)**(p-1),'norming partner dual norm')
        le(pn2(times(a,b),2),pn2(a,4)*pn2(b,4),'4 times 4')
        le(pn2(times(a,y),4/3),pn2(a,4)*pn2(y,2),'4 times 2')
        le(pn2(times(a,y,b),1),pn2(a,4)*pn2(y,2)*pn2(b,4),'sandwich')
        plus, minus = (combine([(1,a),(c,b)]) for c in [1,-1])
        le(pn2(plus,4)**4+pn2(minus,4)**4,
           8*(pn2(a,4)**4+pn2(b,4)**4),'uniform convexity')
        p,q = [list(zip([s,1-s],random_basis(2,rng))) for s in (.7,.24)]
        for z in (.25,.5+.9j,.75):
            h = times(ep(p,z),ep(q,1-z))
            same(trace(h),trace(times(ep(q,1-z),ep(p,z))),'analytic cyclicity')
            le(pn2(h,1),1,'interior Holder')
        for t in [0,.2,-.8]:
            same(pn2(rel(p,q,1j*t,a),4),pn2(a,4),'isometric group')
        for s in [.32,1]:
            d = list(zip([s,1-s],random_basis(2,rng)))
            lhs = rel(p,d,.25,times(y,ep(d,.25)))
            same(lhs,times(ep(p,.25),y,ep(d,0)),'supported quarter formula')
            same(rel(p,d,-.25,lhs),times(y,ep(d,.25)),'inverse quarter')


def geometry():
    # Normalizing the endpoints and checking the actual product domain
    # on finitely supported truncations of v_j = 1/j.
    for n in (1,10,100):
        v = [1/j for j in range(1,n+1)]
        dv = [j*x for j,x in enumerate(v,1)]
        same(sum(x*x for x in dv),n,'weighted domain cost')
        same([x/j for j,x in enumerate(dv,1)],v,'inverse on cut sequence')
    u,v = 1,9
    r = u/sqrt(u*v)
    same([r,v/sqrt(u*v)], [1/3,3],'normalized chart')
    same([log(r),log(1/r)], [-log(3),log(3)],'log chart')
    same([(w-1)/(w+1) for w in [r,1/r]],[-.5,.5],'circle endpoints')
    s = log(2)
    same([tanh(s/4),sinh(s/2)], [(sqrt(2)-1)/(sqrt(2)+1),1/(2*sqrt(2))],
         'three-translation parameters')
    same([sinh(s/2)/cosh(s/2),cosh(s/2)/sinh(s/2)],[1/3,3],'moving interval')
    for m in (1,2,20):
        for x in (-3,0,3):
            a=x/m
            le(abs(cos(a)-1),9/(2*m*m),'rotation diagonal')
            le(abs(m*sin(a)-x),27/(6*m*m),'rotation upper right')
            le(abs(sin(a)/m),3/m**2,'rotation lower left')
    s=2*acosh(sqrt(2))
    same(sinh(s/2),1,'unit imaginary entry')
    z=exp(-s).real
    unitary=[[1/sqrt(2),1/sqrt(2)],[1/sqrt(2),-1/sqrt(2)]]
    heat=times([[1,0],[0,z]],unitary)
    same(inner(heat,heat),exp(-s/2)*(exp(s/2)+exp(-3*s/2)),'two-level trace')
    same(round(inner(heat,heat).real,4),1.0294,'printed trace')
    same(inner(heat,heat),1+z*z,'squared singular values')
    unit=[[0,1],[0,0]]
    quarter=ep(diagonal([.5,.5]),.25)
    same(times(quarter,unit,quarter),combine([(1/sqrt(2),unit)]),'embedding')
    same(times(quarter,adj(unit),quarter),combine([(1/sqrt(2),adj(unit))]),
         'conjugate embedding')
    # A large normalized interval has endpoints 0 and infinity.
    for x in [.001,.04,.25,.5,.75,.998]:
        s = 2*acosh(1/sqrt(x))
        a = tanh(s/2)
        b = 1/a
        same((b-a)/b,x,'cross ratio')
        same(s,log((1+a)/(1-a)),'separation')
        g = [[cosh(s/2),sinh(s/2)],[sinh(s/2),cosh(s/2)]]
        d = [[exp(1j*pi/4),0],[0,exp(-1j*pi/4)]]
        r = [[cos(.5j*s),sin(.5j*s)],[-sin(.5j*s),cos(.5j*s)]]
        same(times(d,g,adj(d)),r,'imaginary dilation conjugacy')
        c=3
        energies=[0,2,2,3,4,5,5,9]
        heat=sum(exp(-2*s*u) for u in energies)
        z=s/pi
        shifted=sum(exp(-2*pi*z*(u-c/12)) for u in energies)
        same(heat,exp(-s*c/6)*shifted,'thermal shift')
        # Hilbert-Schmidt norm unaffected by the final unitary.
        unitary=random_basis(len(energies),rng)
        t=times(ep(diagonal([exp(-s*u).real for u in energies])),unitary)
        same(inner(t,t),heat,'heat times unitary')


def compare_routes():
    # Independent form of the three-translation continuation and its quarter-time
    # conjugation, checked in SL(2,C) where no coordinate is excluded.
    def path(a,b):
        t = [[1,a],[0,1]]
        return times(t,[[1,0],[-b,1]],t)
    for v in [-3.12,-.1,0,.2,2.9,.45+1.1j,1j*3]:
        rot = [[cos(v/2),sin(v/2)],[-sin(v/2),cos(v/2)]]
        same(path(tan(v/4),sin(v/2)),rot,'rotation as three translations')
    for s in [.01,.23,1.2,4.2]:
        p, q = tanh(s/4),sinh(s/2)
        g = [[cosh(s/2),sinh(s/2)],[sinh(s/2),cosh(s/2)]]
        same(path(p,-q),g,'real hyperbolic motion')
        for z in [0,-.25j,-.1-.49j,.03-.01j]:
            h = exp(-2*pi*z)
            d = [[exp(-pi*z),0],[0,exp(pi*z)]]
            dinv = [[exp(pi*z),0],[0,exp(-pi*z)]]
            same(path(p*h,-q/h),times(d,g,dinv),'conjugate translation arguments')
            le(0,(p*h).imag,'positive complex translation')
            le(0,(-q/h).imag,'positive complex conjugate translation')
        c,r = (tanh(s/2)+1/tanh(s/2))/2,(1/tanh(s/2)-tanh(s/2))/2
        for j in range(6):
            w = c+r*exp(2j*pi*j/6)
            same(abs((w-1)/(w+1)),exp(-s),'annular radius')
    same(round(257**.25/5,3),.801,'fourth norm example')
    same(round(2*acosh(sqrt(2)),3),1.763,'equal arc separation')
    same(round(exp(-4*acosh(sqrt(2))).real,4),.0294,'unit-level damping')
    # Check the fiber shift used in the direct trace proof and functional
    # derivative for each of several complex directions.
    state = [.8,.2]
    d = diagonal(state)
    om = ep(d,.5)
    terms = [(mat(),t) for t in [-.6,.17,2.1]]
    for s in [-2.6,0,1.7]:
        def y(r):
            return combine((exp(1j*t*r),times(a,om)) for a,t in terms)
        shift = [[sqrt(state[i]/state[j])*y(s-log(state[i]/state[j]))[i][j]
                  for j in range(2)] for i in range(2)]
        ystar = combine((exp(-1j*s*t),rel(d,d,-1j*t,times(adj(a),om)))
                        for a,t in terms)
        same(adj(shift),ystar,'Tomita fiber shift')
    for _ in range(6):
        a, b = mat(),mat()
        def fourth(t):
            y=combine([(1,a),(t,b)])
            return trace(times(adj(y),y,adj(y),y))
        h=.125
        derivative=(fourth(-2*h)-8*fourth(-h)+8*fourth(h)-fourth(2*h))/(12*h)
        same(derivative,4*trace(times(adj(a),a,adj(a),b)).real,'norm derivative')


def split():
    # The two off-diagonal sectors have independent complex phases.
    a,c = diagonal([.7,.3]),diagonal([.6,.4])
    p = diagonal([.42,.28,.18,.12])
    q = list(zip([.36,.24,.24,.16],random_basis(4,rng)))
    r=[]
    for i,j,u,v,z in [(0,3,.46,.16,.06j),(1,2,.24,.14,.04+.04j)]:
        for lam,w in eigen2([[u,z],[z.conjugate(),v]]):
            vec = [0]*4
            vec[i],vec[j]=w
            r.append((lam,vec))
    m=ep(r,.5)
    same(inner(m,m),1,'normalized amplitude')
    left=times(ep(p,-.25),m)
    right=times(m,ep(q,-.25))
    rp=times(left,adj(left))
    rq=times(adj(right),right)
    same(rp,times(ep(p,-.25),ep(r),ep(p,-.25)),'left square')
    same(rq,times(ep(q,-.25),ep(r),ep(q,-.25)),'right square')
    same(times(ep(p,.25),rp,ep(p,.25)),ep(r),'positive sandwich')
    rho=ep(r)
    same(trace(rho),1,'two detector probabilities')
    same(.46*.16-.06**2,.07,'first block determinant')
    same(.24*.14-2*.04**2,.0304,'second block determinant')
    same([rho[0][0]+rho[1][1],rho[2][2]+rho[3][3]],[.70,.30],'A weights')
    same([rho[0][0]+rho[2][2],rho[1][1]+rho[3][3]],[.60,.40],'C weights')
    same(ep(p),kprod(ep(a),ep(c)),'independent product')
    unit=[[0,1],[0,0]]
    probe=kprod(unit,unit)
    same(trace(times(rho,probe)),-.06j,'conjugate entry')
    same(trace(times(ep(p),probe)),0,'missing coherence')
    image=times(ep(p,.25),probe,ep(p,.25))
    same(round(image[0][3].real,6),.473814,'symmetric probe')
    same(round(rp[0][3].imag,6),.126632,'Riesz coefficient')
    same(inner(rp,image),-.06j,'conjugate first slot')
    for _ in range(12):
        x,y=mat(),mat()
        ja=times(ep(a,.25),x,ep(a,.25))
        jc=times(ep(c,.25),y,ep(c,.25))
        same(inner(rp,kprod(ja,jc)),trace(times(ep(r),kprod(x,y))),'tensor pairing')
    e=basis(2)
    units=[outer(x,y) for x in e for y in e]
    coeff=[[inner(rp,kprod(x,y)) for y in units] for x in units]
    same(inner(coeff,coeff),trace(times(rp,rp)),'HS tensor norm')
    same(rel(p,r,-.25,m),times(left,ep(r,.25)),'U negative quarter')
    same(rel(r,q,.25,m),times(ep(r,.25),right),'V positive quarter')
    same(rel(p,q,-.25,m),times(left,ep(q,.25)),'X negative quarter')
    for f,g,t,z in [(p,r,-.5,rp),(r,q,.5,rq),(p,q,-.5,rp)]:
        le(inner(m,rel(f,g,t,m)).real,sqrt(inner(z,z).real),'absolute moment')
    same(inner(m,rel(p,r,1,m)),1,'U first')
    same(inner(m,rel(r,q,-1,m)),1,'V inverse first')
    for t in [.01,-.2,.4]:
        xw=rel(p,q,1j*t,m)
        uw=rel(p,r,1j*t,m)
        vw=rel(r,q,-1j*t,m)
        same(rel(p,q,1j*t,vw),uw,'spatial cancellation')
        def err(v):
            return sqrt(sum(abs(j-k)**2 for u,w in zip(v,m) for j,k in zip(u,w)))
        le(err(xw),err(uw)+err(vw),'unitary increment')
    mean=sum(abs(inner(outer(u,v),m))**2*log(b/a) for a,u in p for b,v in q)
    same(mean,divergence(r,p)-divergence(r,q),'difference identity')


def change_base():
    e01 = [[0,1],[0,0]]
    e10 = adj(e01)
    same(times(e10,e01,e10),e10,'left then right multiplication')
    same(times(e10,times(e01,e10)),e10,'right then left multiplication')
    rates = diagonal([.8,.2])
    unit = diagonal([.5,.5])
    t = pi/log(4)
    same(times(ep(rates,1j*t),ep(unit,-1j*t)),
         ep(diagonal([8/5,2/5]),1j*t),'relative multiplier')
    same(rel(rates,rates,1j*t,e01), [[0,-1],[0,0]], 'nontrivial action')
    for n, diagonal_entries in [(2,[1,0]),(5,[1,1])]:
        cut = spectral(rates,lambda b: int(1/n<=b<=n))
        same(cut,ep(diagonal(diagonal_entries)),'window with endpoint')
    w = list(zip([.78,.22],random_basis(2,rng)))
    g = list(zip([.23,.77],random_basis(2,rng)))
    def cocycle(t):
        return times(ep(g,1j*t),ep(w,-1j*t))
    a=mat()
    for t in [-.4,.73]:
        for q in [.02,-.19,1.29]:
            same(times(adj(cocycle(-q)),rel(g,g,-1j*q,a),cocycle(-q)),
                 rel(w,w,-1j*q,a),'fixed operators under change of reference')
            same(times(adj(cocycle(-q)),cocycle(t-q)),rel(w,w,-1j*q,cocycle(t)),
                 'translation cocycle orientation')
            same(times(cocycle(t),rel(w,w,1j*t,a)),rel(g,w,1j*t,a),
                 'density unitaries under reference change')
    for n in [1,2,3,9]:
        p = spectral(g,lambda b: int(1/n<=b<=n))
        d = spectral(g,lambda b: b**(-.5) if 1/n<=b<=n else 0)
        same(times(d,spectral(g,lambda b:min(b,n)),d),p,'trace recovery projection')


def exercises():
    same(sum(exp(-log(3/x)) for x in [.8,.2]),1/3,'density count')
    same(sum(exp(-log(81/x)) for x in [.8,.2]),1/81,'fourth root count')
    same(2*acosh(1/sqrt(8/9)),log(2),'inner marks')
    same(exp(-4*log(2)),1/16,'dimension two')
    same(exp(-8*acosh(3)),(3-2*sqrt(2))**8,'exchanged weight')
    same(round(exp(-8*acosh(3)).real*1e7,2),7.51,'exchanged rounding')
    same(1/sqrt(9999+1),.01,'tail threshold')
    le(.01,1/sqrt(9998+1),'previous tail insufficient')
    same(sum(4**(-j) for j in range(1,50)),1/3,'geometric normalization')
    same(sqrt(sum(4**(-j) for j in range(7,50))),2**(-6)/sqrt(3),'tail length')
    le(2**(-7),.01,'geometric cutoff')
    le(.01,2**(-6),'previous geometric cutoff insufficient')
    for p in [.75,.5,.999]:
        r = diagonal([p,1-p])
        q = diagonal([.5,.5])
        m = ep(r,.5)
        y = times(ep(q,-.25),m)
        right=times(m,ep(q,-.25))
        same(right,y,'fair reference on both sides')
        same(times(adj(right),right),times(y,adj(y)),'both endpoint squares')
        a = times(y,adj(y))
        same(a,combine([(sqrt(2),ep(r))]),'R with a fair reference')
        same(pn2(y,4),(2*(p*p+(1-p)**2))**.25,'fourth norm of endpoint')
        first = inner(m,rel(q,r,1,m))
        moment = inner(m,rel(q,r,-.5,m)).real
        abslog = sum(u*abs(log(.5/u)) for u in [p,1-p])
        same(first,1,'first moment')
        le(moment,pn2(a,2),'inverse half moment')
        if p==.75:
            same(pn2(a,2)**2,5/4,'endpoint squared norm')
            same(round(pn2(a,2)-moment,3),.023,'strict slack')
            same(inner(m,rel(r,q,.5,m)),moment,'opposite half moment')
            same(round(moment,3),1.095,'moment rounding')
            same(round(abslog,3),.477,'absolute logarithm rounding')
            same(round(pn2(a,2),3),1.118,'endpoint bound rounding')
        elif p==.5:
            same([moment,pn2(a,2),abslog],[1,1,0],'equal weights')


def reader_checks():
    # spanunit: a Hermitian contraction with non-real off-diagonal.
    one=[[1,0],[0,1]]
    b=[[.25,.5j],[-.5j,-.25]]
    d=combine([(sqrt(11/16),one)])
    u=combine([(1,b),(1j,d)])
    same(times(u,adj(u)),one,'unitary in commutant')
    same(times(adj(u),u),one,'unitary reversed product')
    same(combine([(.5,u),(.5,adj(u))]),b,'real Hermitian part')
    # formrecover: compare the variational objective to a direct inverse.
    a=[[2,1j],[-1j,1]]
    r=[[.4,-.2j],[.2j,.6]]
    same(times(combine([(1,a),(1,one)]),r),one,'recover matrix')
    for v in [[[1],[0]],[[0],[1]],[[1],[1]],[[1],[1j]]]:
        w=times(r,v)
        def objective(y):
            return 2*inner(v,y).real-inner(y,y).real-inner(y,times(a,y)).real
        same(objective(w),inner(v,w),'resolvent supremum attained')
        for z in [v,[[0],[0]],[[1j],[1]]]:
            le(objective(z),objective(w),'trial below maximum')
    # transcut: entrywise conjugation J and a non-real rank-one cut.
    p=[[.5,.5j],[-.5j,.5]]
    y=[[1,1j],[0,3]]
    def conj(z):
        return [[v.conjugate() for v in row] for row in z]
    q=conj(p)
    trans=conj(adj(y))
    same(times(q,q),q,'cut after conjugation')
    same(times(trans,q),conj(times(adj(y),p)),'right cut from adjoint')
    same(pn2(times(trans,q),2),pn2(times(adj(y),p),2),'rank-one cut norm')
    same(2-trace(q),2-trace(p),'same cut loss')
    le(1,pn2(combine([(1,times(trans,q)),(-1,times(q,trans))]),2),
       'cut on opposite side differs')


first_examples()

# Chapter 11.2. Independent equal-time test on a free fermion ring.
from decimal import Decimal as D, localcontext


def dsin(x):
    term=ans=x
    j=1
    while term:
        term*=-x*x/((2*j)*(2*j+1))
        new=ans+term
        if new==ans:
            break
        ans=new
        j+=1
    return ans


def jacobi(block):
    # Cyclic real rotations. The columns of v are eigenvectors of block.
    n=len(block)
    a=[row[:] for row in block]
    v=[[D(int(i==j)) for j in range(n)] for i in range(n)]
    tol=D('1e-53')
    for sweep in range(90):
        changed=False
        for i in range(n):
            for j in range(i+1,n):
                b=a[i][j]
                if abs(b)<tol:
                    continue
                changed=True
                z=(a[j][j]-a[i][i])/(2*b)
                t=(1 if z>=0 else -1)/(abs(z)+(1+z*z).sqrt())
                c=1/(1+t*t).sqrt()
                s=t*c
                a[i][i]-=t*b
                a[j][j]+=t*b
                a[i][j]=a[j][i]=D(0)
                for k in range(n):
                    if k not in (i,j):
                        p,q=a[k][i],a[k][j]
                        a[i][k]=a[k][i]=c*p-s*q
                        a[j][k]=a[k][j]=s*p+c*q
                    p,q=v[k][i],v[k][j]
                    v[k][i]=c*p-s*q
                    v[k][j]=s*p+c*q
        if not changed:
            return [a[i][i] for i in range(n)],v
    raise ArithmeticError("Jacobi tolerance not reached")


def dmul(a,b):
    columns=list(zip(*b))
    return [[sum(x*y for x,y in zip(r,col)) for col in columns] for r in a]


def even_trace(squares):
    plus=minus=D(1)
    for t in squares:
        plus*=1+t
        minus*=1-t
    return (plus*plus+minus*minus)/2


def ring_reading(n,length,gap):
    # Arc C is a translation of A. They have identical internal blocks.
    dpi=D('3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342')
    cache={0:D('.5')}
    def entry(d):
        d=abs(d)
        if d not in cache:
            cache[d]=(0,1,0,-1)[d%4]/(n*dsin(dpi*d/n))
        return cache[d]
    a=[[entry(i-j) for j in range(length)] for i in range(length)]
    x=[[entry(i-j-length-gap) for j in range(length)] for i in range(length)]
    eigen,v=jacobi(a)
    assert min(eigen)>0 and max(eigen)<1
    r=[1/(t*(1-t)).sqrt().sqrt() for t in eigen]
    vxv=dmul(dmul(list(zip(*v)),x),v)
    k=[[ri*t*rj for t,rj in zip(row,r)] for row,ri in zip(vxv,r)]
    squares,_=jacobi(dmul(k,list(zip(*k))))
    assert min(squares)>-D('1e-42')
    squares.sort(reverse=True)
    xgeom=(dsin(dpi*length/n)/dsin(dpi*(length+gap)/n))**2
    z=xgeom.sqrt()/(1+(1-xgeom).sqrt())
    return squares,z


def check_rings():
    with localcontext() as ctx:
        ctx.prec=60
        same(even_trace([D('.25')]),D('1.0625'),'one particle and hole')
        same(1/(16*sin(pi/16)).real,.320364,'nearest sites',5e-7)
        same(1/sqrt(2),.707107,'mode length',5e-7)
        for n,gap,largest,second,heat in [
                (16,4,'.397095','.046035',None),
                (32,8,'.411057','.064838','1.184118'),
                (64,16,'.413496','.069705','1.190480'),
                (128,32,'.414036','.070733','1.191918'),
                (96,12,'.465276',None,None)]:
            sq,z=ring_reading(n,n//4,gap)
            h=even_trace(sq)
            prediction=even_trace([z**(4*j+2) for j in range(64) for _ in range(2)])
            print('ring',n,gap,*(f'{t:.12f}' for t in
                  (sq[0].sqrt(),sq[2].sqrt(),h,z,z**3,prediction)))
            for j in [0,1]:
                same(sq[j].sqrt(),D(largest),'first pair',D('5e-7'))
                if second:
                    same(sq[j+2].sqrt(),D(second),'second pair',D('5e-7'))
            if heat:
                same(h,D(heat),'even trace',D('5e-7'))
            if n==96:
                same(z,D('.465667'),'unequal gaps',D('5e-7'))
                same(z-sq[0].sqrt(),D('.00039007'),'unequal deficit',D('5e-9'))
            else:
                same(z,D(2).sqrt()-1,'equal gaps',D('1e-54'))
                same(z**3,D('.071068'),'second limit',D('5e-7'))
                same(prediction,D('1.192391'),'even limit',D('5e-7'))
            if n==128:
                same(z-sq[0].sqrt(),D('.000177'),'first deficit',D('5e-7'))
                same(z**3-sq[2].sqrt(),D('.000335'),'second deficit',D('5e-7'))
                same(prediction-h,D('.000474'),'heat deficit',D('5e-7'))



def check_ray_heat():
    for s in (log(2),.01,1.,2.,3.):
        p=tanh(s/4)
        q=sinh(s/2)
        a=1+p
        b=1+a*q
        same(b,exp(s/2).real,'middle heat denominator')
        same(p+a/b,1.,'restored exponential')
        same(1/b,exp(-s/2).real,'ray heat amplitude')
        for k in (.125,.5,1.,2.,5.):
            psi=sqrt(2)*exp(-k).real
            h=1e-5
            left=(k-h)*(-psi*exp(h).real)
            right=(k+h)*(-psi*exp(-h).real)
            hhat=(left-right)/(2*h)
            same((k*psi+hhat)/2,psi/2,'rotation eigenvector')
            def u(t):
                r=1+a*t
                return exp(-a*k/r).real/r
            diff=(u(q+h)-u(q-h))/(2*h)
            same(diff,(k*(a/b)**2-a/b)*u(q),'middle heat equation')
            same(exp(-p*k).real*sqrt(2)*u(q),exp(-s/2).real*psi,
                 'three factors on a vector')
    p=tanh(log(2)/4)
    q=sinh(log(2)/2)
    same([p,q,(1+p)*q,1/(1+(1+p)*q)],
         [.171573,.353553,.414214,.707107],'log two example',5e-7)
    # Midpoints in the norm integral, with exponentially small omitted tail.
    step=.0001
    mass=sum(2*exp(-2*(j+.5)*step).real*step for j in range(200000))
    same(mass,1.,'wave function norm',3e-9)


check_ray_heat()
check_rings()
trace_comparison()
trace_core()
product_tests()
geometry()
compare_routes()
split()
change_base()
exercises()
reader_checks()
print(f'Passed {count} scalar checks.')
