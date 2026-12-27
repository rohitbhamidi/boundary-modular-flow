"""Independent first-variation, finite-transport and endpoint tests for Chapter 12."""
from cmath import exp as cexp
from math import atan,cos,cosh,exp,log,pi,sin,sinh,sqrt,tan
from random import Random

from check_two import (adj,basis,combine,divergence,eigen2,inner,random_basis,
                       spectral,tensor,times,trace)

checks=0
rng=Random(421)
c=12
twopi=2*pi


def same(a,b,msg,tol=2e-9):
    global checks
    if isinstance(a,(list,tuple)):
        for x,y in zip(a,b,strict=True):
            same(x,y,msg,tol)
        return
    if abs(a-b)>tol:
        raise AssertionError((msg,a,b,abs(a-b)))
    checks+=1


def le(a,b,msg):
    global checks
    if not a<=b+2e-10:
        raise AssertionError((msg,a,b))
    checks+=1


def quad(fn,a,b,n=512):
    d=(b-a)/n
    return d/3*(fn(a)+fn(b)+sum((2+2*(i%2))*fn(a+d*i) for i in range(1,n)))


def intervals(pts):
    return list(zip(pts,pts[1:]+[pts[0]+twopi]))


def oddlog(pts):
    return sum((-1)**i*log(2*sin((b-a)/2)) for i,(a,b) in enumerate(intervals(pts)))


def jump(pts):
    cot=[1/tan((b-a)/2) for a,b in intervals(pts)]
    return [(-1)**(i+1)*(cot[i-1]+cot[i]) for i in range(4)]


def f(a,b,x):
    return (cos(x-(a+b)/2)-cos((b-a)/2))/sin((b-a)/2)


def f2(a,b,x):
    return -cos(x-(a+b)/2)/sin((b-a)/2)


def velocity(x):
    return (.11*sin(2*x)-.07*cos(3*x)+.04*sin(5*x),
            .22*cos(2*x)+.21*sin(3*x)+.2*cos(5*x),
            -.44*sin(2*x)+.63*cos(3*x)-sin(5*x),
            -.88*cos(2*x)-1.89*sin(3*x)-5*cos(5*x))


def g(x,t):
    v,d,e,w=velocity(x)
    return x+t*v,1+t*d,t*e,t*w


def S(x,t):
    z,d,e,w=g(x,t)
    return w/d-1.5*(e/d)**2+.5*(d*d-1)


def stress(a,b,t):
    return -c/6*quad(lambda x:f(a,b,x)*S(x,t),a,b,2048)


def transport(a,b,t):
    # Compose with inverse midpoint Möbius normalization of the target arc.
    u,v=g(a,t)[0],g(b,t)[0]
    k=tan((b-a)/4)/tan((v-u)/4)
    def data(x):
        z,d,e,w=g(x,t)
        s=(z-(u+v)/2)/2
        den=cos(s)**2+k*k*sin(s)**2
        hp=k*d/den
        pp=e/d-(k*k-1)*sin(s)*cos(s)*d/den
        return (a+b)/2+2*atan(k*tan(s)),hp,pp
    def integrand(x):
        z,d,p=data(x)
        return -f2(a,b,x)*log(d)+.5*f(a,b,x)*(p*p+1-d*d)
    aa,da,_=data(a)
    bb,db,_=data(b)
    same([aa,bb],[a,b],'normalized endpoints')
    same(log(da*db),log(g(a,t)[1]*g(b,t)[1])-2*log(sin((v-u)/2)/sin((b-a)/2)),
         'Möbius chord law')
    cost=c/6*quad(integrand,a,b,2048)
    same(stress(a,b,t),cost-c/6*log(da*db),'finite endpoint term',1e-8)
    le(0,cost,'one-interval positivity')
    return cost


