"""Gibbs sums, oscillator kernels, convergence and sewing."""
from math import asinh, cosh, exp, log, pi, sinh, sqrt, tanh

count = 0


def check(x, y, name, tol=2e-10):
    global count
    if not abs(x-y) < tol:
        raise AssertionError((name,x,y))
    count += 1


def integral(f, a=20., n=2400):
    dx = 2*a/n
    return sum(f(-a+(j+.5)*dx) for j in range(n))*dx


r, w, h = 1.2, 1.4, .87
alpha = r*w/h


def kernel(y, x, t, W=w):
    a,u = r*W/h, W*t
    return sqrt(a/(2*pi*sinh(u)))*exp(-a*((x*x+y*y)*cosh(u)-2*x*y)/(2*sinh(u)))


def modes(x):
    arr = [(alpha/pi)**.25*exp(-alpha*x*x/2)]
    arr.append(sqrt(2*alpha)*x*arr[0])
    for n in range(1,200):
        arr.append((sqrt(2*alpha)*x*arr[n] - sqrt(n)*arr[n-1])/sqrt(n+1))
    return arr


def step(y,x,dt):
    return sqrt(r/(2*pi*h*dt))*exp(-r*(x-y)**2/(2*h*dt)-r*w*w*dt*(y*y+x*x)/(4*h))


for z in [.15,log(2),1.,3.,10.]:
    t = z/w
    q = exp(-z)
    Z = 1/(2*sinh(z/2))
    weights = [exp(-z*(n+.5)) for n in range(400)]
    check(sum(weights),Z,'Gibbs sum')
    check(integral(lambda x: kernel(x,x,t)),Z,'diagonal integral')
    check(integral(lambda x: x*x*kernel(x,x,t)/Z),1/(2*alpha*tanh(z/2)),'variance',1e-9)
    check(sum(n*p/Z for n,p in enumerate(weights)),1/(exp(z)-1),'mean occupation')
    check(sum(-p/Z*log(p/Z) for p in weights if p>0),z/(exp(z)-1)-log(1-q),'entropy')
    for d in [1,2,4,20]:
        check(sum(weights[:d]), Z*(1-q**d), 'finite levels')
        check(sum(n*p for n,p in enumerate(weights[:d]))/sum(weights[:d]),
              q/(1-q)-d*q**d/(1-q**d), 'finite occupancy')
    for x,y in [(.1,.3),(-.5,1.),(0.,0.)]:
        exact = kernel(y,x,t)
        check(sum(p*fx*fy for p,fx,fy in zip(weights,modes(x),modes(y))),exact,'ladder series')
        check(integral(lambda a: kernel(y,a,t*.61)*kernel(a,x,t*.39)),exact,'composition')
        check(integral(lambda a: kernel(y,a,t/2)*kernel(x,a,t/2)/Z),exact/Z,'purification')
        for n in [1,2,4,8,32,64,128]:
            dt=t/n
            u=2*asinh(w*dt/2)
            W=sinh(u)/dt
            check(step(y,x,dt),kernel(y,x,u/W,W),'primitive')
            check(integral(lambda a: kernel(y,a,n*u/W,W)*kernel(a,x,n*u/W,W)),
                  kernel(y,x,2*n*u/W,W),'repeated step')
            if n==2:
                check(integral(lambda a: step(y,a,dt)*step(a,x,dt)),
                      kernel(y,x,n*u/W,W),'direct primitive convolution')
    for n in [8,32,64,128]:
        u=2*asinh(z/(2*n))
        err=1/(2*sinh(n*u/2))-Z
        if n>=64:
            check(err/prev, .25, 'trace error ratio',.003)
        prev=err
check((1.380649e-23*log(2)/1.055e-34)/1e10,9.071023333582066,'one kelvin')
check(1.5*1.380649*log(2),1.435489442539362,'thermal energy')


