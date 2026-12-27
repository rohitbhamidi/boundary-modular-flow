"""Independent standard-library numerical checks for Chapter 2."""
from fractions import Fraction
from math import exp, hypot, inf, log, log1p, sqrt
from random import Random


TOL = 2e-10
checks = 0
worst = (0., "")
L = log(2)


def same(a, b, note):
    global checks, worst
    if isinstance(a, (list, tuple)):
        if len(a) != len(b):
            raise AssertionError((note, a, b))
        for x, y in zip(a, b):
            same(x, y, note)
        return
    if a != b and not abs(a-b) < TOL:
        raise AssertionError((note, a, b))
    if a != b and abs(a-b) > worst[0]:
        worst = abs(a-b), note
    checks += 1


def adj(m):
    return [[z.conjugate() for z in row] for row in zip(*m)]


def dot(x, y):
    return sum(a.conjugate()*b for a, b in zip(x, y, strict=True))


def times(a, *factors):
    for b in factors:
        a = [[sum(u*v for u, v in zip(row, col, strict=True))
              for col in zip(*b)] for row in a]
    return a


def combine(terms):
    terms = list(terms)
    x = terms[0][1]
    return [[sum(w*m[i][j] for w, m in terms) for j in range(len(x[0]))]
            for i in range(len(x))]


def outer(x, y):
    return [[a*b.conjugate() for b in y] for a in x]


def inner(a, b):
    return sum(dot(x, y) for x, y in zip(a, b, strict=True))


def tensor(x, y):
    return [a*b for a in x for b in y]


def trace(m):
    return sum(row[i] for i, row in enumerate(m))


def unit(x):
    norm = sqrt(dot(x, x).real)
    return [a/norm for a in x]


def basis(n):
    return [[int(i == j) for i in range(n)] for j in range(n)]


def random_basis(n, rng):
    out = []
    for _ in range(n):
        v = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(n)]
        for u in out:
            x = dot(u, v)
            v = [a-x*b for a,b in zip(v,u)]
        out.append(unit(v))
    return out


def spectral(e, func=lambda x: x):
    return combine((func(x), outer(u, u)) for x,u in e if x > 0)


def entropy(e):
    return sum(-x*log(x) for x,u in e if x > 0)


def bern(t):
    return entropy([(t, None), (1-t, None)])


def soft(x):
    return max(x, 0) + log1p(exp(-abs(x)))


def logistic(x):
    return exp(-soft(x))


def divergence(r, s):
    total = 0.
    for x, a in r:
        for y, b in s:
            weight = x*abs(dot(a,b))**2
            if weight > 0 and y == 0:
                if weight > 1e-20:
                    return inf
            elif weight > 0:
                total += weight*log(x/y)
    return total


def eigen2(m):
    a, d, z = m[0][0].real, m[1][1].real, m[0][1]
    if abs(z) < 1e-14:
        e = list(zip([a,d], basis(2)))
    else:
        r = hypot(a-d, 2*abs(z))
        x, y = (a+d+r)/2, (a+d-r)/2
        v = unit([z, x-a] if d > a else [x-d, z.conjugate()])
        e = [(x, v), (y, [-v[1].conjugate(), v[0].conjugate()])]
    same(spectral(e), m, 'two-dimensional spectral reconstruction')
    return e


def references(m):
    a = [[sum(m[2*i+j][2*k+j] for j in range(2))
          for k in range(2)] for i in range(2)]
    b = [[sum(m[2*i+j][2*i+k] for i in range(2))
          for k in range(2)] for j in range(2)]
    ax, bx = eigen2(a), eigen2(b)
    ref = [(x*y,tensor(u,v)) for x,u in ax for y,v in bx]
    return ref, entropy(ax)+entropy(bx)


