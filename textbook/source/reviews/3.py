"""Numerical checks of periodic modes, oscillator brackets and classical currents."""
from math import pi, sqrt, sin, cos, tan, exp, cosh, sinh
from cmath import exp as phase

v, r, L, A, hbar = 2., .5, 4., .01, 1.
k = 2*pi/L
count = 0


def check(x, y, identity, tol=2e-10):
    global count
    if not abs(x-y) < tol:
        raise AssertionError((identity,x,y))
    count += 1


def omega(n, N):
    return 2*v*N/L*abs(sin(pi*n/N))


for N in [3,9,17,41]:
    a = L/N
    basis = [(0,[1/sqrt(L)]*N)]
    for n in range(1, N//2+1):
        w = omega(n,N)
        for fun in (cos,sin):
            basis.append((w,[sqrt(2/L)*fun(k*n*a*j) for j in range(N)]))
        check(2*v*k*n/pi <= w <= v*k*n, True, 'bounds')
    check(len(basis),N,'count')
    for i, (w,f) in enumerate(basis):
        for j, (_,g) in enumerate(basis):
            check(a*sum(x*y for x,y in zip(f,g)),int(i==j),'orthonormal')
        for j in range(N):
            check(v*v/a**2*(f[(j+1)%N]-2*f[j]+f[j-1]), -w*w*f[j], 'Laplacian')
    check(sum(w/2 for w,_ in basis),v/a/tan(pi/(2*N)),'vacuum sum')
    for j in range(N):
        for l in range(N):
            check(sum(f[j]*f[l] for _,f in basis[1:]), int(j==l)/a-1/L,'zero removed')
for n, reference in enumerate([3.078181289931019,5.785088487178854,7.794228634059947,8.863269777109872],1):
    check(omega(n,9),reference,'frequency')
for n in range(1,6):
    w = v*k*n
    h = L/10001
    check((1-omega(n,10001)/w)/(h*k*n)**2, 1/24, 'leading error', 2e-8)
    q, p = sqrt(r*w/(2*hbar)), 1j/sqrt(2*r*hbar*w)
    check(1j*hbar*(q*p.conjugate()-q*p),1,'CCR')
    check(hbar*w*q*q,r*w*w/2,'potential')
    check(hbar*w*abs(p)**2,1/(2*r),'kinetic')

for eta in [-1.,0.,.65]:
    t,s = .31,1.7
    ct = cosh(eta)*v*t-sinh(eta)*s
    x = cosh(eta)*s-sinh(eta)*v*t
    check(ct+x, exp(-eta)*(v*t+s),'boost plus')
    check(ct-x, exp(eta)*(v*t-s),'boost minus')
    check(ct**2-x**2, (v*t)**2-s*s, 'interval')

for t,x in [(0.,.17),(.14,.71),(-.2,.51)]:
    # Smooth Fourier test factor damps both the oscillator and delta expansions.
    modes = [n for n in range(-40,41) if n]
    def d(z):
        return sum(1j*n*k*phase(1j*n*k*z)*exp(-.08*n*n)/L for n in modes)
    dp, dm = d(x+v*t),d(x-v*t)
    tt,ss,ts = 0,0,0
    for n in modes:
        w = v*abs(n*k)
        f = 1j*hbar*phase(1j*n*k*x)*exp(-.08*n*n)/(L*r)
        tt -= f*w*sin(w*t)
        ss -= f*(n*k)**2*sin(w*t)/w
        ts += f*1j*n*k*cos(w*t)
    check(tt,1j*hbar*v*(dp-dm)/(2*r),'tt')
    check(ss,1j*hbar*(dp-dm)/(2*r*v),'ss')
    check(ts,1j*hbar*(dp+dm)/(2*r),'ts')
    check((tt/v**2+ss+2*ts/v)/4,1j*hbar*dp/(2*r*v),'plus')
    check((tt/v**2+ss-2*ts/v)/4,-1j*hbar*dm/(2*r*v),'minus')
    check((tt/v**2-ss)/4,0,'mixed')

def currents(t,x,other):
    u = A*k*sin(k*(x-v*t))
    b = other*2*k*cos(2*k*(x+v*t))
    yt, ys = v*(u+b), -u+b
    energy = .5*r*(yt**2+v*v*ys**2)
    return energy, -r*yt*ys


for t,x in [(0.,.17),(.14,.71),(-.2,.51)]:
    step = 1e-6
    a,b = [currents(t+h,x,.02) for h in (step,-step)]
    c,d = [currents(t,x+h,.02) for h in (step,-step)]
    check((a[0]-b[0]+v*v*(c[1]-d[1]))/(2*step),0,'energy current')
    check((a[1]-b[1]+c[0]-d[0])/(2*step),0,'momentum current')
values = [currents(.27,L*j/80,0) for j in range(80)]
E,P = [sum(data)*L/len(values) for data in zip(*values)]
check(E,.0009869604401089359,'right wave energy')
check(P,.0004934802200544679,'right wave momentum')
check(v*v*P/L,.0004934802200544679,'right wave flux')


for N in (5,9,17):
    column = [1]+[0]*(N-1)
    for j in range(N//2+1):
        check(column[j], 1, 'shortest difference path')
        column = [column[l-1]-2*column[l]+column[(l+1)%N] for l in range(N)]
for s in (.03,.47,1.7,2.5,3.99):
    for n in (1,3,9,31):
        fejer = abs(sum(phase(1j*k*l*s) for l in range(n)))**2/(n*L)
        check(fejer, sum((1-abs(j)/n)*phase(1j*k*j*s) for j in range(1-n,n))/L,
              'Fejer pair count')
check(.1**4/24*1e6,4.166666666666667,'second bead in nm')
check((4-3.8+.2)/v,.2,'seam')
check((3.6-.2)/v,1.7,'other route')
check(float(f'{2*1.055*omega(1,9):.3g}'),6.49,'two quanta')
check(float(f'{2*1.055*v*k:.3g}'),6.63,'continuum pair')
check(float(f'{1-omega(1,9)/(v*k):.3g}'),.0202,'discrete shortfall')
check(sum(k*cos(k*j*L/80)**2*L/80 for j in range(80)),pi,'smeared current integral')
for i in [1,-1]:
    check(1j*hbar*v/r*(1+i)*pi,2j*pi*hbar*v/r if i==1 else 0,'smeared current')
for t in (.01,.15,.44,.69):
    total=0
    for j in range(80):
        x=L*j/80
        yt=-A*v*k*cos(k*x)*sin(v*k*t)
        ys=-A*k*sin(k*x)*cos(v*k*t)
        total+=r/2*(yt*yt+v*v*ys*ys)*L/80
    check(total,.0004934802200544679,'standing energy')
for x in (.3,.7,2.3,3.1):
    total=0
    for j in range(80):
        t=L/v*j/80
        yt=-A*v*k*cos(k*x)*sin(v*k*t)
        ys=-A*k*sin(k*x)*cos(v*k*t)
        total+=-r*v*v*yt*ys/80
    check(total,0,'mean standing flux')
# Chapter 3.1. Figure 3.1 shows rise/run = 1/2, purely schematic.
from math import hypot, fsum, log, factorial
a = hypot(4,2)
check(a-4,4/(a+4),'rationalize figure triangle')
for slope in [-.01,0,.001,.01,.5]:
    exact = slope*slope/(1+hypot(1,slope))
    err = slope*slope/2-exact
    check(err,slope**4/(2*(1+hypot(1,slope))**2),'link error')
    assert 0 <= err <= slope**4/8+1e-18
check(.01**2/4,.000025,'slope threshold')
N=9
h=L/N
initial=[1]+[0]*8
accel=[(v/h)**2*(initial[i-1]-2*initial[i]+initial[(i+1)%N]) for i in range(N)]
check(accel[0],-40.5,'central acceleration mm/s^2')
check(accel[1],20.25,'neighbor acceleration mm/s^2')
t=.1*h/v
tail=1e6*fsum(cos(4*pi*j/N)*cos(omega(j,N)*t) for j in range(N))/N
leading=1e6*.1**4/factorial(4)
check(tail,4.158, 'full chain displacement nm',.0005)
check(leading-tail,.0083,'leading excess nm',.00005)
# Direct integration by the even derivative series on the nine-bead ring.
column=initial
series=0.
for j in range(12):
    series+=column[2]*(v*t/h)**(2*j)/factorial(2*j)
    column=[column[l-1]-2*column[l]+column[(l+1)%N] for l in range(N)]
check(series*1e6,tail,'short-time evolution in nm',1e-8)
for N in (8,16):
    h=L/N
    check((L/4)/h,N/4,'width in sites')
    assert abs(2*(cos(k*h)-1)/h**2 + k*k) <= h*h*k**4/12
check(4.2-v*.20,3.8,'Figure 3.2 right ray')
check(4.2+v*.20,4.6,'Figure 3.2 left ray')
check(4.2%4,.2,'seam image')
check(1/v,.5,'nearest contact')
check(v*sinh(log(2))/cosh(log(2)),1.2,'frame speed')
# Test initial height cos(ks), velocity sin(ks) by direct modal evolution.
for t,x in [(.2,4.2),(.5,.4),(1.7,2.5)]:
    lo,hi=x-v*t,x+v*t
    formula=(cos(k*lo)+cos(k*hi))/2+(cos(k*lo)-cos(k*hi))/(2*v*k)
    check(formula,cos(k*x)*cos(v*k*t)+sin(k*x)*sin(v*k*t)/(v*k),'front')
# Graphite numbers use Bosak Table I and the spacing from the same paper.
gap=6.712e-10/2
for speed,chain,cont in [(4140,3.93,6.17),(40,.04,.06)]:
    check(speed/(pi*gap)*1e-12,chain,'graphite chain THz',.005)
    check(speed/(2*gap)*1e-12,cont,'linear extrapolation THz',.005)
check(phase(1j*pi),-1,'opposite planes')
check(4140/(pi*gap)*1e-12-3.9,.03,'secondary chain difference',.005)
check(4140/(2*gap)*1e-12-3.9,2.27,'secondary line difference',.005)
check((pi/9)**2/6,.02031,'relative error bound',.000005)
check(.5*omega(1,9)**2/2,2.37,'one mode in joules',.005)
check(1.055*pi,3.31,'single excitation scale',.005)
for n in range(10):
    check(sqrt(n+1)**2-sqrt(n)**2,1,'ladder norms')
for J in [1,10,100]:
    assert fsum(j**-3 for j in range(J+1,10001)) <= .5/J**2
for t,p,q in [(0,1,1),(.2,1.4,.6),(.3,1.6,.4)]:
    check(1+v*t,p,'initial plus support')
    check(1-v*t,q,'initial minus support')
    check(1.8-(p+.2),.6-v*t,'distance to second detector')
# Independent contraction of sine and cosine projections.
coeff=sqrt(L/2)
check(k*coeff**2,pi,'one-mode derivative overlap')
for sig in (1,-1):
    check(1j*hbar*v/r*(k*coeff**2+sig*k*coeff**2),
          2j*pi*hbar*v/r if sig==1 else 0,'current via real modes')
check(2-1,1,'inflow less outflow')
check(2/v**2,.5,'profile momentum')
check(E*v/L, v*r*(A*v*k)**2/2,'unidirectional power')
check(v*r*(2*A*v*k)**2/2,4*v*r*(A*v*k)**2/2,'amplitude factor')
print('Nine-bead displacement %.9f nm, leading-term excess %.9f nm' % (tail,leading-tail))
print(f'PASS: {count} scalar checks.')
