"""Chapter 13 author checks. All calculations use the standard library."""
from math import pi, exp, log, sqrt, sin, cosh, gamma
from cmath import exp as e, log as ln
from itertools import product
from random import Random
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



rng = Random(2491)
a, h = .25, .125
count = 0


def check(x, y, label, tolerance=2e-10):
    global count
    if isinstance(x, list):
        for p, q in zip(x, y, strict=True):
            check(p, q, label, tolerance)
        return
    assert abs(x-y) < tolerance*max(1, abs(y)), (x, y, label)
    count += 1


def le(x, y, label):
    global count
    assert x <= y + 1e-9*max(1, abs(y)), (x, y, label)
    count += 1


def Gamma(z):
    # Euler's recurrence, then logarithmic Stirling at real part >= 20.
    q = 1
    while z.real < 20:
        q *= z
        z += 1
    coeff = (1/12, -1/360, 1/1260, -1/1680, 1/1188, -691/360360)
    return sqrt(2*pi)*e((z-.5)*ln(z)-z+sum(x/z**(2*i+1)
                        for i,x in enumerate(coeff)))/q


def k(t):
    return abs(Gamma(h+1j*t))**2/(2*pi*gamma(a))


def b(x):
    return (2*cosh(x/2))**-a


def w(x):
    return 1/(1+exp(-x))


def randmat():
    return [[complex(rng.gauss(0,1), rng.gauss(0,1)) for _ in range(2)]
            for _ in range(2)]


def sq(B):
    return inner(B,B).real


def quart(B):
    return sq(times(adj(B),B))


def scale(x,B):
    return combine([(x,B)])


def four(Y):
    return trace(times(Y[0],adj(Y[1]),Y[2],adj(Y[3])))


def kernel_tests():
    for x in (.125,.25,.5,1,1.5,2,3,9):
        check(Gamma(x), gamma(x), 'real gamma')
    for x in (-24,-15,-9,-4,-1,-.1,0,.1,1,4,9,15,24):
        check(sum(w*e(1j*x*t) for t,w in grid), b(x), 'beta inversion')
        check(b(x)*exp(-h*x), w(-x)**a, 'right logistic')
        check(b(x)*exp(h*x), w(x)**a, 'left logistic')
    for n in range(6):
        z=1j*(h+n)
        d=1e-6
        def kernel_at(t):
            return Gamma(h+1j*t)*Gamma(h-1j*t)/(2*pi*gamma(a))
        residue=(kernel_at(z+d)-kernel_at(z-d))*d/2
        check(residue,(-1)**n*gamma(a+n)/(2j*pi*gamma(n+1)*gamma(a)), 'residue')


