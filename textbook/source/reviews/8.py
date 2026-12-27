"""Finite-difference geometry checks independent of tensor formulas."""
from math import pi, sqrt, sin, cos, tan, log, acosh, asinh, radians
from cmath import exp
from functools import lru_cache

count = 0


def check(x,y,name,tol=2e-9):
    global count
    if not abs(x-y)<tol:
        raise AssertionError((name,x,y))
    count+=1


def ricci(g,p):
    h=.002
    ix=range(len(p))
    def diff(f,q,a):
        def at(step):
            return f(tuple(x+step*h*(i==a) for i,x in enumerate(q)))
        return (at(-2)-8*at(-1)+8*at(1)-at(2))/(12*h)
    @lru_cache(None)
    def gamma(q,k,i,j):
        first = diff(lambda x:g(x)[k],q,i) if j==k else 0
        second = diff(lambda x:g(x)[k],q,j) if i==k else 0
        third = diff(lambda x:g(x)[i],q,k) if i==j else 0
        return (first+second-third)/(2*g(q)[k])
    def entry(i,j):
        return sum(diff(lambda q:gamma(q,k,i,j),p,k)
                   -diff(lambda q:gamma(q,k,i,k),p,j)
                   +sum(gamma(p,k,k,l)*gamma(p,l,i,j)
                        -gamma(p,k,j,l)*gamma(p,l,i,k) for l in ix) for k in ix)
    return [[entry(i,j) for j in ix] for i in ix]


for f in [lambda r:1-1/r, lambda r:1+.04*r*r]:
    def metric(p):
        t,r,b,c=p
        return [f(r),-1/f(r),-r*r,-r*r*sin(b)**2]
    for r in [1.65,2.7,8.]:
        p=(.7,r,1.02,.1)
        test=ricci(metric,p)
        for i,row in enumerate(test):
            for j,q in enumerate(row):
                check(q,.12*metric(p)[i] if i==j and f(1)>0 else 0,'spherical',1e-7)
L=2.7
def ads(p):
    a=L**2/p[2]**2
    return [-a,a,a]


for z in [.8,1.3,3.5]:
    p=(.5,1.,z)
    for i,row in enumerate(ricci(ads,p)):
        for j,q in enumerate(row):
            check(q,-2*ads(p)[i]/L**2 if i==j else 0,'AdS Ricci',1e-7)
v,H,G,k,r=299792458.,1.054571817e-34,6.6743e-11,1.380649e-23,3000.
period=4*pi*r/v
temp=H/(k*period)
entropy=pi*r*r*v**3/(H*G)
check(temp*1e8,6.074107339025169,'Hawking temperature')
check(entropy/1e77,1.0823621744040964,'area law')
check(2*entropy*k*temp/(v**4*r/(2*G)),1,'mass temperature relation')
for d in [1.,3.,4.]:
    R=d/2
    for a,b in [(.01,.03),(.02,.02)]:
        xa, xb=sqrt(R*R-a*a),sqrt(R*R-b*b)
        length=log((R+xa)*(R+xb)/(a*b))
        check(length,acosh(1+((xa+xb)**2+(a-b)**2)/(2*a*b)),'semicircle length')
        check(abs(length-log(d*d/(a*b)))<2*(a*a+b*b)/d**2,True,'cutoff remainder')
for degrees in range(5,86):
    h=radians(degrees)
    angles=(-h,h,pi-h,pi+h)
    z=[exp(1j*t) for t in angles]
    x=sin(h)**2
    def chord(j,k):
        return abs(z[j]-z[k])
    check(chord(0,1)*chord(2,3)/(chord(0,2)*chord(1,3)),x,'arc ratio')
    for i in range(4):
        j=(i+1)%4
        m=i*pi/2
        w=h if i%2==0 else pi/2-h
        ctr=exp(1j*m)/cos(w)
        radius=tan(w)
        check(abs(z[i]-ctr),radius,'arc start')
        check(abs(z[j]-ctr),radius,'arc end')
        check(abs(ctr)**2,1+radius**2,'orthogonality')
        check(abs(ctr)-radius<1,True,'arc crosses interior')
    e=[.001,.003,.002,.005]
    def piece(i,j):
        return log(chord(i,j)**2/(e[i]*e[j]))
    diff=piece(0,1)+piece(2,3)-piece(1,2)-piece(3,0)
    check(diff,2*log(x/(1-x)),'cutoff cancellation')
    check(abs(diff)<1e-12 or (diff>0)==(degrees>45),True,'pairing')
for x,y in [(.25,0),(.5,0),(.75,4.394449154672439)]:
    check(4*max(0,log(x/(1-x))),y,'RT')