def geometry(pts):
    sides=intervals(pts)
    jj=jump(pts)
    for n in range(-7,8):
        jn=sum(w*cexp(1j*n*x) for w,x in zip(jj,pts))
        coeff=sum((-1)**i*quad(lambda x:f(a,b,x)*cexp(1j*n*x),a,b,3072)
                  for i,(a,b) in enumerate(sides))
        same(1j*(n**3-n)*coeff,jn,'distributional source',1e-8)
    r=sum((-1)**i*quad(lambda x:f(a,b,x)*(velocity(x)[1]+velocity(x)[3]),a,b,1536)
          for i,(a,b) in enumerate(sides))
    v=[velocity(x)[0] for x in pts]
    endpoint=sum(d*j for d,j in zip(v,jj))
    same(r,-endpoint,'integration by parts')
    eps=1e-5
    diff=oddlog([x+eps*d for x,d in zip(pts,v)])-oddlog([x-eps*d for x,d in zip(pts,v)])
    same(diff/(2*eps),endpoint/2,'log odds variation')
    same(oddlog(pts[1:]+[pts[0]+twopi]),-oddlog(pts),'exchange orientation')
    for t in [-.6,.18,.93]:
        new=[g(x,t)[0] for x in pts]
        cost=sum((-1)**i*(stress(a,b,t)-transport(a,b,t))
                 for i,(a,b) in enumerate(sides))
        same(cost,c/3*(oddlog(new)-oddlog(pts)),'finite calibration',2e-8)
        for a,b in sides:
            # For any larger-interval modular field the linear term on the
            # full circle is zero. The two rays see the same Schwarzian.
            same(quad(lambda x:f(a,b,x)*(velocity(x)[1]+velocity(x)[3]),
                      0,twopi,512),0,'no first-order larger-interval cost')
            same(f(-b,-a,-.3*a-.7*b),f(a,b,.3*a+.7*b),'reflected stress')
    for a,b in sides:
        d1,d2=[transport(a,b,t) for t in [.002,.001]]
        same(d1/d2,4,'quadratic cost',.02)


def smoothstep(t):
    """C-infinity transition and two derivatives."""
    if t<=.001:
        return 0,0,0
    if t>=.999:
        return 1,0,0
    w=1/(1-t)-1/t
    p=1/(1-t)**2+1/t**2
    q=2/(1-t)**3-2/t**3
    y=1/(1+exp(-w)) if w>0 else exp(w)/(1+exp(w))
    return y,y*(1-y)*p,y*(1-y)*(q+(1-2*y)*p*p)


def collar(j,R,reverse):
    # h(x)=x+.24 sin x+.08 sin 2x+.03(1−cos 2x).
    # Use endpoint-local coordinates to avoid cancellation for tiny d.
    delta=exp(-R)
    def row(k,side,d):
        u=(-1)**k
        a=.24*u*side*sin(d)+.08*side*sin(2*d)+.06*sin(d)**2
        b=.24*u*cos(d)+.16*cos(2*d)+.06*side*sin(2*d)
        e=-.24*u*side*sin(d)-.32*side*sin(2*d)+.12*cos(2*d)
        return a,b,e
    def density(d,hp,hpp):
        if hp<=0:
            raise AssertionError('nonpositive derivative')
        return c/6*sin(d)*(log(hp)+.5*((hpp/hp)**2+1-hp*hp))
    def on_half(k,side):
        def original(d):
            _,b,e=row(k,side,d)
            return density(d,1+b,e)
        def transition(t):
            d=exp(R*(t-2))
            a,b,e=row(k,side,d)
            w,w1,w2=smoothstep(t)
            if reverse:
                w,w1,w2=1-w,-w1,-w2
            chi1=side*w1/(R*d)
            chi2=(w2/R**2-w1/R)/(d*d)
            hp=1+w*b+chi1*a
            hpp=w*e+2*chi1*b+chi2*a
            return density(d,hp,hpp)*R*d
        bulk=quad(original,0,delta**2) if reverse else quad(original,delta,pi/2)
        return quad(original,0,pi/2),bulk+quad(transition,0,1,1024)
    data=[on_half(j,1),on_half(j+1,-1)]
    return [sum(col) for col in zip(*data)]


def collar_checks():
    for j in [0,1]:
        previous=1e10
        for R in [8,16,32,64,128]:
            full,inner=collar(j,R,False)
            _,rev=collar(j,R,True)
            le(abs(inner-full),previous,'localized cost approaches finite cost')
            le(0,rev,'complementary cost positivity')
            le(rev,previous,'reversed collar decay')
            previous=max(rev,abs(inner-full))
            le(previous,1/R,'logarithmic approximation scale')
            if R==128:
                print(f'half {j}: full {full:.9f}, localized {inner:.9f}, reversed {rev:.9f}')


def ep(e,t=1):
    return spectral(e,lambda x:x**t)


def product(e,f):
    return [(r*s,tensor(u,v)) for r,u in e for s,v in f]