def matrix_tests(j):
    p,q=rng.uniform(.01,.99),rng.uniform(.01,.99)
    P=list(zip((p,1-p),random_basis(2,rng)))
    Q=list(zip((q,1-q),random_basis(2,rng)))
    B=randmat()
    M=scale(1/sqrt(sq(B)),B)
    axes=[(i,k,log(i/k),outer(u,v)) for i,u in P for k,v in Q]
    def apply(f,A=M):
        return combine((f(x)*inner(m,A),m) for i,k,x,m in axes)
    def power(R,t):
        return spectral(R,lambda x:x**t)
    def L(A):
        return times(power(P,a),A)
    def R(A):
        return times(A,power(Q,a))
    def leg(r):
        return times(power(P,-r),M,power(Q,r-a))
    def sharp(r):
        return adj(leg(r.conjugate()))
    def orbit(t,A):
        return times(power(P,1j*t),A,power(Q,-1j*t))
    def gs(z,n,A):
        return apply(lambda x:e(1j*z*x-x*x/(4*n)),A)
    U,V=leg(a),leg(0)
    check(L(U),M,'endpoint left')
    check(R(V),M,'endpoint right')
    for n in (1,4,100):
        check(gs(-1j*a,n,U),gs(0,n,V),'bridge')
    for u in (0,h/2,h,1.5*h,a):
        for t in (-2,-.03,0,.3,2):
            r=u+1j*t
            A=leg(r)
            check(A,orbit(-t,leg(u)),'orbit sign')
            check(R(A),apply(lambda x:e(-r*x)),'R')
            check(L(A),apply(lambda x:e((a-r)*x)),'L')
            check(sharp(r),times(power(Q,r-a),adj(M),power(P,-r)),'reflected')
            le(quart(A),quart(V)**(1-4*u)*quart(U)**(4*u),'three lines')
            def diff(z):
                return quart(combine([(1,gs(-1j*(a-z),3,U)),(-1,gs(-1j*(a-z),8,U))]))
            le(diff(r),diff(0)**(1-4*u)*diff(a)**(4*u),'three lines differences')
    H=combine(((i+k)**-a*inner(m,M),m) for i,k,x,m in axes)
    check(R(H),apply(lambda x:w(-x)**a),'H right')
    check(L(H),apply(lambda x:w(x)**a),'H left')
    check(apply(lambda x:w(x)**a,U),H,'endpoint 1/4')
    check(apply(lambda x:w(-x)**a,V),H,'endpoint 1/4 reflected')
    HL=apply(lambda x:w(x)**.75,H)
    HR=apply(lambda x:w(-x)**.75,H)
    check(L(HL),apply(w),'weighted left')
    check(R(HR),apply(lambda x:w(-x)),'weighted right')
    le(max(quart(HL),quart(HR)),4*quart(H),'3/4 bound')
    le(quart(H),4*min(quart(U),quart(V)),'1/4 bound')
    le(quart(H),.5*sqrt(quart(U)*quart(V)),'four-leg bound')
    D=randmat()
    J=times(power(P,a),adj(D),power(P,a))
    for y in (0,1):
        r=[rng.uniform(0,a)+1j*y*rng.uniform(-1,1) for i in range(4)]
        row=times(leg(r[0]),sharp(r[1]))
        row43=times(leg(r[3].conjugate()),sharp(r[2].conjugate()))
        check(inner(J,row),inner(apply(lambda x:e((a-r[1].conjugate())*x)),
                                  times(D,apply(lambda x:e((a-r[0])*x)))),'row')
        check(inner(row43,row),trace(times(row,leg(r[2]),sharp(r[3]))),'row order')
    if j<3:
        check(combine((weight,leg(h+1j*t)) for t,weight in grid),H,'H quadrature')
        # Algebra on a nonsymmetric finite quadrature, to detect misplaced conjugates.
        nodes=[-.35,-.09,.035,.1,.3]
        weights=[k(t)*.1 for t in nodes]
        legs=[leg(h+1j*t) for t in nodes]
        Av=combine(zip(weights,legs))
        T=0
        for i,l,m,n in product(range(5),repeat=4):
            T+=weights[i]*weights[l]*weights[m]*weights[n]*four(
                [legs[i],legs[l],legs[m],legs[n]])
        check(T,quart(Av),'independent times')
    if j==0:
        # Transference with a modulated triangular kernel supported in [-1,1].
        z=.47
        def direct(x):
            return (sin(pi*(x-z))/(pi*(x-z)))**2
        def K(t):
            return e(2j*pi*z*t)*(1-abs(t))
        def conv(s):
            factors=[]
            N=96
            for i in range(-N,N+1):
                t=i/N
                c=(4 if i%2 else 2)/(3*N)
                if abs(s-t)<=4:
                    factors.append((c*K(t),orbit(2*pi*(s-t),B)))
            return combine(factors)
        check(conv(0),apply(direct,B),'sign and 2pi',5e-7)
        for s in (-3,-1.23,.55,3):
            check(conv(s),orbit(2*pi*s,conv(0)),'truncated orbit interior')


def projection_tests():
    # Compact spectral boxes of width d centered at nonzero integers.
    # The square has triangular peaks of support radius d, so no overlap.
    d=.4
    B={i:randmat() for i in range(-5,6) if i}
    Y={i:v for i,v in B.items() if i>0}
    def corr(C,D):
        return {k:combine((1,times(adj(C[i]),D[i+k])) for i in C if i+k in D)
                for k in {l-i for l in D for i in C}}
    def norm(C,positive=False):
        return 2*d**3/3*sum(sq(v)*((1 if k>0 else .5 if k==0 else 0)
                                 if positive else 1) for k,v in C.items())
    YY,YB,BB=corr(Y,Y),corr(Y,B),corr(B,B)
    for k,v in YY.items():
        check(v,adj(YY[-k]),'frequency reflection')
        if k>=0:
            check(v,YB[k],'one-sided Fourier support')
    check(norm(YY),2*norm(YB,True),'projection')
    le(norm(YB),sqrt(norm(YY)*norm(BB)),'line Holder')
    le(norm(YY),4*norm(BB),'projection fourth power')


def cutoff_tests():
    N=80
    seed=[exp(-1/(1-((i-35)/14)**2)) if abs(i-35)<14 else 0 for i in range(N)]
    z=sum(x*x for x in seed)
    chi=[sum(u*seed[(j+i)%N] for j,u in enumerate(seed))/z for i in range(N)]
    mass=0
    for n in range(N):
        inv=lambda f:sum(x*e(2j*pi*j*n/N) for j,x in enumerate(f))/N
        check(inv(chi),N*abs(inv(seed))**2/z,'autocorrelation inverse')
        mass+=inv(chi)
    check(mass,1,'cutoff mass')


