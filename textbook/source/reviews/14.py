"""Chapter 14 author checks. Uses only the standard library."""
from math import exp, sqrt, log, log1p, pi, atan, cos
from cmath import exp as ce, phase
from random import Random
from decimal import Decimal, localcontext
from fractions import Fraction

# Matrix routines from the Chapter 2 checks, included for standalone use.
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


def unit(x):
    norm = sqrt(dot(x, x).real)
    return [a/norm for a in x]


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



rng=Random(10824)
count=0
a=.25


def check(x,y,where,tol=2e-10):
    global count
    if isinstance(x,list):
        for xi,yi in zip(x,y,strict=True):
            check(xi,yi,where,tol)
        return
    assert abs(x-y) <= tol*max(1,abs(y)), (where,x,y)
    count+=1


def le(x,y,where,tol=2e-10):
    global count
    assert x<=y+tol*max(1,abs(y)), (where,x,y)
    count+=1


def sq(x):
    return inner(x,x).real


def quart(x):
    return sq(times(adj(x),x))


def dist(n):
    W=[rng.random()**2+.02 for j in range(n)]
    return [w/sum(W) for w in W]


def average(law,fun):
    return sum(p*fun(x) for p,x in law)


def residual(lawU,lawX,J):
    r=[(p,1/(1+x)) for p,x in lawU]
    b=[(p,1/(1+exp(x))) for p,x in lawX]
    return sum((average(r,lambda u:u**j)-average(r,lambda u:(1-u)**j)
                -average(b,lambda u:u**j))/j for j in range(1,J+1))


