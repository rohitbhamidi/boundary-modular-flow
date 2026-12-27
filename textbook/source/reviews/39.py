"""Chapter 39, Python 3. All tests use the standard library."""
from cmath import exp as cexp
from math import (asin, asinh, cos, erf, erfc, exp, fsum, isclose, lgamma,
                  log, pi, sin, sqrt)


def close(x, y, tol=2.e-10):
    assert isclose(x, y, rel_tol=tol, abs_tol=tol), (x, y)


def integrate(f, lo, hi, n=2048):
    h=(hi-lo)/n
    return h/3*(f(lo)+f(hi)+fsum((4 if i%2 else 2)*f(lo+h*i)
                                  for i in range(1,n)))


def H(p,q):
    if q==1:
        return -sum(x*log(x) for x in p)
    return log(sum(x**q for x in p))/(1-q)


p=(.75,.25)
print("Pure spin", H(p,0), H(p,.5), H(p,1))
close(exp(H(p,.5)), (sqrt(3)+1)**2/4)
for a in (.5,.75,1.2,1.5,2.,3.):
    close(exp((a-1)*H(p,2-a)), sum(x*x**(1-a) for x in p))
    w=[sqrt(x)*x**((1-a)/(2*a)) for x in p]
    close(exp((a-1)*H(p,1/a)), sum(x*x for x in w)**a)
close(.5*erfc(1/sqrt(2)),.15865525393145707)
for k in range(1,100):
    h=k/100
    r,s,d,w=(1-h)/2,2*h-1,1.5*(1-h),1.
    close(4*r+s,1)
    close(2*r+s,h)
    close(r+s+d,1)
    assert (min(r,s,d,w)>0 and d>=.5)==(.5<h<=2/3)
close(1-2*.87e-4,.999826)
close(2*.11e-4,.000022)
close(2*(.89-.87)*1e-4,.000004)

# Figure 39.1. Enumerate all deterministic decisions, retaining the
# smallest accepting set when the reward is tied.
for i in range(201):
    t=i/100
    reward,mass=max((sum((p[j]-t/2)*x[j] for j in range(2)),
                     -sum(p[j]*x[j] for j in range(2)))
                    for x in ((0,0),(1,0),(0,1),(1,1)))
    close(reward,max(0.,.75-t/2)+max(0.,.25-t/2))
    close(-mass,1 if t<.5 else .75 if t<1.5 else 0.)


def spin(a,b,theta):
    # Eigenvalues a,1-a for the signal, b,1-b for the reference.
    # The angle relates their eigenbases. An effect has positive
    # support only on the positive eigenvalues of the signed matrix.
    c=cos(theta)
    s=sin(theta)
    A=a*c*c+(1-a)*s*s
    D=1-A
    B=(2*a-1)*s*c
    weights=((c*c,s*s),(s*s,c*c))
    law=[(log(r/u),r*weights[i][j]) for i,r in enumerate((a,1-a))
         for j,u in enumerate((b,1-b))]
    def reward(t,reverse=False):
        x,y,z=A-t*b,D-t*(1-b),B
        if reverse:
            x,y,z=b-t*A,1-b-t*D,-t*B
        d=sqrt((x-y)**2+4*z*z)
        return (max(0.,x+y+d)+max(0.,x+y-d))/2
    def accept(t):
        x,y=A-t*b,D-t*(1-b)
        d=sqrt((x-y)**2+4*B*B)
        if x+y+d<=0: return 0.
        if x+y>d: return 1.
        return .5+(A-D)*(x-y)/(2*d)+2*B*B/d
    def tail(ell):
        return sum(w for u,w in law if u>ell)
    # The last positive eigenvalue disappears when the determinant
    # vanishes. Each integral runs only to that endpoint.
    m=A*(1-b)+D*b
    root=sqrt(m*m-4*a*(1-a)*b*(1-b))
    hi=(m+root)/(2*b*(1-b))
    rev=(m+root)/(2*a*(1-a))
    positive=integrate(lambda t: reward(t)/t,1,hi)
    negative=integrate(lambda t: reward(t,True)/t**2,1,rev)
    mean=sum(u*w for u,w in law)
    close(positive+negative,mean,1.e-8)
    close(sum(exp(-u)*w for u,w in law),1.)
    affinity=sum(exp(-u/2)*w for u,w in law)
    fidelity=sqrt(A*b+D*(1-b)+2*sqrt(a*(1-a)*b*(1-b)))
    assert affinity<=fidelity+1.e-12
    for i in range(1,20):
        ell=i/10
        t=exp(ell)
        close(reward(t,True),1-t+t*reward(1/t))
        h=1.e-5
        close(accept(t),reward(t)-t*(reward(t+h)-reward(t-h))/(2*h),1.e-8)
        for d in (.1,.7,1.8,2.3):
            assert sqrt(tail(ell+d))<=sqrt(accept(t))+exp(-d/2)+1.e-9
            assert sqrt(accept(exp(ell+d)))<=sqrt(tail(ell))+exp(-d/2)+1.e-9
    return mean,affinity,fidelity,tail(log(2)),accept(2.)