def chain():
    r=list(zip([.41,.32,.19,.08],random_basis(4,rng)))
    ra=ep(r)
    a=eigen2([[sum(ra[2*i+s][2*j+s] for s in range(2)) for j in range(2)]
              for i in range(2)])
    b=eigen2([[sum(ra[2*s+i][2*s+j] for s in range(2)) for j in range(2)]
              for i in range(2)])
    x,y=[list(zip([p,1-p],random_basis(2,rng))) for p in [.64,.92]]
    p,q=product(a,b),product(x,y)
    same(divergence(r,q),divergence(r,p)+divergence(a,x)+divergence(b,y),
         'product relative entropy chain')
    for t in [.17,.3,-.4]:
        dt=1j*t
        left=times(ep(x,dt),ep(a,-dt))
        right=times(ep(y,dt),ep(b,-dt))
        ab=[[u*v for u in l for v in k] for l in left for k in right]
        same(ab,times(ep(q,dt),ep(p,-dt)),'factored cocycle')
        same(times(ab,ep(p,dt),ep(r,.5-dt)),times(ep(q,dt),ep(r,.5-dt)),
             'spatial product cancellation')
        for e,u,v in [(a,left,basis(2)),(b,basis(2),right)]:
            op=[[z*w for z in l for w in k] for l in u for k in v]
            same(trace(times(ra,op)),trace(times(ep(e),left if e==a else right)),
                 'marginal cocycle expectation')


def explicit_checks():
    same(round(log(4/3),3),.288,'independent fair counters')
    same(round(log(3)/3,3),.366,'three-quarter cross ratio')
    def circle_eps(z,e):
        g1=1+2*e*cos(2*z)
        g2=-4*e*sin(2*z)
        g3=-8*e*cos(2*z)
        return g3/g1-1.5*(g2/g1)**2+.5*(g1*g1-1)
    for e in [.01,-.01,.005]:
        avg=quad(lambda x:circle_eps(x,e),0,twopi)
        same(-avg/(6*e*e),pi,'sin two variation',.002)
        if e==.01:
            same(round(pi*e*e,10),.0003141593,'quadratic sample')
            same(round(-avg/6,10),.0003142850,'transport sample')
            same(round(-avg/6-pi*e*e,9),1.26e-7,'transport remainder')
    for x in [.15,1.3,2.4,4.1]:
        h=.0001
        v=lambda z:sin(3*z)
        # The second and third pushforward derivatives can be tested at
        # x without inversion, using successive finite differences in g(x).
        def v1(z): return 3*cos(3*z)
        def v2(z): return -9*sin(3*z)
        def v3(z): return -27*cos(3*z)
        def p(z):
            _,d,e,_=g(z,.6)
            return e/d
        def dp(z):
            _,d,e,f=g(z,.6)
            return f/d-(e/d)**2
        def push2(z):
            return (v2(z)+dp(z)*v(z)+p(z)*v1(z))/g(z,.6)[1]
        def diff(fn):
            return (fn(x-2*h)-8*fn(x-h)+8*fn(x+h)-fn(x+2*h))/(12*h)
        d=g(x,.6)[1]
        lhs = d*diff(push2)+d*d*(v1(x)+p(x)*v(x))
        rhs = v3(x)+v1(x)+2*S(x,.6)*v1(x)+diff(lambda z:S(z,.6))*v(x)
        same(lhs,rhs,'circle Schwarzian pushforward',1e-7)


def integrated_checks():
    # Resolvent regularization, independent of the finite-rank cutoff proof.
    for n in (1,3,127):
        for d in (0,.3,2,129,1e5):
            cn=c*(n**3-n)/12
            k=sqrt(2+c/12)
            bound=sqrt((1+d/n)*(2*n*d+cn))
            le(bound,k*sqrt(n)*(d+n),'mode bound')
            for a in [1e-7,1e-4,1.,12]:
                val=a*n/((1+a*d)*(1+a*(d+n)))
                same(val,1/(1+a*d)-1/(1+a*(d+n)),'resolvent difference')
                le(val*bound,k*n**1.5,'commutator bound')
    alpha=pi/6
    same(jump([-alpha,alpha,pi-alpha,pi+alpha]),[-4/sqrt(3),4/sqrt(3)]*2,
         'one-sixth angles')
    eq=[0,pi/2,pi,3*pi/2]
    same(jump(eq),[-2,2,-2,2],'before displacing a mark')
    t=.01
    m=oddlog([0,pi/2+t,pi,3*pi/2])
    same(round(m,8),.01000017,'second mark')
    same(m,t+t**3/6,'third order expansion')
    n=10000
    same(1/n**2+4/sqrt(n),.04000001,'weighted tail')
    # In the u-integral the even order 2j coefficient is
    # (2j−1)/(j(2j+1)) for j >= 2. Check with direct angular quadratures
    # before and after postcomposing with the inverse Möbius flow.
    for e in [-.3,-.1,-.02,.02,.06,.2,.5]:
        def angular(z,mobius=False):
            h=z+e*sin(z)
            hp=1+e*cos(z)
            p=-e*sin(z)/hp
            if mobius:
                den=cosh(e)+cos(h)*sinh(e)
                p+=sin(h)*sinh(e)*hp/den
                hp/=den
            return sin(z)*(log(hp)+.5*(p*p+1-hp*hp))
        raw=quad(angular,0,pi,4096)
        corrected=quad(lambda z:angular(z,True),0,pi,4096)
        series=sum(e**(2*j)*(2*j-1)/(j*(2*j+1)) for j in range(2,45))
        same(raw,series,'semicircle integral',1e-12)
        same(corrected,series,'removed Möbius motion',1e-12)
        if abs(e)<=.02:
            same(raw/(6*e**4),1/20,'fourth coefficient',.00002)
            same(raw/(6*e**4),1/20+5*e**2/126,'sixth coefficient',1e-8)
    same(quad(lambda u:-.25+3*u*u-3*u**4,-1,1,2048),.3,'second order profile')
    same(quad(lambda u:-u**4/4+1.5*u*u*(1-u*u),-1,1,2048),.3,'direct coefficient')
    same(.5*(log(4/3)+log(4)),log(2)+.5*log(4/3),'counter chain')
    same(round(.5*log(16/3),3),.837,'counter total')
    same(round(.5*log(4/3),3),.144,'counter calibration change')