def experiment(left, right, weights):
    r, n = list(zip(weights, left)), list(zip(weights, right))
    m = combine((sqrt(x), outer(u, v)) for x,u,v in zip(weights, left, right))
    rho, nu = times(m, adj(m)), times(adj(m), m)
    same(rho, spectral(r), 'left SVD')
    same(nu, spectral(n), 'right SVD')
    tau = [[sum(row[i]*row[j].conjugate() for row in m)
            for j in range(4)] for i in range(4)]
    same(tau, list(zip(*nu)), 'physical right transpose')
    rp, hleft = references(rho)
    rn, hright = references(tau)
    rq = [(x,[a.conjugate() for a in v]) for x,v in rn]
    p, q = spectral(rp), spectral(rq)
    same(q, list(zip(*spectral(rn))), 'right product transpose')
    pr, pn, pp, pq = [spectral(e, lambda x: 1) for e in (r,n,rp,rq)]
    same(times(pp, pr), pr, 'left support')
    same(times(pq, pn), pn, 'right support')
    same(times(pp, m, pq), m, 'amplitude support')
    ia, ib = divergence(r, rp), divergence(n, rq)
    same(ib, divergence([(x,[a.conjugate() for a in v]) for x,v in n], rn),
         'right relative entropy')
    same([ia, ib], [hleft-entropy(r), hright-entropy(n)], 'mutual information')
    if min(ia, ib) < -TOL:
        raise AssertionError('negative divergence')
    for x, e, y, f in [(rho,r,p,rp), (nu,n,q,rq)]:
        same(inner(x,spectral(e,log))-inner(x,spectral(f,log)),
             divergence(e,f), 'overlap formula')
        if abs(divergence(e,f)) < 1e-12:
            same(x, y, 'zero divergence')
    law, delta, generator = [], [], []
    for a, u in rp:
        for b, v in rq:
            e = outer(u,v)
            c = inner(e,m)
            if a <= 0 or b <= 0:
                same(c, 0, 'zero support coefficient')
                continue
            d = log(b)-log(a)
            same(logistic(d), a/(a+b), 'logistic')
            same(soft(d)-soft(-d), d, 'softplus symmetry')
            law.append((abs(c)**2, d, a, b))
            delta.append((c*a/b, e))
            generator.append((-c*d, e))
    same(combine(delta), times(p,m,spectral(rq, lambda x: 1/x)), 'relative action')
    same(combine(generator), combine([(1,times(spectral(rp,log),m)),
                                      (-1,times(m,spectral(rq,log)))]), 'log action')
    mass = sum(w for w,d,a,b in law)
    avg = sum(w*d for w,d,a,b in law)
    pos = sum(w*soft(d) for w,d,a,b in law)
    neg = sum(w*soft(-d) for w,d,a,b in law)
    total = sum(w*log(a+b) for w,d,a,b in law)
    same(mass, 1, 'spectral law')
    same(avg, ia-ib, 'mean log ratio')
    same(pos-neg, avg, 'difference of softplus means')
    residual = ia-pos
    same(residual, ib-neg, 'residual symmetry')
    same(-total-residual, entropy(r), 'entropy identity')
    upr = inner(m,times(p,m,spectral(n,lambda x: 1/x)))
    inv = inner(m,times(spectral(r,lambda x: 1/x),m,q))
    same([upr,inv], [trace(times(p,pr)),trace(times(q,pn))], 'support moments')
    for z, small, big in [(upr,r,rp),(inv,n,rq)]:
        if z.real > 1 + TOL or z.real < 0:
            raise AssertionError(('moment bounds',z))
        same(abs(z-1) < 1e-11,
             sum(x > 0 for x,u in small) == sum(x > 0 for x,u in big),
             'moment equality')
    return [entropy(r),ia,ib,avg,pos,total,residual,upr.real,inv.real]


def showcase(title, left, right, weights, answer):
    report = experiment(left,right,weights)
    same(report,answer,title)
    print(f'{title:18} ' + ' '.join(f'{x: .7f}' for x in report))


def chapter_checks():
    std = basis(4)
    singlet = [unit([0,1,-1,0]), std[0], std[3], unit([0,1,1,0])]
    left = experiment(singlet, std, [1,0,0,0])
    right = experiment(std, singlet, [1,0,0,0])
    same(left, [0,2*L,0,2*L,log(5),log(1.25),log(.8),.25,1], 'singlet left')
    same(right, [0,0,2*L,-2*L,log(1.25),log(1.25),log(.8),1,.25], 'singlet right')
    for t in [1.,.5,.001,.000001,0.]:
        weights = [(2-t)/4,t/4,t/4,(2-t)/4]
        h = L+bern(t/2)
        moment = 1 if t>0 else .5
        same(experiment(std,std,weights),
             [h,2*L-h,2*L-h,0,L,-L,L-h,moment,moment], 'support discontinuity')
    rng = Random(314159)
    for m,n in [(4,8),(3,2)]:
        left, right = random_basis(m,rng), random_basis(n,rng)
        mat = [unit([complex(rng.random(),rng.random()) for _ in range(n)])
               for _ in range(m)]
        mat = combine([(1/sqrt(m),mat)])
        ket = [a for row in mat for a in row]
        coord = [[dot(tensor(u,v),ket) for v in right] for u in left]
        same(coord, times(adj(list(zip(*left))), mat, adj(right)), 'basis change')
        same(inner(coord,coord), 1, 'preservation of normalization')
        same(trace(times(adj(coord),mat)), trace(times(mat,adj(coord))), 'rectangular trace')
    x,y = basis(2)
    same(divergence([(1,x),(0,y)], [(.9,x),(.1,y)]), .10536051565782628, 'certain up')
    same(divergence([(1,x),(0,y)], [(1,unit([1,1])),(0,unit([1,-1]))]), inf,
         'nonparallel pure states')
    row = [unit([1,1j])]
    v = list(zip(*row))
    same(times(outer(row[0],row[0]),v),v,'physical right outcome')
    same(times(adj(row),row,v),[[0],[0]],'conjugate outcome')


