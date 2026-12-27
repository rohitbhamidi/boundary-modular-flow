"""Independent complex geometry and contour checks."""
from cmath import exp
from math import atan, cos, log, pi, sin, sqrt, tan, tanh
from random import Random

checks = 0
rng = Random(901)


def check(a,b,name,tol=2e-10):
    global checks
    if not abs(a-b) < tol:
        raise AssertionError((name,a,b))
    checks += 1


def point(t):
    return exp(1j*t)


def cay(z):
    return 1j*(1-z)/(1+z)


def disk(z,a):
    return (z-a)/(1-a.conjugate()*z)


def cr(a,b,c,d):
    return (a-b)*(c-d)/((a-c)*(b-d))


def derive(f,t):
    h=1e-4
    return (f(t-2*h)-8*f(t-h)+8*f(t+h)-f(t+2*h))/(12*h)


for j in range(60):
    theta=[.7*i+rng.random()*.5 for i in range(4)]
    a,b,c,d=[point(t) for t in theta]
    x=cr(a,b,c,d)
    check(x,abs((a-b)*(c-d))/abs((a-c)*(b-d)),'chords')
    check(1-x,cr(b,c,d,a),'complement')
    check(cr(*map(cay,(a,b,c,d))),x,'Cayley')
    t=theta[2]
    check(cay(c),tan(t/2),'boundary')
    w=.65*point(t)
    f=.9*point(theta[1])
    check(cay(w).imag,(1-abs(w)**2)/abs(1+w)**2,'upper')
    check((1j-cay(w))/(1j+cay(w)),w,'inverse')
    check(disk(disk(w,f),-f),w,'disk inverse')
    check(1-abs(disk(w,f))**2,(1-abs(f)**2)*(1-abs(w)**2)/abs(1-f.conjugate()*w)**2,'disk')
    check(derive(lambda z: disk(z,f),w),(1-abs(f)**2)/(1-f.conjugate()*w)**2,'disk slope')
    check(derive(cay,w),-2j/(1+w)**2,'Cayley slope')
    check(cr(*(disk(z,f) for z in (a,b,c,d))),x,'invariance')
    a,t,b=theta[:3]
    h,m=(b-a)/2,(a+b)/2
    def ratio(z):
        return sin((z-a)/2)/sin((b-z)/2)
    def speed(z):
        return (cos(z-m)-cos(h))/sin(h)
    check(ratio(t),point(h)*(point(t)-point(a))/(point(b)-point(t)),'real ratio')
    check(derive(lambda z: log(ratio(z)),t)*speed(t),1,'coordinate slope',1e-8)
    check(derive(speed,a),1,'left slope')
    check(derive(speed,b),-1,'right slope')
    def flow(z,s):
        return m+2*atan(tan(h/2)*tanh((log(ratio(z))+s)/2))
    check(flow(t,0),t,'inverse')
    check(flow(flow(t,.5),-.2),flow(t,.3),'group')
    check(derive(lambda s: flow(t,s),0),speed(t),'flow slope')
    check(derive(lambda z: flow(z,.5),t),speed(flow(t,.5))/speed(t),'Jacobian')
for angle in [pi/6,pi/4,pi/3]:
    z=[point(t) for t in (0,2*angle,pi,pi+2*angle)]
    check(cr(*z),sin(angle)**2,'symmetric')


def circ(f,r=1.,n=512):
    return 2j*pi*sum(f(z)*z for z in
                     (r*point(2*pi*j/n) for j in range(n)))/n


def segment(f,a,b,n=512):
    return (b-a)*sum(f(a+(b-a)*(j+.5)/n) for j in range(n))/n


ring=[-1-1j,2-1j,2+1j,-1+1j]
check(sum(segment(lambda z:z.conjugate(),a,b) for a,b in zip(ring,ring[1:]+ring[:1])),
      12j,'Green')
for w in [.35,-.2j,.4+.1j]:
    check(circ(lambda z: exp(z)/(z-w))/(2j*pi),exp(w),'Cauchy')
    check(circ(lambda z: exp(z)/(z-w)**2)/(2j*pi),exp(w),'derivative')
    check(circ(lambda z: 1/((z-w)*(z-2)))/(2j*pi),1/(w-2),'residue')