def matrix_trial(n,m,r):
    # Work in the diagonal bases of P,Q. Choose independent actual Schmidt frames.
    p,q=dist(n),dist(m)
    left,right=random_basis(n,rng),random_basis(m,rng)
    vals=dist(r)
    rho=list(zip(vals,left))
    nu=list(zip(vals,right))
    M=combine((sqrt(mu),outer(x,y)) for mu,x,y in zip(vals,left,right))
    Irows=range(n)
    Icols=range(m)
    def mult(A,scalar):
        return [[scalar(p[i],q[j])*A[i][j] for j in Icols] for i in Irows]
    def powmat(s,z):
        return spectral(s,lambda w:w**z)
    def U(z,A=M):
        return mult(times(A,powmat(nu,-z)),lambda x,y:x**z)
    def V(z,A=M):
        return mult(times(powmat(rho,z),A),lambda x,y:y**(-z))
    def X(z,A=M):
        return mult(A,lambda x,y:(x/y)**z)
    def W(z,A=M):
        return mult(A,lambda x,y:(x/(x+y))**z)
    def B(z,A=M):
        return mult(A,lambda x,y:(y/(x+y))**z)
    def up(z):
        return inner(M,U(-z,W(1)))+inner(M,V(z,B(1)))
    def low(z):
        return inner(U(z.conjugate()),W(1-z))+inner(V(-z.conjugate()),B(1-z))
    check(sq(M),1,'M norm')
    check(times(M,adj(M)),spectral(rho),'actual left')
    check(times(adj(M),M),spectral(nu),'actual right')
    check(times(M,powmat(nu,-1),adj(M)),powmat(rho,0),'left support')
    check(times(adj(M),powmat(rho,-1),M),powmat(nu,0),'right support')
    if r<m:
        assert sq(combine([(1,U(0,W(1))),(-1,W(1))]))>1e-15
    if r<n:
        assert sq(combine([(1,V(0,B(1))),(-1,B(1))]))>1e-15
    mU=sum(p[i]*powmat(rho,0)[i][i].real for i in Irows)
    mV=sum(q[j]*powmat(nu,0)[j][j].real for j in Icols)
    check(inner(M,U(1)),mU,'left mass')
    check(inner(M,V(-1)),mV,'right mass')
    check(mU>1-1e-10,r==n,'left mass equality')
    check(mV>1-1e-10,r==m,'right mass equality')
    lawU=[(v*abs(left[h][i])**2,p[i]/v)
          for h,v in enumerate(vals) for i in Irows]
    lawV=[(v*abs(right[h][j])**2,v/q[j])
          for h,v in enumerate(vals) for j in Icols]
    lawX=[(abs(M[i][j])**2,log(p[i]/q[j])) for i in Irows for j in Icols]
    check(average(lawU,lambda x:x),mU,'spectral mass U')
    check(average(lawV,lambda x:1/x),mV,'spectral mass V')
    I=-average(lawU,log)
    Ip=average(lawV,log)
    E=I-average(lawX,lambda x:log1p(exp(-x)))
    check(E,Ip-average(lawX,lambda x:log1p(exp(x))),'opposite subtraction')
    entropy=-sum(x*log(x) for x in vals)
    check(-sum(abs(M[i][j])**2*log(p[i]+q[j]) for i in Irows for j in Icols),
          entropy+E,'finite subtraction')
    H=mult(M,lambda x,y:(x+y)**-a)
    HL,HR=W(.75,H),B(.75,H)
    check(U(-a,W(1)),times(HL,powmat(nu,a)),'upper first far')
    check(V(a,B(1)),times(powmat(rho,a),HR),'upper second far')
    T=quart(H)
    Cup=2*sqrt(2)*T**a
    Clow=sqrt(mU+mV)
    check(up(0),1,'upper zero')
    check(low(0),1,'lower zero')
    for t in (-2.2,-.5,-.015,0,.17,1.3):
        it=1j*t
        check(X(it,V(-it)),U(it),'cancellation')
        check(up(it),inner(U(it),combine([(1,W(1)),(1,X(it,B(1)))])),'upper near')
        check(low(it),inner(U(-it),W(-it)),'lower near')
        for f in (0,.27,.6,1):
            le(abs(up(a*f+it)),Cup**f,'upper three lines')
            le(abs(low(.5*f+it)),Clow**f,'lower three lines')
    hb=average(lawX,lambda x:log1p(exp(-x))+x/(1+exp(x)))
    Aup=I+average(lawX,lambda x:x/(1+exp(x)))
    Alow=-E
    check(Aup,E+hb,'binary entropy')
    le(-log(mU+mV),E,'refined lower')
    le(-log(2),E,'lower')
    le(Aup,log(T)+6*log(2),'upper')
    # General finite references of 14.2, independent of the true states.
    costs=sum(abs(M[i][j])**2*(-log(max(p[i],q[j]))) for i in Irows for j in Icols)
    le(E,costs-entropy,'lower of the two costs')
    le(costs-entropy,Aup,'convex average of costs')
    le(costs-entropy-E,log(2),'cost difference')
    ket=[outer(u,v) for u,v in zip(left[:r],right[:r])]
    ak=[inner(v,mult(v,lambda x,y:x+y)).real for v in ket]
    le(sum(ak),2,'two reference masses')
    for i,vi in enumerate(ket):
        for j,vj in enumerate(ket):
            check(inner(vi,mult(vj,lambda x,y:x+y)),ak[i] if i==j else 0,'matched pairs')
    for t in (0,.3,2):
        full=inner(M,mult(M,lambda x,y:1/(x+y+t))).real
        restricted=sum(mu/(d+t) for mu,d in zip(vals,ak))
        le(restricted,full,'restricted inverse trial')
    c0=-sum(mu*log(d) for mu,d in zip(vals,ak))
    le(c0,E+entropy,'mean log after compression')
    le(entropy-c0,log(2),'log sum')
    def polarstrip(z):
        Y=adj(combine((v**(.5+z.conjugate()),e) for v,e in zip(vals,ket)))
        Z=mult(M,lambda x,y:(x**(1-z)+y**(1-z))/(x+y))
        return sum(times(Y,Z)[j][j] for j in Icols)
    for z in (0,.5j,.125-.3j,.25+1.2j):
        check(polarstrip(z),up(z),'polar factor and slopes')
    gram=times(adj(H),H)
    realtrace=sum(times(gram,gram)[j][j] for j in Icols)
    check(realtrace,T,'formal Gram trace')
    h=1e-5
    for func,A in ((up,Aup),(low,Alow)):
        check((func(1j*h)-func(-1j*h))/(2j*h),A,'tangent derivative',3e-8)
        check((4*func(h)-func(2*h)-3)/(2*h),A,'right derivative',3e-8)
    RP=sqrt(quart(mult(M,lambda x,y:x**-a)))
    le(average(lawU,lambda x:x**-.5),RP,'negative half U')
    le(average(lawU,sqrt),sqrt(mU),'positive half U')
    le(average(lawX,lambda x:exp(-x/2)),RP,'X negative half')
    for J in (1,2,4,20,250):
        le(abs(E-residual(lawU,lawX,J)),2*(2*RP+1)/sqrt(J),'series tail')
    return E,T