b = log(2.)
levels = [n+.5 for n in range(320)]
Z = sum(exp(-b*x) for x in levels)
probs = [exp(-b*x)/Z for x in levels]
check(Z,sqrt(2),'trace at log 2')
check(sum(probs[1:]),.5,'nonempty')
check(sum(probs[2:]),.25,'saturated counter')
check(sum(i*p for i,p in enumerate(probs) if i>=2)/sum(probs[2:]),3,'conditional mean')
shifted = [exp(-b*(x+.5)) for x in levels]
check(sum(shifted),1.,'energy shift trace')
check(sum(p*(x+.5) for x,p in zip(levels,shifted)),2.,'energy shift mean')
for p,q in zip(probs[:10],shifted[:10]):
    check(sqrt(p),sqrt(q/sum(shifted)),'shifted purification amplitude')
quarter = [exp(-b*x/4) for x in levels]
check(sum(x*x for x in quarter[1:])/sum(x*x for x in quarter),1/sqrt(2),'quarter cut')
check(float(f'{4/sqrt(17):.3f}'),.970,'trace at two steps')
check(float(f'{1/(2*sinh(.5)):.3f}'),.960,'limiting trace')
for a,c in [(.7,1.3),(1.4,1.7)]:
    x,y=-.31,.5
    check(integral(lambda z: exp(-a*(z-x)**2-c*(y-z)**2)),
          sqrt(pi/(a+c))*exp(-a*c*(x-y)**2/(a+c)),'Gaussian sewing')
    for i in [0,1,2,4]:
        check(integral(lambda z: kernel(y,z,a)*modes(z)[i],n=300),
              exp(-a*w*(i+.5))*modes(y)[i],'raised mode multiplier')
# Three levels at beta E = log(2), energies in units of E.
weights3 = [exp(-b*n) for n in range(3)]
check(sum(weights3), 7/4, "finite normalization")
p3 = [x/sum(weights3) for x in weights3]
for p, exact in zip(p3, [4/7, 2/7, 1/7]):
    check(p, exact, "finite weights")
check(sum(n*p for n,p in enumerate(p3)), 4/7, "finite energy")
check(-sum(x*log(x) for x in p3), .956, "finite entropy", .0005)
check(log(1/(1/3)-1), b, "two-level inversion")
kB = 1.380649e-23
hp = 6.62607015e-34
hbar = hp/(2*pi)
gap = kB*b
check(gap*1e24, 9.57, "gap in units 1e-24 J", .005)
check(1.5*gap*1e23, 1.44, "mean in units 1e-23 J", .005)
check(hbar/kB*1e12, 7.64, "thermal time in ps at 1 K", .005)
check(sum(probs[10:]), 1/1024, "omitted mass")
check(sum(probs[1:10]), .5-1/1024, "retained positive counts")
check(sum(n*probs[n] for n in range(10)), 1013/1024, "retained first moment")
check(sum(n*probs[n] for n in range(10,len(probs))), 11/1024, "tail first moment")
check(sum(x*p for x,p in zip(levels[10:],probs[10:])), 23/2048, "omitted energy")
check(-sum(p*log(p) for p in probs), 2*b, "thermal entropy")
check(-2*.5*log(.5), b, "two-point mixture entropy")
for t in [.01,.2,.5,b,.99]:
    check(0 <= 1-t/(exp(t)-1) <= exp(1)*t/2, True, "high temperature")
for t in [b,2.,10.]:
    check(0 <= 1/(exp(t)-1) <= 2*exp(-t), True, "low temperature")

# Raman rates and effective temperatures.
up = sum((n+1)*p for n,p in enumerate(probs))
down = sum(n*p for n,p in enumerate(probs))
check(up/down, 2., "thermal sideband ratio")
micro = 1e6*hp*1.509e6/kB
check(micro, 72.421, "gap in microkelvin", .0005)
check(1+1/2.1, 1.476, "cooled ratio", .0005)
for mean, target in [(1.9,171), (2.1,186), (2.3,201)]:
    check(micro/log(1+1/mean), target, "effective microkelvin", .5)

# Purdy et al., arXiv:1406.7247v1, p. 4, Fig. 4(c).
# Coordinates in PDF points from top left, brown bars.
# X, left, right, Y, top, bottom.
bars = [
    (355.124,350.840,358.784,154.654,153.519,155.662),
    (382.475,376.043,387.889,132.852,130.962,134.995),
    (405.159,402.890,407.175,106.767,105.380,108.153),
    (444.981,444.225,445.737,66.945,60.896,74.133),
]