def manuscript_tests():
    for p,q,result in [(.5,.5,1),(1/32,1/32,2)]:
        check((p+q)**-a,result,'opening')
    check((16)**-a,.5,'endpoint ratio')
    check(sqrt(2*8),4,'midpoint')
    mass=sum(c for t,c in grid)
    check(round(mass,5),.84090,'kernel mass')
    check(mass**4,.5,'unit entry')
    check(quart([[1,1],[1,-.5]]),97/16,'mask before')
    check(quart([[1,1],[1,0]]),7,'mask after')
    p,q=.75,.25
    check(w(log(p/q))**.75*p**a,.75,'weighted left entry')
    check(w(log(q/p))**.75*q**a,.25,'weighted right entry')
    p,q=.25,.75
    check((p**-a)**4,4,'left endpoint')
    check((q**-a)**4,4/3,'right endpoint')
    check(4*min(1/p,1/q),16/3,'endpoint upper bound')
    check((p+q)**-1,1,'direct value')
    p,q=.25,1/64
    v=log(p/q)
    y0=(p*q)**-h
    check(y0,2,'exercise 1 amplitude')
    H=y0*sum(c*e(-1j*t*v) for t,c in grid)
    check(H,(64/17)**a,'exercise 1 average')
    check(abs(H/mass)**4,128/17,'exercise 1 kernel normalization')
    H0=[[1/sqrt(2),0],[0,1/sqrt(2)]]
    H1=times(H0,scale(1/sqrt(2),[[1,1],[1,-1]]))
    check(H1,[[.5,.5],[.5,-.5]],'exercise 2 basis')
    for A,s in ((H0,.5),(H1,.25)):
        check(sum(abs(x)**4 for row in A for x in row),s,'exercise 2 entries')
        check(quart(A),.5,'exercise 2 trace')
    for t in (-.55,.1,.245):
        value=(p**(-h-1j*t)*q**(-h+1j*t)).conjugate()
        check(value,y0*e(1j*t*v),'exercise 3 adjoint')
        check((value*value.conjugate())**2,16,'exercise 3 common time')
    check(round(mass,3),.841,'exercise 3 mass')
    left,right=[.75,.25],[.5,.5]
    diag=lambda u:[[u[0],0],[0,u[1]]]
    M=diag([sqrt(x) for x in left])
    H=diag([sqrt(x)*(x+y)**-a for x,y in zip(left,right)])
    check(quart(H),8/15,'exercise 4 T')
    l=times(diag([x/(x+y) for x,y in zip(left,right)]),M)
    r=times(diag([y/(x+y) for x,y in zip(left,right)]),M)
    check(l,diag([3*sqrt(3)/10,1/6]),'exercise 4 w')
    check(r,diag([sqrt(3)/5,1/3]),'exercise 4 complement')
    check(sq(combine([(1,l),(1,r)])),1,'exercise 4 sum')
    check(sq(l)+sq(r),119/225,'exercise 4 norms')
    check(2*inner(l,r).real,106/225,'exercise 4 cross')