for i in range(3):
    for j in range(3):
        for k1 in range(3):
            for l in range(3):
                def eta(a,b):
                    return int(a==b)*(-1 if a==0 else 1)
                def gamma(a,b,c):
                    return int(a==2)*eta(b,c)-int(a==b)*int(c==2)-int(a==c)*int(b==2)
                prod=sum(gamma(i,k1,s)*gamma(s,l,j)-gamma(i,l,s)*gamma(s,k1,j) for s in range(3))
                diff=-(k1==2)*gamma(i,l,j)+(l==2)*gamma(i,k1,j)
                check(prod+diff,-(i==k1)*eta(j,l)+(i==l)*eta(j,k1),'AdS Riemann')
check(sqrt(1-1/(100/99)),.1,'clock')
distance=r*(10/99+asinh(1/sqrt(99)))
check(6000/sqrt(99)<distance<60000/99,True,'proper distance')
check(round(2*period*1e4,2),2.52,'doubled period')
check(round(temp/2*1e8,2),3.04,'doubled mass temperature')
check(round(4*entropy/1e77,2),4.33,'doubled mass entropy')
check(round(2*acosh(10),5),5.98645,'finite arc')
check(round(2*log(20),5),5.99146,'leading arc')
for i,j in [(0,1),(1,2)]:
    changed=[e[0],2*e[1],e[2],e[3]]
    check(log(chord(i,j)**2/(changed[i]*changed[j]))-piece(i,j),-log(2),'regulator')

# Flat coordinates, stationary clocks and the two radial null branches.
for radius in (2.,3.):
    theta=.61
    ex=(-radius*sin(theta),radius*cos(theta))
    check(-sum(u*u for u in ex),-radius**2,'angular norm')
    # Derivatives of the polar basis in Cartesian components.
    er=(cos(theta),sin(theta))
    second=(-radius*cos(theta),-radius*sin(theta))
    check(sum(x*y for x,y in zip(second,er)),-radius,'radial symbol')
    change=(-sin(theta),cos(theta))
    check(sum(x*y for x,y in zip(change,ex))/radius**2,1/radius,'mixed symbol')
speed=.6*v
rate=sqrt(v*v-speed*speed)/v
check(rate,.8,'laboratory second')
check(1-rate**2,.36,'speed contribution')
check((1-(speed/v)**2)/rate**2,1,'proper time tangent')
check(1-(speed/v)**2,16/25,'laboratory tangent')
for m,n in ((3,97),(97,3),(10,10)):
    # Mixed derivative example with variation bounded by 0.01.
    avg=sum(.01*(j+.5)*(i+.5)/(m*n) for i in range(m)
            for j in range(n))/(m*n)
    check(0 <= avg <= .01,True,'mixed derivative mean')
check(100*(1-1/100),99,'release correction')
fclock=1-1/(4/3)
check(fclock,.25,'static coefficient')
check(1/sqrt(fclock),2,'received pulse spacing')
for u in [.5,.1,.01,.001,.0001]:
    residual=1-sqrt(1-u)-u/2
    check(0<=residual<=u*u/2,True,'weak field remainder')
    check(residual,.5*(u/(1+sqrt(1-u)))**2,'weak field identity')
    ratio=sqrt(1-u/2)/sqrt(1-u)-1
    check(ratio>0,True,'higher clock')
    check(abs(ratio-u/4)<u**2,True,'rate ratio at paired radii')
# Delva et al. Table II and accompanying joint result.
offset=.19e-5
unc=2.48e-5
check(1+offset,1.0000019,'potential coefficient',1.e-14)
check(unc,.0000248,'uncertainty',1.e-14)
check(round(abs(offset)/unc,3),.077,'joint deviation')
for radius,slope in [(.5,-.5),(1,0),(2,.25)]:
    check(1-1/radius-2*slope,0,'ingoing chart radial null condition')
check(2*(3-2)/(1-1/2),4,'exterior time bound')
check(2*(1+log(2))<4,True,'travel time from two to three radii')

# Positive Euclidean radius. Integrate by left and right sums.
from math import fsum
panels=100000
for scale,expected,deficit in [(.1,6.272733,.010452),(.01,6.283081,.000105)]:
    def density(j):
        return sqrt(1+(scale*j/(2*panels))**2)
    circumference=2*pi/density(panels)
    for start in (0,1):
        radial=fsum(density(j) for j in range(start,start+panels))/panels
        check(round(circumference/radial,6),expected,'angle by quadrature')
        check(round(2*pi-circumference/radial,6),deficit,'angle deficit')