def real_spectrum(a):
    """Real symmetric Jacobi rotations, using the smaller angle."""
    from math import copysign, hypot
    n = len(a)
    for sweep in range(40):
        largest = 0.
        for i in range(n):
            row = a[i]
            for j in range(i+1,n):
                off = row[j]
                largest = max(largest,abs(off))
                if abs(off)<2e-16:
                    continue
                col = a[j]
                t0 = (col[j]-row[i])/(2*off)
                t = copysign(1.,t0)/(abs(t0)+hypot(t0,1.))
                cs = 1/sqrt(1+t*t)
                sn = cs*t
                row[i] -= t*off
                col[j] += t*off
                row[j] = col[i] = 0.
                for k in range(n):
                    if k==i or k==j:
                        continue
                    r,s = row[k],col[k]
                    row[k] = a[k][i] = cs*r-sn*s
                    col[k] = a[k][j] = sn*r+cs*s
        if largest<2e-16:
            return [a[i][i] for i in range(n)]
    raise AssertionError('Jacobi convergence')


def ring_entropy(n,length):
    from math import fsum, log1p
    k = (n-2)//4
    assert n == 4*k+2
    # Direct sum of occupied waves, independent of the closed sine quotient.
    entries = [fsum(cos(twopi*m*d/n) for m in range(-k,k+1))/n
               for d in range(length)]
    for d,value in enumerate(entries):
        closed = sin(pi*d/2)/(n*sin(pi*d/n)) if d else .5
        same(value,closed,'occupied waves at separation %d'%d,2e-14)
    block = [[entries[abs(i-j)] for j in range(length)] for i in range(length)]
    square = fsum(z*z for row in block for z in row)
    levels = real_spectrum(block)
    same(fsum(levels),length/2,'mean occupation',1e-11)
    same(fsum(x*x for x in levels),square,'second spectral moment',1e-11)
    assert min(levels)>-1e-12 and max(levels)<1+1e-12
    # Only values outside [0,1] from diagonalization roundoff are clipped.
    return fsum(-x*log(x)-(1-x)*log1p(-x) for x in levels if 0<x<1)


def chapter12_examples():
    same(c*(3**3-3)/12,24,'third mode on vacuum')
    same((2+c/12)*3*3**2,81,'third mode level bound')
    same(1/(1+0)-1/(1+3),3/4,'third mode resolvent')
    same(8*.1,.8,'length of four collars')