def diode(x):
    return 10*5**((x-383.353)/(444.981-383.353))


def optical(y):
    return 10*5**((126.173-y)/(126.173-64.424))


readings = [(4.78,.49,4.76,.13,.005), (9.8,1.5,8.40,.44,.140),
            (17.7,1.0,16.58,.60,.062), (50.,1.,46.8,8.,.064)]
dev = []
for i, (x,xl,xr,y,yt,yb) in enumerate(bars):
    D, R = diode(x), optical(y)
    dD = (diode(xr)-diode(xl))/2
    dR = (optical(yt)-optical(yb))/2
    dev.append(abs(R/D-1))
    dtol = .005 if i==0 else .05
    rtol = .05 if i==3 else .005
    for value, target, tol in zip([D,dD,R,dR,dev[-1]],readings[i],
                                  [dtol,dtol,rtol,rtol,.0005]):
        check(value, target, "Fig. 4(c) reading", tol)
    if i==1:
        check(diode(xl) <= optical(yt), True, "overlap of bars")
check(100*sum(dev)/len(dev), 6.8, "mean percent discrepancy", .05)

# Kernels, diagonal trace and the finite-step error.
from math import cos
check(min(1.,1.25)-max(.25,0.), .75, "overlap length")
check(integral(lambda x: exp(-2*x*x+4*x)), 9.261, "shifted Gaussian", .0005)
check(integral(lambda x: exp(-x*x-(1-x)**2)), sqrt(pi/2)*exp(-.5), "unit bridge")
check(integral(lambda x: exp(-x*x/2)*cos(x))/sqrt(2*pi), .60653, "free multiplier", .000005)
u = 2*asinh(.25)
check(cosh(u),9/8,"single slice cosine")
check(sinh(u),sqrt(17)/8,"single slice sine")
check(cosh(2*u),49/32,"two slices cosine")
check(2*u,.98987,"total parameter",.000005)
for j in [0,1]:
    check(exp(-(j+.5)*pi*(b/pi)), 2**(-j-.5), "two lowest amplitudes")
check(Z-sum(exp(-b*x) for x in levels[:10]),sqrt(2)/1024,"trace deficit")
check(sqrt(2)/1024,.00138,"rounded deficit",.000005)
for t in [.01,.1,.5,1.,2.]:
    check(0 <= 1/t-1/(2*sinh(t/2)) <= t*cosh(1)/24, True, "short trace")
check(4/sqrt(17)-1/(2*sinh(.5)),.01063,"signed two-slice error",.000005)
check(Z*Z,2.,"two modes")
# Complete shared basis at 45 degrees for two thermal halves.
d = [1.,exp(-b/2)]
cut = [[1/sqrt(2),1/sqrt(2)],[1/sqrt(2),-1/sqrt(2)]]
for j in range(2):
    for k in range(2):
        value = sum(d[j]*row[j]*row[k]*d[k] for row in cut)
        check(value,exp(-b*j)*(j==k),"shared basis")
norm = sqrt(sum(x*x for x in d))
a0,a1 = [x/norm for x in d]
check(a0*a0,2/3,"ground probability")
check(a1*a1,1/3,"excited probability")
check(1j*(-1j),1,"conjugate phase")
check(1j**2,-1,"same phase")
check(2*a0*a1,2*sqrt(2)/3,"joint expectation")
check(sum(probs[2:]),.25,"one-cut tail")
check(1-exp(-log(4)),3/4,"colder ground weight")
check(2-2*sqrt(1-exp(-log(4))),.268,"distance squared",.0005)
for t in [b,2.,5.,9.]:
    rest = sum(exp(-t*j) for j in range(1,len(probs)))
    check(rest <= exp(-(t-b))*exp(b/2)*Z, True, "gap bound")
    check(2-2/sqrt(1+rest) <= 2*rest, True, "cooling distance")
print(f'PASS: {count} scalar checks.')