check(v*period/(2*r),2*pi,'smooth period')
check(2*pi-v*(period/2)/(2*r),pi,'missing angle')
check(v*(2*period)/(2*r)-2*pi,2*pi,'excess angle')
# Use the exact defining value of h in SI for the printed table.
Hfull=6.62607015e-34/(2*pi)
planck=Hfull*G/v**3
area=4*pi*r*r
S=area/(4*planck)
temperature=Hfull/(k*period)
for value,unit,digits,target,name in [
    (Hfull,1e-34,5,1.05457,'reduced constant'),
    (period,1e-4,2,1.26,'period'),
    (temperature,1e-8,2,6.07,'temperature'),
    (planck,1e-70,2,2.61,'Planck area'),
    (area,1e8,2,1.13,'horizon area'),
    (S,1e77,2,1.08,'entropy'),
    (S,1e77,6,1.082362,'entropy for quadrature')]:
    check(round(value/unit,digits),target,name)
mass=v**2*r/(2*G)
step=mass/1000
def increment(j):
    if j==0:
        return 0.
    temp_at_mass=Hfull*v**3/(8*pi*k*G*(j*step))
    return (v*v*step)/(k*temp_at_mass)
lower=fsum(increment(j) for j in range(1000))
upper=fsum(increment(j) for j in range(1,1001))
check(round(lower/1e77,6),1.081280,'left endpoint masses')
check(round(upper/1e77,6),1.083445,'right endpoint masses')
check(lower<S<upper,True,'first law brackets area')
check(round((S-lower)/1e74,5),1.08236,'entropy deficit')
check((upper-lower)/increment(1000),1,'width of entropy bracket')

# Three dimensions. Use metric differences for the scalar curvature.
L=2.
p=(0.,1.,1.7)
matrix=ricci(ads,p)
scalar=sum(matrix[i][i]/ads(p)[i] for i in range(3))
check(scalar,-1.5,'patch scalar',1e-7)
check(scalar/6,-.25,'vacuum cosmological constant',1e-7)
for z,w in [(0,1j),(1,0),(.9,1j/19)]:
    check(1j*(1-z)/(1+z),w,'projection')
check(round(log(4),5),1.38629,'vertical segment')
check(1/cos(pi/4),sqrt(2),'diagonal circle center')
check(tan(pi/4),1,'diagonal circle radius')
check(2*(.1/1.)**2,.02,'height error bound')
check(round(2*log(.25/.75),3),-2.197,'negative length difference')
points=(0,6,7,14)
def span(pair):
    return abs(points[pair[1]]-points[pair[0]])
check(span((0,1))*span((2,3))/(span((0,2))*span((1,3))),.75,
      'test cross-ratio')
for eps,first,second,delta,digits in [(.05,19.458027,17.255999,.0048034,7),
                                      (.005,28.668606,26.471334,.00004785,8)]:
    def total(edges):
        return sum(2*acosh(span(pair)/(2*eps)) for pair in edges)
    left=total(((0,1),(2,3)))
    right=total(((1,2),(3,0)))
    check(round(left,6),first,'truncated observed pair')
    check(round(right,6),second,'truncated gap pair')
    check(round(left-right-2*log(3),digits),delta,'pairing excess',1e-11)
def sharp(x):
    return 4*max(0.,log(x/(1-x)))
check(round(sharp(.75),3),4.394,'positive branch')
for side,want in [(-1,0),(1,16)]:
    h=side*1e-6
    check((sharp(.5+h)-sharp(.5))/h,want,'one-sided slope',1e-6)
for degree in (30,44,45,46,60):
    angle=radians(degree)
    ratio=sin(angle)**2
    check(2*log(ratio/(1-ratio)),4*log(tan(angle)),'two pairings')
    check(sharp(ratio),8*max(0.,log(tan(angle))),'static prescription')
check(round(6000/sqrt(99),1),603.,'lower distance')
check(round(60000/99,1),606.1,'upper distance')
check(round(3000/99,1),30.3,'coordinate distance')
check(2*G*(2*mass)/v**2,6000.,'doubled radius')
check(round(2*period*1e4,2),2.52,'full constants period')
check(round(temperature/2*1e8,2),3.04,'full constants temperature')
check(round(4*S/1e77,2),4.33,'full constants entropy')
check((2*mass-mass)/(temperature/2-temperature)<0,True,'mass family slope')
check(round(2*acosh(10)-2*log(20),6),-.005019,'signed arc error')
def estimate(reg):
    def term(i,j):
        return log(span((i,j))**2/(reg[i]*reg[j]))
    a=term(0,1)+term(2,3)
    b=term(1,2)+term(3,0)
    return 2*(a-min(a,b))
check(estimate([.01,.02,.01,.01]),sharp(.75),'changed regulator')
print(f'PASS: {count} scalar checks.')