def teaching_examples():
    # Delayed pulses, directed record cost and finite tallies.
    same(.5*.5 + .5*.5, .5, 'matches after delay')
    same((499*log(.5/.25)+501*log(.5/.25))/1000, L, 'observed cells')
    # The two passes use the same order 00, 01, 10, 11 for each pair.
    g = [0.] * 16
    g[0] = g[15] = 1/sqrt(2)
    same(dot(g, g), 1, 'GHZ norm')
    pure = outer(g, g)
    left = [[sum(pure[4*i+k][4*j+k] for k in range(4))
             for j in range(4)] for i in range(4)]
    right = [[sum(pure[4*k+i][4*k+j] for k in range(4))
              for j in range(4)] for i in range(4)]
    # Diagonal singular values readable directly from the ket.
    coeff = [g[5*i] for i in range(4)]
    values = [(x*x,u) for x,u in zip(coeff,basis(4))]
    same(left, spectral(values), 'direct partial trace left')
    same(right, spectral(values), 'direct partial trace right')
    same(entropy(values), L, 'GHZ spectrum')
    prod, _ = references(left)
    same(entropy(prod)-entropy(values), L, 'independent pair entropy increase')
    same(spectral(prod)[1][1], .25, 'missing correlated cell')
    same(left[1][1], 0, 'absent actual outcome')
    # Recombine published central values, without fitting an uncertainty.
    extreme = [.35, .35]
    coherence = .215
    f = sum(extreme)/2 + coherence
    same(f, .565, 'Sackett Table 1')
    same(1-.57, .43, 'reported fidelity shortfall')
    same(1/sqrt(2)**2, .5, 'singlet weight')
    # The ideal outcome projector is checked in the two extreme directions.
    target = unit([1,1])
    block = [[.35,coherence],[coherence,.35]]
    same(inner(outer(target,target),block), f, 'fidelity as projection')
    # Noncommuting density matrices. Compare the trace and auxiliary tables.
    up, down = basis(2)
    first = [(1,up),(0,down)]
    second = [(.75,unit([1,1])),(.25,unit([1,-1]))]
    overlap = [[abs(dot(u,v))**2 for y,v in second] for x,u in first]
    actual = [[x*z for z in row] for (x,u),row in zip(first,overlap)]
    forecast = [[y*z for (y,v),z in zip(second,row)] for row in overlap]
    same(actual, [[.5,.5],[0,0]], 'first auxiliary table')
    same(forecast, [[.375,.125],[.375,.125]], 'second auxiliary table')
    same(spectral(second)[0][1], .25, 'reference coherence')
    cost = divergence(first,second)
    same(cost, .5*log(16/3), 'auxiliary cost')
    direct = inner(spectral(first), spectral(first,log))
    direct -= inner(spectral(first), spectral(second,log))
    same(direct, cost, 'noncommuting trace')
    same(divergence(first,[(.01,up),(.99,down)]), log(100), 'rare prediction')
    same(divergence(first,[(0,up),(1,down)]), inf, 'forbidden prediction')
    # Rectangular example, one unmatched zero mode.
    rect = [[1,0,0],[0,0,0]]
    same(times(rect,adj(rect)), [[1,0],[0,0]], 'rectangular left')
    same(times(adj(rect),rect), [[1,0,0],[0,0,0],[0,0,0]], 'rectangular right')
    same(.25/.5, .5, 'example multiplier')
    rare = [.49975,.00025,.00025,.49975]
    same(sum(.25 for x in rare if x >= .001), .5, 'thresholded mass')
    same(sum(.25 for x in rare if x > 0), 1, 'exact positive support')