print("Mean, affinity, root fidelity, modular and test tails at log 2")
a=(4+sqrt(7))/8
example=spin(a,.75,.5*asin(sqrt(3/7)))
print(example)
close(example[1],(9*sqrt(3)+5)/(8*sqrt(7)))
close(example[2],sqrt(10+3*sqrt(3))/4)
close(example[3],a*(1-2/sqrt(7))/2)
assert example[-1]==0 and example[-2]>0
for a in (.62,.7,.84,.94):
    for b in (.52,.7,.84,.91):
        for theta in (.24,.38,.72,1.1):
            spin(a,b,theta)


def solve(A,y):
    rows=[list(r)+[v] for r,v in zip(A,y)]
    for k in range(len(y)):
        pivot=max(range(k,len(y)),key=lambda i:abs(rows[i][k]))
        rows[k],rows[pivot]=rows[pivot],rows[k]
        d=rows[k][k]
        assert abs(d)>1.e-12
        rows[k]=[x/d for x in rows[k]]
        for i in range(len(y)):
            if i!=k:
                f=rows[i][k]
                rows[i]=[u-f*v for u,v in zip(rows[i],rows[k])]
    x=[r[-1] for r in rows]
    for r,v in zip(A,y):
        close(sum(a*b for a,b in zip(r,x)),v)
    return x


def anchors(N,linear):
    c=N/2
    l=lgamma(N+1)
    sd=sqrt(8*c*log(2)/3)
    stop=.08*c
    z=stop/sd
    def moment(s):
        # Divide the s=1 equation by g before evaluating any powers.
        norm=l if s==1 else 0.
        if linear:
            return exp(s*stop-norm)
        mass=erfc(z/sqrt(2))
        integrand=lambda u:sqrt(2/pi)*exp(s*sd*u-u*u/2-norm)
        return integrate(integrand,0,z,8192)+mass*exp(s*stop-norm)
    rows=[]
    for s in (-1,-.5,0,1):
        norm=l if s==1 else 0.
        rows.append([exp(-s*log(4)-norm),exp(-norm),moment(s),
                     exp(s*(l+c)-c-norm)])
    a,b,d,w=solve(rows,[1,.6,1,1])
    eu=stop if linear else (sd*sqrt(2/pi)*(1-exp(-z*z/2))
                            +stop*erfc(z/sqrt(2)))
    mean=-a*log(4)+d*eu+exp(-c)*w*(l+c)
    G=sqrt(4*c*log(2)/(3*pi))
    return (a,b,d,w),mean,mean/(.048*c if linear else 1.2*G)


print("N, deterministic U, scaled masses, mean, ratio to asymptote")
for N in (64,256,512,1024,4096,32768):
    for linear in (False,True):
        x,m,r=anchors(N,linear)
        assert (min(x)>0)==(N>=256)
        print(N,linear,x,m,r)
        if N==32768:
            assert abs(r-1)<.03
# Test the reference switch for noncommuting faithful states on the
# observed algebra itself. Matrices are real here, stored row by row.
def matrix(a, theta):
    s,c=sin(theta),cos(theta)
    h=a*c*c+(1-a)*s*s
    v=(2*a-1)*c*s
    return (h,v,v,1-h)


def multiply(a,b):
    return tuple(a[2*i]*b[j]+a[2*i+1]*b[2+j]
                 for i in range(2) for j in range(2))


def combine(a,b,t):
    return tuple(x+t*y for x,y in zip(a,b))


def trace(a):
    return a[0]+a[3]


def transpose(a):
    return (a[0],a[2],a[1],a[3])


def scaled(a,t):
    return tuple(t*x for x in a)


def det(a):
    return a[0]*a[3]-a[1]*a[2]


one=(1.,0.,0.,1.)


def root(a):
    h=sqrt(det(a))
    return scaled(combine(a,one,h), 1/sqrt(trace(a)+2*h))


def inverse(a):
    return scaled((a[3],-a[1],-a[2],a[0]), 1/det(a))


def positive(a):
    assert min(a[0],a[3],det(a))>=-1.e-10


def projection(a):
    d=sqrt((a[0]-a[3])**2+4*a[1]**2)
    if trace(a)<=-d:
        return scaled(one,0.)
    if trace(a)>d:
        return one
    return scaled(combine(a,one,(d-trace(a))/2),1/d)


def event(a,b):
    return trace(multiply(a,b))


def conjugate(v,y):
    return multiply(multiply(v,y),transpose(v))


def hs(a):
    return sqrt(event(a,transpose(a)))


