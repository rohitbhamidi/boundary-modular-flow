"""Independent central terms, highest-weight matrix elements and norm checks."""
from math import cos, pi, sin, sqrt
from cmath import exp, log
from functools import lru_cache

checks = 0
errors = {}


def check(x,y,label,tol=2e-10):
    global checks
    if not abs(x-y) <= tol:
        raise AssertionError((label,x,y))
    checks += 1
    errors[label] = max(abs(x-y), errors.get(label,0))


def K(n,c):
    return c*n*(n*n-1)/12


@lru_cache(None)
def matrix(modes,h,c):
    if not modes:
        return 1
    if sum(modes) or modes[0]<0 or modes[-1]>0:
        return 0
    if modes[0]==0:
        return h*matrix(modes[1:],h,c)
    m = modes[0]
    result = 0
    for j in range(1,len(modes)):
        n=modes[j]
        before, after = modes[1:j],modes[j+1:]
        result += (m-n)*matrix(before+(m+n,)+after,h,c)
        if m+n==0:
            result += K(m,c)*matrix(before+after,h,c)
    return result


for c in [.5,1.,2.5]:
    for m in range(-11,12):
        for n in range(-10,11):
            p=-m-n
            check((m-n)*K(m+n,c)+(n-p)*K(n+p,c)+(p-m)*K(p+m,c),0,'Jacobi')
            check(2*m-(m+n),m-n,'stress reindex')
        check((m-1)*K(m+1,c),(m+2)*K(m,c),'recurrence')
        check(K(m,c)+2*m*c/24,c*m**3/12,'shift')
    for h in [0,.5,3.]:
        check(matrix((2,-2),h,c),4*h+c/2,'primary 22')
        check(matrix((2,-1,-1),h,c),6*h,'primary mixed')
        check(matrix((1,1,-1,-1),h,c),4*h*(2*h+1),'primary 11')
    a,b,d = [matrix(t,0,c) for t in [(4,-4),(4,-2,-2),(2,2,-2,-2)]]
    check(a,5*c,'G11')
    check(b,3*c,'G12')
    check(d,c*(8+c)/2,'G22')
    check(a*d-b*b,c*c*(22+5*c)/2,'Gram determinant')
    check(d-b*b/a,c*(5*c+22)/10,'projection')
    for n in range(1,11):
        for d in [0,.1,1.,2.,4.,8.5,14.,31.,107.2]:
            k=int(d//n)
            loss=sum(2*n*(d-j*n)+K(n,c) for j in range(1,k+1))
            check(loss,2*n*k*d-n*n*k*(k+1)+k*K(n,c),'iteration')
            check(loss <= d*d+c*d*(n*n-1)/12+1e-10,True,'lower')
            check(loss+2*n*d+K(n,c) <= (1+c/12)*(1+n)**3*(1+d)**2,True,'raise')
    for z in [.2,.3+.2j,-.5]:
        check(sum(K(n,c)*z**(n-2) for n in range(2,200)),c/(2*(1-z)**4),'two-point')


def schwarz(u):
    a,b,d=u
    return d/a-1.5*(b/a)**2


for z in [.1,.2j,.5+.3j]:
    k=2*pi/4
    t=exp(k*z)
    derivatives=(k*t,k*k*t,k**3*t)
    check(schwarz(derivatives),-k*k/2,'cylinder')
    u,v,w=derivatives
    a,b,d=(3/(1+t)**2,-6/(1+t)**3,18/(1+t)**4)
    check(schwarz((a,b,d)),0,'Mobius')
    check(schwarz((a*u,b*u*u+a*v,d*u**3+3*b*u*v+a*w)),
          schwarz((a,b,d))*u*u+schwarz(derivatives),'chain')
for m in [2,4]:
    check(matrix((m,-m),0,1)/4,{2:.125,4:1.25}[m],'cosine')
check(round(-pi*1.055*10/12,2),-2.76,'vacuum energy 1e-35 J')


for c in [0,1,2]:
    for n in range(1,13):
        for d in [0,.1,1.,2.,4.,8.5,14.,31.,107.2]:
            loss=sum(2*n*(d-j*n)+K(n,c) for j in range(1,int(d//n)+1))
            estimate=(1+d/n)*(2*n*d+K(n,c))
            check(loss+2*n*d+K(n,c) <= estimate+1e-10,True,'recursion (6.73)')
            check(estimate <= (1+d)**2*(2+c/12)*n**3,True,'majorant (6.74)')
check(round(2*pi*1.055,2),6.63,'level two excitation 1e-34 J')
check(matrix((3,-3),0,2)/4,1,'third harmonic')
check(matrix((1,-1),.5,1),1,'weight half first')
check(matrix((2,-2),.5,1),2.5,'weight half second')
for z in [1.1,.9+.5j]:
    for p in range(1,6):
        for q in range(1,5):
            j=p*q
            deriv=(j*z**(j-1),j*(j-1)*z**(j-2),j*(j-1)*(j-2)*z**(j-3))
            check(schwarz(deriv),((1-p*p)*q*q+1-q*q)/(2*z*z),'power composition')
for k in range(2,14):
    n=2**k
    check(sum(1/j for j in range(n,2*n)) >= .5,True,'dyadic divergence')
    check(sum(K(j,1)/j**6 for j in range(n,2*n)) <= 1/(12*n**2),True,'cubic decay')

# Coordinates and observables in the worked examples.
for direction, position in ((1,.5),(-1,3.5)):
    check((direction*2*.25) % 4, position, 'crest on ring')
check(exp(log(2)), 2, 'radius')
check(exp(1j*pi/2), 1j, 'quarter turn')
check(exp(2j*pi), 1, 'lifted full turn')
for z in (0,log(2),1j*pi/2):
    check(log(exp(z)), z, 'principal patch')
check((2+1)**2, 9, 'scalar pullback')
check((2-1)**2, 1, 'translated profile')
check(schwarz((2,4,8)), -2, 'scaled exponential at zero')
check(exp(2*log(2)), 4, 'weight two cap')
check((sqrt(2)**2)**2, 4, 'successive cap scalings')
check(schwarz((4,12,24)), -7.5, 'fourth power at one')
check(matrix((2,-2),0,1), .5, 'stress entry')
check(matrix((3,-3),0,1), 2, 'third level')
check(matrix((3,-1,-2),0,1), 2, 'third level overlap')
check(matrix((2,1,-1,-2),0,1), 2, 'third level word')
check(matrix((4,-4),0,0), 0, 'null at charge zero')
check(matrix((2,2,-2,-2),0,0), 0, 'null at charge zero')
check(matrix((2,2,-2,-2),0,1)-3**2/5, 2.7, 'Gram residual')
check(5*2.7, 13.5, 'level-four determinant')
check((2+1/12)*2**3-.5, 97/6, 'bound excess')

# Sample the harmonics independently of the coefficient formulas.
angles = [2*pi*j/64 for j in range(64)]
for n in range(-6,7):
    phase = [exp(1j*n*x) for x in angles]
    check(sum(phase)/64, int(n==0), 'angular average')
    check(sum(u*cos(2*x) for x,u in zip(angles,phase))/64,
          .5 if abs(n)==2 else 0, 'cosine coefficient')
    check(sum(u*sin(3*x) for x,u in zip(angles,phase))/64,
          {3:.5j,-3:-.5j}.get(n,0), 'sine coefficient')
check(matrix((1,-1),0,1)/4, 0, 'first harmonic')
check(sum(K(j,1)/j**6 for j in range(3,10000)) <= 1/96,
      True, 'finite part of squared tail')

# Use the exact SI value of Planck's constant for the rounded numbers.
h_planck = 6.62607015e-34
hbar = h_planck/(2*pi)
velocity, length = 2., 4.
unit = hbar*2*pi*velocity/length
check(round(-unit/12*1e35,2), -2.76, 'vacuum in 1e-35 J')
check(round(2*unit*1e34,2), 6.63, 'level two in 1e-34 J')
chain = 18*hbar*sin(pi/9)
check(round(chain*1e34,2), 6.49, 'chain in 1e-34 J')
check(round((2*unit-chain)/(2*unit),4), .0202, 'chain shortfall')
# A single continuum frequency in two real standing coordinates.
for n in range(1, 5):
    for sign in (-1,1):
        for other in (-1,1):
            check((1+sign*other)/2,int(sign==other),'traveling basis')
        for angle in (.19, .43, 2.):
            cos_amp, sin_amp = .2+.1j, -.7-.3j
            def b(i):
                return (cos_amp+1j*i*sin_amp)/sqrt(2)
            wave=sum(b(i)*exp(-1j*i*n*angle)/sqrt(2) for i in (-1,1))
            check(wave,cos_amp*cos(n*angle)+sin_amp*sin(n*angle),
                  'standing to traveling')
            omega=2*pi*velocity*n/length
            mass_density=.8
            root=sqrt(1/(2*mass_density*omega*length))
            field=sum(-1j*omega*(1+sign*i)*root*b(i)*exp(-1j*i*n*angle)
                      for i in (-1,1))
            check(field,sqrt(4*pi*velocity/(mass_density*length**2))*
                  (-1j*sqrt(n))*b(sign)*exp(-1j*sign*n*angle),
                  'current normalization')

# A basis key is a sorted tuple of occupied labels, with repeats.
def addscaled(out,vec,scale):
    for state,coefficient in vec.items():
        out[state]=out.get(state,0)+scale*coefficient
    return out

def current(n,vec):
    out={}
    if n==0:
        return out
    for state,coefficient in vec.items():
        k=state.count(abs(n))
        if n<0:
            new=tuple(sorted((*state,-n)))
            addscaled(out,{new:coefficient},sqrt(-n*(k+1)))
        elif k:
            p=state.index(n)
            addscaled(out,{state[:p]+state[p+1:]:coefficient},sqrt(n*k))
    return out

def stress(n,vec):
    # All input labels are at most the maximum input level.
    bound=max((sum(state) for state in vec),default=0)+abs(n)
    out={}
    for j in range(-bound,bound+1):
        left,right=sorted((j,n-j))
        if left*right!=0:
            addscaled(out,current(left,current(right,vec)),.5)
    return out

def checkvec(x,y,what):
    check(sum(abs(x.get(v,0)-y.get(v,0))**2
              for v in set(x)|set(y))**.5,0,what)

vac={():1.}
for n in (-1,0,1):
    checkvec(stress(n,vac),{},'global modes on vacuum')
created=stress(-2,vac)
checkvec(created,{(1,1):1/sqrt(2)},'two quanta')
check(sum(abs(z)**2 for z in created.values()),.5,'one string vacuum norm')
check(3*sum(abs(z)**2 for z in created.values()),1.5,'three independent strings')
for state in [(),(1,),(2,),(1,1),(1,2),(3,),(1,1,1)]:
    vec={state:1.}
    checkvec(stress(0,vec),{state:sum(state)},'list level')
    for m in range(-3,4):
        image=stress(m,vec)
        for ket,q in image.items():
            check(q,stress(-m,{ket:1.}).get(state,0),'mode adjoint')
        for n in range(-3,4):
            lhs=addscaled(stress(m,current(n,vec)),current(n,image),-1)
            rhs=addscaled({},current(m+n,vec),-n)
            checkvec(lhs,rhs,'current bracket')
            lhs=addscaled(stress(m,stress(n,vec)),stress(n,image),-1)
            rhs=addscaled({},stress(m+n,vec),m-n)
            if m+n==0:
                addscaled(rhs,vec,(m**3-m)/12)
            checkvec(lhs,rhs,'string stress bracket')

# Ground energies in units hbar*v/L. Compute the raw mode sum.
from math import fsum, tan
for n,c_est,rel in [(9,1.0020,.002031),(18,1.0005,.000508),
                    (36,1.0001,.000127),(144,1.0000,.000008)]:
    ground=n*fsum(sin(pi*j/n) for j in range(1,n))
    check(ground,n/tan(pi/(2*n)),'finite bead sum')
    excess=-6*(ground-2*n*n/pi)/pi-1
    check(round(1+excess,4),c_est,'finite charge table')
    check(round(pi*pi/(60*n*n),6),rel,'leading excess table')
    check(abs(excess-pi*pi/(60*n*n))<.05/n**4,True,'sample Taylor errors')
    if n==9:
        check(round(excess*100,3),.204,'relative charge shift')
print(f'Maximum discrepancy {max(errors.values()):.3g} ({max(errors,key=errors.get)}).')
print(f'PASS: {checks} scalar checks.')