def extended_checks():
    # Evaluate each raw table by row overlaps and again by column overlaps.
    p, q = [1.,155000.], [.0003,3000.]
    M = [[-.043,.02],[1.,.83]]
    def divisions(m,p,q):
        return [[[x/(p[i]+q[j],p[i],q[j])[r]**a for j,x in enumerate(row)]
                 for i,row in enumerate(m)] for r in range(3)]
    raw = divisions(M,p,q)
    printed = [[.00438873,.00174042,.00198194],[.00438900,.00214981,.00124820],
               [57.841779,.01258484,.85126983]]
    expected = [3.0146119441272319e-5,2.7001033663142756e-5,3347.120875015712]
    vals = []
    for U,row,target in zip(raw,printed,expected,strict=True):
        G=times(adj(U),U)
        for value,value_print in zip((G[0][0],G[1][1],G[0][1]),row,strict=True):
            check(round(value,6 if value>1 else 8),value_print,'rounded Gram')
        v=sq(times(U,adj(U)))
        check(v/target,1,'raw fourth power')
        check(quart(U)/v,1,'row versus column')
        vals.append(v)
    ratio=vals[0]/min(vals[1:])
    check(round(ratio,5),1.11648,'endpoint ratio')
    check(round(100*(ratio-1),1),11.6,'percent excess')
    le(ratio,4,'fourth-power bound')
    W=160000
    N=sqrt(sq(M))
    check(N*N,1.691149,'squared length')
    check([W-sum(p),W-sum(q)],[4999,156999.9997],'positive added weights')
    P,Q=([x/W for x in r+[W-sum(r)]] for r in (p,q))
    A=scale(1/N,[row+[0] for row in M]+[[0,0,0]])
    check([sum(P),sum(Q),sq(A)],[1,1,1],'normalization')
    normalized=divisions(A,P,Q)
    for D,v in zip(normalized,vals,strict=True):
        check(quart(D)/v,W/N**4,'same factor')
    check(quart(normalized[0])/quart(normalized[1]),ratio,'same ratio')
    print('Raw fourth powers',*vals,'ratio',ratio)
    # Compare Gaussian smoothing with its defining real-time integral.
    eta=log(16)
    gain=sum(2/sqrt(pi)*exp(-4*(j/100)**2)*e(-1j*eta*j/100)
             for j in range(-500,501))/100
    check(gain,exp(-eta**2/16),'Gaussian, n=4')
    check(round(gain.real,3),.619,'rounded attenuation')
    mid=(.25/64)**(-h)
    check([mid,mid*.25**a,mid*(1/64)**a],[2,sqrt(2),1/sqrt(2)],'two roots')
    check((1/32+1/32)**(-4*a),16,'rare entry fourth power')
    d=(.8*.2)**(-h)/sqrt(2)
    def leg(t):
        return [[d*e(-1j*t*log(4)),0],[0,1j*d*e(1j*t*log(4))]]
    t=pi/(2*log(4))
    check(adj(leg(t))[0][0],1j*d,'ordinary adjoint')
    check(adj(leg(-t))[0][0],-1j*d,'reflected adjoint')
    H=combine((wt,leg(t)) for t,wt in grid)
    check(H,scale(1/sqrt(2),[[1,0],[0,1j]]),'independent times')
    check(four([H]*4),.5,'four averaged legs')
    check(quart([[1,1],[1,0]])/quart([[1,1],[1,-.5]]),112/97,'mask ratio')
    check((16*2**4)**a,4,'integrated norm')
    check([.75**a*.75**.75,.25**a*.25**.75],[.75,.25],'weighted parts')
    check(.75**2+.25**2,.625,'missing overlap')
    check([3-u for u in (2,-2)],[1,5],'translated truncated support')
    check(max(0,min(1,3+1)-max(-1,3-1)),0,'seed overlap at three')
    for u in range(-3,4):
        for v in range(-3,4):
            check((u>v),((u-v)>0),'threshold shift')


def detector_tests():
    # The measured frequencies and errors are inputs from the two articles.
    p,dp=.05,.02
    parity=lambda split: (1-split)-split
    check(parity(p),.90,'two-atom parity')
    check(parity(p-dp)-parity(p),.04,'upper parity shift')
    check(parity(p)-parity(p+dp),.04,'lower parity shift')
    # Complex amplitudes with p+q=1 on the entire support.
    M=scale(1/sqrt(6), [[1,1j],[2,0]])
    left=times(M,adj(M))
    check(trace(left),1,'unit input')
    check(quart(M),trace(times(left,left)),'unweighted purity')
    # Use direct time averages without multiplying coefficient polynomials.
    for n in (13,128):
        for x,b,c in ((-.25,33/16,1409/256),(0,2,6)):
            y=[e(2j*pi*j/n) for j in range(n)]
            vals=[abs(x+z+z*z) for z in y]
            check(sum(t**2 for t in vals)/n,b,'mean square')
            check(sum(t**4 for t in vals)/n,c,'mean fourth power')
    for m in (-4,-3,-2,-1,1,2,3,4):
        check((e(2j*pi*m)-1)/(1j*m),0,'cross term over one period')
    # The full mass at the origin is a non-unit calibration.
    mass=sum(c for t,c in grid)
    print('Kernel mass: quadrature %.5f, analytic %.5f' % (mass,2**(-.25)))
    print('Two-atom calibration: %.2f +/- %.2f' % (parity(p),2*dp))
    print('Three lines: mean square 33/16 -> 2, mean fourth power 1409/256 -> 6')

if __name__=='__main__':
    grid=[(i/80,k(i/80)/80) for i in range(-1280,1281)]
    kernel_tests()
    cutoff_tests()
    for j in range(18):
        matrix_tests(j)
        projection_tests()
    check((.25+1)**(-4*a),.8,'Bell independent')
    check((2**-a)**4*.25**(-4*h),1,'Bell common')
    manuscript_tests()
    extended_checks()
    detector_tests()
    print('PASS',count,'scalar checks, including 18 matrix and line projection trials')