for j in range(-5,6):
    coeff={-3:.5,-1:1,0:2,1:3,4:4}
    for r in (.7,1.3):
        check(circ(lambda z:sum(a*z**(k-j-1) for k,a in coeff.items()),r)/(2j*pi),
              coeff.get(j,0),'Laurent coefficients')


check((1j+.01)**2-1j**2,.0001+.02j,'square derivative')
check(exp(2*pi*2*(log(2)/pi)/4),2,'cylinder ratio')
check(circ(lambda z:exp(z)/z**3,2),pi*1j,'triple pole')
check(circ(lambda z:exp(z+3)/(z+3)**3),0,'outside pole')
for a,b,c,d in [(0,1,3,4),(-.7,.3,.8,2.)]:
    def normal(x):
        return (x-a)*(d-b)/((d-x)*(b-a))
    check(normal(a),0,'first')
    check(normal(b),1,'second')
    check(normal(c)*cr(a,b,c,d),1,'third')
check(cr(0,1,3,4),1/9,'screen quotient')
check(log((1/9)/(8/9)),-log(8),'odds')
check(2*atan(3),2.498091544796509,'advanced angle')
check(sin(2*atan(3)),.6,'relative speed')
for alpha,expected in [(pi/6,4/sqrt(3)),(pi/4,2)]:
    lhs=derive(lambda theta:-sin(theta)/sin(alpha),alpha)
    rhs=derive(lambda theta:sin(theta-pi/2)/cos(alpha),alpha)
    check(rhs-lhs,expected,'second derivative jump')

# Chapter 5.1. Small squares, slices and the triangle estimate.
check(derive(lambda z:z*z,1j),2j,'square derivative')
check(abs((1j+.01)**2-1j**2-2j*.01),1e-4,'quadratic remainder')
check((1j*.01)**2/((.01)**2),-1,'right angle doubled at zero')
for n in [0,1,2,4]:
    d,p=sqrt(2)/2**n,(2+sqrt(2))/2**n
    check(d*p*4**n,2+2*sqrt(2),'triangle scales')
    z=[0,1/2**n,1j/2**n]
    check(sum(segment(lambda t:t*t,a,b,8192)
              for a,b in zip(z,z[1:]+z[:1])),0,'triangle integral',2e-8)
check(segment(lambda z:z*z,0,1,32768),1/3,'segment primitive')
for n in [8,16,32]:
    a=.5
    actual=circ(lambda z:exp(z)/(z-a),1,n)/(2j*pi)
    err=abs(actual-exp(a))
    print(f'Cauchy {n}: {actual.real:.12f}  error {err:.12g}')
    check(actual,exp(a),'sampled Cauchy',2*.5**n)
check(circ(lambda z:z**2/(z-.5)),.5j*pi,'square at half')
check(abs(1+2),3,'boundary maximum')
check(abs(1+0),1,'value at center')
for x in [.5,.25]:
    q=sum(x**n for n in range(4))
    check(abs(1/(1-x)-q),x**4/(1-x),'geometric remainder')
check(circ(lambda z:exp(z)/z**3,2,16),1j*pi,'sampled residue',1e-9)
print('Residue error for 16 samples',abs(circ(lambda z:exp(z)/z**3,2,16)-1j*pi))
for w in [1,1j,1+.5j]:
    F=lambda z:2/z+3+4*z
    outer=circ(lambda z:F(z)/(z-w),2)/(2j*pi)
    inner=circ(lambda z:F(z)/(z-w),.5)/(2j*pi)
    check(outer,3+4*w,'positive powers')
    check(inner,-2/w,'negative powers change sign')
    check(outer-inner,F(w),'annulus')
for w in [1+.5j,1-.5j,1,1j]:
    check(w.conjugate()**2,(w*w).conjugate(),'reflection')
for s in (0,1,4):
    z=exp(2*pi*(1j*s+2*log(2)/pi)/4)
    check(abs(z),2,'double radius')
    check(z,2*exp(1j*pi*s/2),'seam orientation')