def geometry():
    R=.23
    def omega(z):
        return 2*phase((R+1j*z)/(R-1j*z))/pi
    for i in range(-49,50):
        ang=pi*i/100
        x=R*(i+50)/100
        check(omega(x),4*atan(x/R)/pi,'axis harmonic measure')
        check(omega(1j*R*i/50),0,'diameter measure')
        check(omega(R*ce(1j*ang)),1,'circular edge')
        z=ce(1j*ang)*x
        le(0,omega(z),'positive barrier')
        le(omega(z),1,'unit barrier')
        le(1/sqrt(2*abs(z)),(1/z**.5).real,'damping')


def unbounded_first():
    # Law of 2^j with weights (1-r)r^j for r=2^(-3/2).
    # First moment finite, second infinite, no strong vector derivative.
    r=2**-1.5
    mean=(1-r)/(1-2*r)
    for sign in (1,1j,-1j):
        errs=[]
        for n in (8,14,20,26,32):
            t=2.**-n
            z=t*sign
            d=sum((1-r)*r**j*(ce(-z*2**j)-1)/z for j in range(100))
            errs.append(abs(d+mean))
        for before,after in zip(errs,errs[1:]):
            le(after,.2*before,'edge derivative first moment')
    ratios=[]
    for n in (8,14,20,26,32):
        t=2.**-n
        ratios.append(sum((1-r)*r**j*abs(ce(1j*t*2**j)-1)**2/t for j in range(100)))
    for before,after in zip(ratios,ratios[1:]):
        le(after,.2*before,'increment small o')


def pure_product():
    E,T=matrix_trial(1,1,1)
    check(E,-log(2),'pure product E')
    check(T,.5,'pure product T')
    check(log(T)+6*log(2),5*log(2),'pure product upper')
    for j in (1,2,4,8,16,32):
        val=residual([(1,1)],[(1,0)],j)
        check(val,-sum(.5**i/i for i in range(1,j+1)),'product residual')
        le(abs(E-val),.5**j/(j+1),'product tail')