def fermions():
    same(ring_entropy(6,1),log(2),'one occupied mode shared equally')
    same(ring_entropy(6,2),-2*(log(1/6)/6+5*log(5/6)/6),
         'symmetric and antisymmetric modes')
    same((2*sin(pi/6))**2/4,1/4,'arc cross ratio')
    expected = [(18,-.370790),(42,-.366732),(102,-.366289),
                (210,-.366224),(402,-.366210)]
    limit = -log(3)/3
    print('N    S(short)     S(long)      difference     error         N^2 error')
    for n,target in expected:
        a,b = ring_entropy(n,n//6),ring_entropy(n,n//3)
        value = 2*(a-b)
        print(f'{n:3}  {a:.9f}  {b:.9f}  {value:.9f}  '
              f'{value-limit:.9f}  {(value-limit)*n*n:.4f}')
        same(round(value,6),target,'printed ring data')
        if n>=42:
            assert -.94<(value-limit)*n*n<-.87


def phase_and_clock_checks():
    for offset in (0, 2):
        t = pi/2
        u = cexp(1j*offset*t)
        v = cexp(1j*(offset+1)*t)
        same(u*v.conjugate(), -1j, 'phase cancellation')
        same(u, 1-offset, 'reference amplitude')
    same(2*.25, .5, 'constant angular velocity')
    # Positive half-line charts. The logit is the log of the coordinate.
    t = log(2)/twopi
    for j,desired in enumerate((2, .5, 2, .5)):
        a,b = j*pi/2,(j+1)*pi/2
        sign = (-1)**j
        same(exp(sign*twopi*t),desired,'clock ratio')
        # Integrate a sample path from the midpoint with fourth-order RK.
        x, dt = (a+b)/2,t/80
        def rate(y):
            return sign*twopi*f(a,b,y)
        for _ in range(80):
            k1 = rate(x)
            k2 = rate(x+dt*k1/2)
            k3 = rate(x+dt*k2/2)
            k4 = rate(x+dt*k3)
            x += dt*(k1+2*k2+2*k3+k4)/6
        value = sin((x-a)/2)/sin((b-x)/2)
        print('clock',j+1,desired,'actual',value,'error',value-desired)
        same(value,desired,'integrated clock',8e-12)
        same(exp(-sign*twopi*t),(.5,2,.5,2)[j],'reverse clock sign')
        same(round(exp(sign*t),3),(1.117,.896,1.117,.896)[j],
             'omit angular conversion')
        for sign_ray in (-1,1):
            old = sign_ray*(a+b)/2
            new = old-sign_ray*pi/2
            def alt(theta):
                w = (theta*sign_ray)%twopi
                i = int(w/(pi/2))
                return (-1)**i*f(i*pi/2,(i+1)*pi/2,w)
            same(alt(new),-alt(old),'quarter turn on each ray')
    same(oddlog([0,pi/2,pi,3*pi/2]),0,'equal arcs calibration')


def unequal_ring_check():
    lengths = (9,13,15,17)
    angles = [2*pi*sum(lengths[:i])/sum(lengths) for i in range(4)]
    continuum = oddlog(angles)/3
    same(round(continuum,6),-.134466,'unequal arcs continuum')
    targets = [(1,-.134592,-.000125897,-.367),
               (3,-.134479,-.000013518,-.355),
               (9,-.134467,-.000001497,-.353)]
    for scale,m,d,r in targets:
        n = sum(lengths)*scale
        a,b,c1,d1 = [ring_entropy(n,scale*size) for size in lengths]
        value = a-b+c1-d1
        error = value-continuum
        same(round(value,6),m,'unequal arcs, information')
        same(round(error,9),d,'unequal arcs, error',1e-13)
        same(round(error*n*n,3),r,'unequal arcs, scaled')
        print('unequal',n,value,error,error*n*n)


def ion_profile():
    # Joshi et al. 2306.00057v1 p. 5, Fig. 2(b), bulk 12-site blue squares.
    # Read manually at -scale-to 10400 -x 1740 -y 2240 -W 1470 -H 760.
    # The plot is data for a shape comparison only. Marker height is
    # graphical scale, not an uncertainty of a reconstructed coefficient.
    zero,twenty = 675,176
    units = 20/(zero-twenty)
    pixels = (366,179,283)
    read = [round(units*(zero-y),1) for y in pixels]
    same(read,[12.4,19.9,15.7],'plotted marker positions')
    same(round(25*units,1),1,'marker half-height in axis units')
    for j,beta,ratio,offset in [(17,read[0],.62,-.13),(23,read[2],.79,.04)]:
        u = (j-20)/6
        limit = 1-u*u
        same(limit,.75,'short interval ratio')
        # Independent evaluation of the profile from the exact sine product.
        h = .001
        finite = sin(h*(1-u)/2)*sin(h*(1+u)/2)/sin(h/2)**2
        same(finite,limit,'interval approaching a line',2e-8)
        same(round(beta/read[1],2),ratio,'plot ratio')
        same(round(beta/read[1]-limit,2),offset,'deviation of plot ratio')
        print('ion',j,beta/read[1],limit)

phase_and_clock_checks()
ion_profile()
unequal_ring_check()

chapter12_examples()
fermions()
geometry([0,.5*pi,pi,1.5*pi])
geometry([.1,.77,1.9,4.3])
geometry([-.53,.53,pi-.53,pi+.53])
collar_checks()
explicit_checks()
integrated_checks()
for _ in range(6):
    chain()
print(f'Passed {checks} scalar checks.')