step=log(2)/32
radius=1.
for j in range(32):
    trial=radius+step*radius/2
    radius+=step*trial
check(round(radius,8),1.99989334,'midpoint radius')
check(round(radius-2,8),-.00010666,'radius deficit')

# Chapter 5.2. Project unit-circle marks by rays through the lamp.
heights=[-2,-.5,.5,2]
rim=[(1+1j*w)/(1-1j*w) for w in heights]
for z,w in zip(rim,heights):
    check(abs(z),1,'on rim')
    check(z.imag/(1+z.real),w,'projection onto X=0')
for i,j,l in [(0,1,1.2),(1,2,1.6),(2,3,1.2),(3,0,1.6),
              (0,2,2),(1,3,2)]:
    check(abs(rim[i]-rim[j]),l,'six lengths')
check(cr(*rim),9/25,'cross ratio by chords')
check(cr(*heights),9/25,'cross ratio on screen')
check(log((9/25)/(16/25)),log(9/16),'log odds')
check(log(9/16),-.575364,'rounded odds',5e-7)
check(-log(3),-1.099,'short arcs',.0005)
check(-log(8),-2.079,'exercise 2',.0005)
for t in [0,1,3]:
    y=3*t/(4-t)
    check(4*y/(y+3),t,'triple inverse')
check(3*3/(4-3),9,'third coordinate')
check(disk(.5,.5),0,'move a to origin')
check(disk(0,.5),-.5,'image of origin')


def ruler(t):
    return (100+150*t)/(1+.1*t)


pixels=[ruler(t) for t in (0,1,3,4)]
check(cr(*pixels),1/9,'ideal ruler')
for p,s in zip(pixels,(100,227.273,423.077,500)):
    check(round(p,3),s,'screen position')
check(round(cr(*map(round,pixels)),8),.11089942,'photograph')
check(round(cr(*map(round,pixels))-1/9,8),-.00021169,'pixel error')
print('Pixels',pixels,'rounded ratio',cr(*map(round,pixels)))

# Chapter 5.3. Explicit midpoint integration, no inverse logit in the loop.
initial=pi/2
duration=log(3)
target=2*atan(3)
check(round(2*atan(1/3),5),.64350,'doubled ray')
check((1+1/3)/(1-1/3),2,'ray check')
for h in [pi/24,pi/12,pi/6,pi/4,pi/2]:
    check((1-cos(h))/sin(h),tan(h/2),'midpoint speed')
    assert 0<=tan(h/2)-h/2<=h**3/12
    for j in (1,2,3,4):
        d=2*h*j/5
        assert abs((cos(d-h)-cos(h))/sin(h)-d)<=d*d/(2*sin(h))
check(round(sin(.01),8),.00999983,'near stop')
check(.01-sin(.01),1.67e-7,'near stop error',5e-10)
print('Steps  angle (rad)    angle minus endpoint (rad)')
for n,reported in [(10,2.497970),(20,2.498061),(40,2.498084),(80,2.498090)]:
    dt=duration/n
    theta=initial
    for j in range(n):
        middle=theta+dt*sin(theta)/2
        theta+=dt*sin(middle)
    check(round(theta,6),reported,'velocity only')
    errors={10:-1.214e-4,20:-3.010e-5,40:-7.484e-6,80:-1.866e-6}
    check(float(f'{theta-target:.4g}'),errors[n],'angle error')
    print(f'{n:5}  {theta:.9f}    {theta-target:.9g}')
check(round(target,6),2.498092,'analytic endpoint')
check(2*atan(tan(target/2)/3),initial,'inverse motion')
check(atan(3)*2,2.498,'angle in exercise 3',.0005)
check(1/tan(pi/6)+1/tan(pi/3),4/sqrt(3),'unequal join')
for i in range(4):
    s=(-1)**i
    check(-s,(-1)**((i+1)%4),'slope at join')
    check(2*s/tan(pi/4),2*s,'right minus left at end')
print(f'PASS: {checks} scalar checks.')