def manuscript_examples():
    check(round(log(2),5),.69315,'opening definite')
    check(round(5*log(2),5),3.46574,'formal upper in one cell')
    # Islam et al. Fig. 3b, first balanced setting, one standard deviation.
    split=Fraction(5,100)
    err=Fraction(2,100)
    for sign,ps,parity in ((-1,3,94),(0,5,90),(1,7,86)):
        odd=split+sign*err
        check(odd,Fraction(ps,100),'probability of split',0)
        check((1-odd)-odd,Fraction(parity,100),'mean count parity',0)
    check(2*err,Fraction(4,100),'statistical error in parity',0)
    p=(.5,.5)
    diagonal=[[sqrt(.5),0],[0,sqrt(.5)]]
    check(quart(diagonal),.5,'equal references on two labels')
    entropy=-sum(v*log(v) for v in p)
    cost=-sum(v*log(2*v) for v in p)
    check(cost-entropy,-log(2),'two labels lower equality')
    check(-sum(v*log(max(v,v)) for v in p),entropy,'smaller cost equality')
    for n in (1,2):
        mass=sum(p[:n])
        hats=[v/mass for v in p[:n]]
        raw=-sum(v*log(v) for v in p[:n])
        check(-sum(v*log(v) for v in hats),raw/mass+log(mass),'normalized entropy')
        compressed=[[z/sqrt(mass) for z in row[:n]] for row in diagonal[:n]]
        check(quart(compressed),1/n,'unscaled reference truncation')
        le(quart(compressed),.5/mass**2,'compression of weighted table')
    N=8
    E=log(N)-log(2)
    T=N*((1/sqrt(N))/(2/N**2)**a)**4
    check(T,N/2,'coherent T')
    check(E,-log(2*N/N**2),'coherent exact lower')
    check(round(E,5),1.38629,'coherent residual')
    check(round(log(T)+6*log(2),5),5.54518,'coherent upper')
    check(round(cos(log(2)),5),.76924,'lower strip phase')
    le(4*atan(.01)/pi,4*.01/pi,'circular edge')
    le(4*.01/pi,.01274,'circular edge decimal')
    check(round(log(.5)/.5,5),-1.38629,'half-width example')
    # Three occupied entries. Compute the resolvent powers by direct row action.
    h=lambda p:-p*log(p)-(1-p)*log1p(-p)
    M=[[1/sqrt(3),0],[1/sqrt(3),1/sqrt(3)]]
    rho,nu=times(M,adj(M)),times(adj(M),M)
    check(rho,[[1/3,1/3],[1/3,2/3]],'left block')
    check(nu,[[2/3,1/3],[1/3,1/3]],'right block')
    p=(1/9,4/9)
    q=(4/9,1/9)
    check(sum(p),5/9,'mass P')
    check(sum(q),5/9,'mass Q')
    eigen=[(3+s*sqrt(5))/6 for s in (-1,1)]
    check(sum(eigen),1,'trace')
    check(eigen[0]*eigen[1],rho[0][0]*rho[1][1]-rho[1][0]**2,'det')
    check(round(h(1/3),5),.63651,'one-counter entropy')
    check(round(h(eigen[1]),5),.38126,'pair entropy')
    I=2*h(1/3)-h(eigen[1])
    b=[q[j]/(p[i]+q[j]) for i,j in ((0,0),(1,0),(1,1))]
    soft=sum(-log1p(-v) for v in b)/3
    E=I-soft
    check(b,[.8,.5,.2],'B resolvent')
    check(round(I,9),.891764283,'direct I')
    check(round(soft,9),.841909548,'direct soft')
    check(round(E,9),.049854735,'direct residual')
    check(round(E,5),.04985,'direct residual for comparison')
    Id=[[1,0],[0,1]]
    C=[[[15/19,3/19],[3/19,12/19]],[[33/61,12/61],[12/61,21/61]]]
    D=[combine([(1,Id),(-1,v)]) for v in C]
    for i in range(2):
        check(times(C[i],combine([(1,nu),(p[i],Id)])),nu,'row resolvent')
        for mu in eigen:
            u=mu/(mu+p[i])
            le(max(u,1-u),.89,'spectral gap')
    A,B=M,M
    partial=0
    val={4:-.029351428,20:.044149164,80:.049853262}
    for j in range(1,81):
        A=[times([A[i]],C[i])[0] for i in range(2)]
        B=[times([B[i]],D[i])[0] for i in range(2)]
        partial+=(inner(M,A)-inner(M,B)-sum(v**j for v in b)/3)/j
        if j in val:
            check(round(partial,9),val[j],'row iteration')
    RP=[[rho[i][j]/(p[i]*p[j])**a for j in range(2)] for i in range(2)]
    check(RP,[[1,1/sqrt(2)],[1/sqrt(2),1]],'RP block')
    check(sq(RP),3,'RP norm')
    check(round(abs(partial-E)*1e6,2),1.47,'80-step error')
    check(round(2*(2*sqrt(sq(RP))+1)/sqrt(80),4),.9982,'universal 80 tail')
    le(abs(partial-E),3*.89**81/(81*.11),'geometric 80 tail')
    le(3*.89**81/(81*.11),2.68e-5,'geometric 80 bound')