def figure_grid():
    ghz = [Fraction(1, 2), 0, 0, Fraction(1, 2)]
    for k in range(1001):
        p = Fraction(k, 1000)
        actual = [(1-p)*x + p/4 for x in ghz]
        supported = [(2-p)/4, p/4, p/4, (2-p)/4]
        if actual != supported or min(actual) < 0 or sum(actual) != 1:
            raise AssertionError(('Figure 2.1 probabilities', k, actual))
        rows = [sum(actual[:2]), sum(actual[2:])]
        cols = [sum(actual[::2]), sum(actual[1::2])]
        ref = tensor(rows, cols)
        retained = [x if a > 0 else 0 for a, x in zip(actual, ref)]
        target = [1/4]*4 if k else [1/4, 0, 0, 1/4]
        if retained != target or sum(retained) != (1 if k else 1/2):
            raise AssertionError(('Figure 2.1 retained reference', k, retained))
    print('PASS: exact support and probabilities at all 1,001 positions in Figure 2.1.')


def run():
    std = basis(4)
    a,b,c,d = std
    bell = [unit([1,0,0,1]),b,c,unit([1,0,0,-1])]
    one = [1.,0,0,0]
    print('                   S(AC)       I(AC)      I(BD)      mean D     soft(D)    ln(p+q)    residual   U          inverse V')
    showcase('product',std,std,one,[0,0,0,0,L,L,-L,1,1])
    showcase('GHZ',std,std,[.5,0,0,.5],[L,L,L,0,L,-L,0,.5,.5])
    h = .5623351446188083
    showcase('biased GHZ',std,std,[.25,0,0,.75],
             [h,h,h,0,L,L-2*h,h-L,.625,.625])
    showcase('Bell on AC',bell,std,one,[0,2*L,0,2*L,log(5),log(1.25),-log(1.25),.25,1])
    showcase('Bell on BD',std,bell,one,[0,0,2*L,-2*L,log(1.25),log(1.25),-log(1.25),1,.25])
    showcase('two local Bells',bell,bell,one,[0,2*L,2*L,0,L,-L,L,.25,.25])
    showcase('two crossed Bells',std,std,[.25]*4,[2*L,0,0,0,L,-L,-L,1,1])
    row = [unit([1,1j])]
    nu = times(adj(row),row)
    tau = outer(row[0],row[0])
    same(nu,[[.5,.5j],[-.5j,.5]],'complex row')
    same(tau,list(zip(*nu)),'complex row physical state')
    same(inner(nu,tau),0,'wrong conjugate gives orthogonal state')
    aa,bb = basis(2)
    uniform = [(.5,aa),(.5,bb)]
    biased = [(.75,aa),(.25,bb)]
    fixed = [(1,aa),(0,bb)]
    same(divergence(biased,uniform),.130812035941137,'biased vs fair')
    same(divergence(uniform,biased),.14384103622589042,'fair vs biased')
    same(divergence(fixed,uniform),L,'strict support')
    same(divergence(uniform,fixed),inf,'infinite divergence')
    same(divergence(uniform,[(.5,unit([1,1j])),(.5,unit([1,-1j]))]),0,'degenerate eigenbasis')
    for t in [0.,1e-7,.1,.25,.5,.9,1-1e-7,1.]:
        x = experiment(std,std,[t,0,0,1-t])
        h = bern(t)
        same(x,[h,h,h,0,L,L-2*h,h-L,t*t+(1-t)**2,t*t+(1-t)**2], 'GHZ limits')
    for x in [-1000,-64,-1,0,1,64,1000]:
        same(soft(x)-soft(-x),x,'stable softplus')
        same(logistic(x)+logistic(-x),1,'logistic limits')
    rng = Random(917)
    for _ in range(8):
        for rank in [1,2,3,4]:
            left, right = random_basis(4,rng), random_basis(4,rng)
            z = [rng.uniform(.05,1) if i<rank else 0 for i in range(4)]
            w = [x/sum(z) for x in z]
            x = experiment(left,right,w)
            reverse = [[z.conjugate() for z in v] for v in right]
            back = [[z.conjugate() for z in v] for v in left]
            y = experiment(reverse,back,w)
            same([x[0],x[1],x[2],x[3],x[6],x[7],x[8]],
                 [y[0],y[2],y[1],-y[3],y[6],y[8],y[7]], 'side interchange')
    chapter_checks()
    teaching_examples()
    print('Maximum absolute difference %.3g (%s).' % worst)
    print(f'PASS: {checks} scalar comparisons at absolute tolerance {TOL:g}.')
    figure_grid()


if __name__ == '__main__':
    run()