nchecked=0
for i in range(1,21):
    signal=matrix(.82,.03*i)
    reference=matrix(.72,-.2*i)
    sandwich=inverse(root(root(reference)))
    K=2*log(hs(conjugate(sandwich,signal)))
    for a,b in ((signal,reference),(reference,signal)):
        for t in (.03,.19,.5,1.2,3.):
            B=combine(a,b,exp(-t))
            v=multiply(root(a),inverse(root(B)))
            assert hs(combine(multiply(v,root(B)),root(a),-1))<1.e-12
            positive(combine(one,multiply(transpose(v),v),-1))
            positive(combine(scaled(a,exp(t)),conjugate(v,b),-1))
            h=combine(one,v,-1)
            assert hs(multiply(h,root(a)))<=exp(-t/2)+1.e-10
            error=exp(-t/2) if a==signal else sqrt(2)*exp(K/4-t/4)
            assert hs(multiply(h,root(signal)))<=error+1.e-10
            for ell in (-2.,-.7,.0,.07,.31,.55):
                q=projection(combine(signal,a,-exp(ell+2*t)))
                p=projection(combine(signal,b,-exp(ell)))
                y=conjugate(transpose(v),q)
                positive(y)
                positive(combine(one,y,-1))
                assert event(b,y)<=exp(-ell-t)+1.e-10
                assert event(signal,y)<=event(signal,p)+exp(-t)+1.e-10
                assert sqrt(max(0.,event(signal,q)))<=sqrt(
                    event(signal,p)+exp(-t))+error+1.e-10
                nchecked+=1
print("reference switches checked",nchecked)

# Four-word telescoping on a noncommuting deformation. The triangle
# bound is tested before dividing by the square root of its trace.
for k in range(1,25):
    r=matrix(.53+k*.015,.057*k)
    z=root(root(root(r)))
    V=(1.02,0.,0.,1.)
    X=multiply(z,V)
    a=multiply(X,transpose(X))
    w=multiply(a,a)
    diff=combine(X,z,-1)
    terms=(multiply(diff,multiply(transpose(X),a)),
           multiply(z,multiply(transpose(diff),a)),
           multiply(multiply(z,z),multiply(diff,transpose(X))),
           multiply(multiply(z,z),multiply(z,transpose(diff))))
    check=(0.,0.,0.,0.)
    for term in terms:
        check=combine(check,term,1)
    assert hs(combine(check,combine(w,root(r),-1),-1))<1.e-11
    def eighth(y):
        yy=multiply(y,transpose(y))
        return hs(multiply(yy,yy))**.25
    assert hs(check)<=4*eighth(diff)*max(1,eighth(X))**3+1.e-11
    newroot=scaled(w,1/hs(w))
    assert hs(combine(newroot,root(r),-1))<=2*hs(check)+1.e-11

# Smooth cutoff on [0,1]. The Fourier integral of the negative
# half-line is evaluated exactly. Positive arguments use quadrature.

def cutoff(x):
    if x<=0:
        return 1.
    if x>=1:
        return 0.
    return 1-35*x**4+84*x**5-70*x**6+20*x**7

def fourier(t):
    w=.125-1j*t
    x=1/w
    # Integrate the derivative of the cutoff, a polynomial on (0,1).
    if abs(t)<2:
        f=lambda z:140*z**3*(1-z)**3*exp(z/8)
        return (integrate(lambda z:f(z)*cos(t*z),0,1)-
                1j*integrate(lambda z:f(z)*sin(t*z),0,1))*x/(2*pi)
    # Repeated integration by parts is stable away from the origin.
    data=[0,0,0,140,-420,420,-140]
    value=0.
    while data:
        value+=(cexp(w)*sum(data)-data[0])*x
        data=[k*c for k,c in enumerate(data) if k]
        x/=-w
    return value/w/(2*pi)

step=.025
freq=[(k*step,fourier(k*step)) for k in range(12001)]
norm=step*(2*fsum(abs(z) for t,z in freq)-abs(freq[0][1]))
assert 1<norm<3
for x in (-4.,-.1,0.,.2,.5,.77,1.,2.,6.):
    f=step*(2*fsum((cexp(1j*t*x)*z).real for t,z in freq)-freq[0][1].real)
    close(f,exp(x/8)*cutoff(x),1.e-7)
print("numerical L1 norm of cutoff transform",norm)

for k in range(1,81):
    p=(k/81,1-k/81)
    q=(1-k/162,k/162)
    M=(sin(k),cos(k),cos(k/3),sin(k/3))
    M=scaled(M,1/hs(M))
    D=[log(q[j]/p[i]) for i in range(2) for j in range(2)]
    U=[M[2*i+j]*(p[i]*q[j])**(-.125)
       for i in range(2) for j in range(2)]
    F=hs(multiply(U,transpose(U)))**2
    for j in range(12):
        Y=matrix(1.,j/4)
        prob=hs(multiply(Y,M))**2
        weight=p[0]*Y[0]+p[1]*Y[3]
        for u in (.03,.8,1.5):
            tail=sum(z*z for z,d in zip(M,D) if d>u)
            smooth=tuple(z*cutoff(d-u) for z,d in zip(M,D))
            assert hs(combine(M,smooth,-1))<=sqrt(tail)+1.e-11
            assert hs(multiply(Y,smooth))<=norm*exp(u/8)*(weight*F)**.25
            assert sqrt(prob)<=sqrt(tail)+norm*exp(u/8)*(weight*F)**.25
print("PASS. The four masses are abstract test data.")