def manuscript_exercises():
    M=[[1/sqrt(2)],[0],[0],[1/sqrt(2)]]
    H=combine([((1+.25)**-a,M)])
    check(quart(H),.8,'rectangular T')
    E=2*log(2)-log(5)
    check(E,-log(.25+1),'rectangular sharp')
    check(round(E,5),-.22314,'rectangular value')
    le(-log(2),E,'rectangular lower')
    for z in (0,.15,.1+3j,.25-.5j):
        check(1**-z*.5+1**z*.5,1,'product upper')
        check(2*.5**(1-z),2**z,'product lower')
    check(4*log(2*sqrt(2)*2**(-a)),5*log(2),'product upper slope')
    check(2*log(sqrt(2)),log(2),'product lower slope')
    for N in (1,5,100,10000):
        law=[(4/(n*(n+1)*(n+2)),n) for n in range(1,N+1)]
        check(sum(w for w,n in law),1-2/((N+1)*(N+2)),'exercise 3 mass')
        check(sum(w*n for w,n in law),2-4/(N+2),'exercise 3 moment')
        le(sum(2/(3*n) for w,n in law),sum(w*n*n for w,n in law),'exercise 3 harmonic')
    check(2**-7/8,1/1024,'exercise 4 geometric')
    check(round(1/1024,6),.000977,'exercise 4 decimal')
    check(6/sqrt(36000000),.001,'exercise 4 equality')
    assert 6/sqrt(36000001)<.001


def exact_iteration():
    # The common 1/sqrt(3) in each row gives an overall factor 1/3.
    f = Fraction
    check((f(100,101)**10 > f(9,10)), True, 'near end')
    matrices = [(f(15,19), f(3,19), f(12,19)),
                (f(33,61), f(12,61), f(21,61))]
    complements = [(1-a,-b,1-c) for a,b,c in matrices]
    x = y = rows = [(1,0),(1,1)]
    def step(vec,mat):
        return [(a*u+b*v,b*u+c*v) for (a,b,c),(u,v) in zip(mat,vec)]
    def mean(vec):
        return sum(dot(r,v) for r,v in zip(rows,vec))/3
    series = f()
    displayed = {4:-.029351428,6:-.001027137,7:.007755444,
                 20:.044149164,80:.049853262}
    for j in range(1,81):
        x,y = step(x,matrices),step(y,complements)
        b = sum(v**j for v in (f(4,5),f(1,2),f(1,5)))/3
        series += (mean(x)-mean(y)-b)/j
        if j == 1:
            check(mean(x),f(799,1159),'first R',0)
            check(mean(y),f(360,1159),'first complement',0)
            check(series,f(-281,2318),'first difference',0)
        if j <= 7:
            check(series > 0, j == 7, 'first positive')
            check(series != 0, True, 'no zero before reversal')
        if j in displayed:
            check(round(float(series),9),displayed[j],'partial residual')
    with localcontext() as ctx:
        ctx.prec = 50
        d = Decimal
        def entropy(t):
            return -t*t.ln()-(1-t)*(1-t).ln()
        info = 2*entropy(d(1)/3)-entropy((3+d(5).sqrt())/6)
        soft = (d(5).ln()+d(2).ln()+(d(5)/4).ln())/3
        exact = info-soft
        partial = d(series.numerator)/series.denominator
        for value,shown in ((info,'.891764283'),(soft,'.841909548'),
                            (exact,'.049854735'),(partial,'.049853262')):
            check(abs(value-d(shown))<=d('5e-10'),True,'rounding')
        check(round(abs(exact-partial)*10**6,2)==d('1.47'),True,'tail')
        print('Direct and after 80 steps',exact,partial)


if __name__=='__main__':
    exact_iteration()
    pure_product()
    geometry()
    unbounded_first()
    manuscript_examples()
    manuscript_exercises()
    for n,m in ((2,2),(3,2),(2,3),(3,3),(4,4)):
        for r in range(1,min(n,m)+1):
            for repeat in range(2):
                matrix_trial(n,m,r)
    print('PASS',count,'scalar checks for the two strips, half disk and series')
