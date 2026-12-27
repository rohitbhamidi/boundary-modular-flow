"""Independent Chapter 15 checks on oscillator levels and Gaussian comparison."""
from math import pi, sin, cos, tan, log, sqrt, exp, erf, erfc, asin, factorial, comb
from cmath import exp as ce
from functools import lru_cache
from random import Random
rng=Random(3127)
count=0


def check(x,y,label,tol=1e-9):
    global count
    if isinstance(x,dict):
        for key in set(x)|set(y):
            check(x.get(key,0),y.get(key,0),label,tol)
        return
    assert abs(x-y)<=tol*max(1,abs(y)), (x,y,label)
    count+=1


def le(x,y,label):
    global count
    assert x<=y+1e-9*max(1,abs(y)), (x,y,label)
    count+=1


def add(out,w,v):
    for k,c in v.items():
        out[k]=out.get(k,0)+w*c
    return out


def dot(v,w):
    return sum(c.conjugate()*w.get(k,0) for k,c in v.items())


def norm2(v):
    return dot(v,v).real


def osc(j,v):
    out={}
    for k,c in v.items():
        m=k.count(abs(j))
        if j<0:
            out[tuple(sorted(k+(-j,)))]=c*sqrt(-j*(m+1))
        elif j>0 and m:
            y=list(k)
            y.remove(j)
            out[tuple(y)]=c*sqrt(j*m)
    return out


def L(n,v,alpha,beta):
    # Normalized monomials. Input may have any definite grade.
    if not v:
        return {}
    out={}
    level=sum(next(iter(v)))
    if n==0:
        return add({},level+(alpha**2+beta**2)/2,v)
    add(out,alpha+1j*n*beta,osc(n,v))
    for j in range(1,abs(n)):
        i=j if n>0 else -j
        add(out,.5,osc(n-i,osc(i,v)))
    for j in range(max(1,n+1),level+1):
        add(out,1,osc(n-j,osc(j,v)))
    return out


def parts(N,j=1):
    if N==0:
        yield ()
    for k in range(j,N+1):
        for p in parts(N-k,k):
            yield (k,)+p


def word(p,alpha,beta):
    v={():1}
    # Input partitions list positive indices in ascending order. Apply the
    # smallest first so that the largest stands on the left in the word.
    for n in p:
        v=L(-n,v,alpha,beta)
    return v


def oscillator():
    for c in (1,1.15,1.92,2,4.29):
        beta=sqrt((c-1)/12)
        for alpha in (0,.3,.73j*beta):
            for N in (0,1,3,5):
                v={p:complex(rng.random(),rng.random()) for p in parts(N)}
                K={}
                imag=0
                total=0
                for n in range(1,N+1):
                    add(K,n,osc(-n,L(n,v,alpha,beta)))
                    imag+=n*(alpha.imag+beta*n)*norm2(osc(n,v))
                    total+=norm2(osc(n,v))
                check(dot(v,K).imag,imag,'imaginary part')
                check(total,N*norm2(v),'oscillator degree')
                if N and beta:
                    le(1e-8,imag,'strict positivity')
                for m in range(-3,4):
                    for n in range(-3,4):
                        lhs=add(L(m,L(n,v,alpha,beta),alpha,beta),-1,L(n,L(m,v,alpha,beta),alpha,beta))
                        rhs=add({},m-n,L(m+n,v,alpha,beta))
                        if m+n==0:
                            add(rhs,c*(m**3-m)/12,v)
                        check(lhs,rhs,'Virasoro commutator')
            if c==1 and alpha==0:
                continue
            for N in range(1,7):
                pp=list(parts(N))
                if c==1:
                    continue
                # At h=0 restrict to words without L_{-1}; at h>0 use all words.
                for z in (alpha,1j*beta):
                    pl=[p for p in pp if abs((z*z+beta*beta)/2)>1e-12 or 1 not in p]
                    left=[word(p,z.conjugate(),beta) for p in pl]
                    right=[word(p,z,beta) for p in pl]
                    G=[[dot(u,v) for v in right] for u in left]
                    for i in range(len(G)):
                        for j in range(i+1):
                            check(G[i][j],G[j][i].conjugate(),'Gram Hermitian',1e-8)
                            check(G[i][j].imag,0,'Gram real',1e-8)
                    # Cholesky positive pivot check.
                    A=[]
                    for i in range(len(G)):
                        row=[]
                        for j in range(i+1):
                            d=G[i][j].real-sum(row[k]*(A[j][k] if j<i else row[k]) for k in range(j))
                            if i==j:
                                le(1e-10,d,'Gram positivity')
                                row.append(sqrt(d))
                            else:
                                row.append(d/A[j][j])
                        A.append(row)


def kappa(x):
    return -(log(x)/(1-x)+log(1-x)/x)/3


def geometry():
    for angles in [(-.3,.3,pi-.3,pi+.3),(0,.56,1.73,5.18),(.1,.7,3.1,4.2),(0,pi/2,pi,1.5*pi)]:
        h=[(angles[(i+1)%4]-angles[i])%(2*pi)/2 for i in range(4)]
        J=[-(-1)**i*(1/tan(h[i])+1/tan(h[i-1])) for i in range(4)]
        ell=lambda i,j:2*abs(sin((angles[i]-angles[j])/2))
        A=lambda n:sum(u*ce(1j*n*t) for u,t in zip(J,angles))
        x=ell(0,1)*ell(2,3)/(ell(0,2)*ell(1,3))
        for n in (-1,0,1):
            check(A(n),0,'low mode')
        pair=sum(J[i]*J[j]*ell(i,j)**2*log(ell(i,j)) for i in range(4) for j in range(i))/12
        check(pair,kappa(x),'pair variance')
        N=10000
        total=sum(abs(A(n))**2/(12*n*(n*n-1)) for n in range(2,N+1))
        le(abs(total-pair),sum(map(abs,J))**2/(24*N*(N+1)),'variance series tail')
    check(kappa(.5),4*log(2)/3,'symmetric variance')


def profile(x):
    alpha=asin(sqrt(x))
    J=1/sqrt(x*(1-x))
    def b(n):
        if n%2:
            return 0
        if n==0:
            return 2/pi*((pi/2-alpha)*tan(alpha)-alpha/tan(alpha))
        return 2*J*sin(n*alpha)/(pi*(n**3-n))
    return b


def fourth():
    for x in (.25,.4,.5,.75):
        b=profile(x)
        alpha=asin(sqrt(x))
        check(b(0)+2*sum(b(n)*cos(n*alpha) for n in range(2,5000)),0,'zero at endpoint',2e-8)
        for N in (4,6,8,10,12,24,60,120,240,480):
            aN=sum((N-2*n)*b(n)*b(N-n) for n in range(-4000,N//2+1))
            le(abs(aN)*N**3,20,'commutator cancellation scale')
            if N>8:
                continue
            Om={():1}
            for c in (1,1.7,2):
                # The h=0 auxiliary pair realizes the abstract Virasoro vacuum Gram form.
                beta=sqrt((c-1)/12)
                z=1j*beta
                C=lambda k:c*(k**3-k)/12
                # Negative indices n<0 on the far left give the commutator alone.
                outer_term=sum((N-2*n)*b(n)*b(N-n) for n in range(-4000,0))
                raw=add({},outer_term,L(-N,Om,z,beta))
                for n in range(0,N-1):
                    add(raw,b(n)*b(N-n),L(-n,L(n-N,Om,z,beta),z,beta))
                order=add({},aN,L(-N,Om,z,beta))
                for k in range(2,N//2+1):
                    l=N-k
                    term=L(-l,L(-k,Om,z,beta),z,beta)
                    dual=L(-l,L(-k,Om,-z,beta),-z,beta)
                    check(dot(dual,term),(2*l*k+C(l))*C(k)+(l==k)*C(k)**2,'ordered norm')
                    add(order,(2 if k<l else 1)*b(k)*b(l),term)
                check(raw,order,'ordered decomposition')


phi=lambda x:exp(-x*x/2)/sqrt(2*pi)
Phi=lambda x:.5*erfc(-x/sqrt(2))
G=lambda m,s:s*phi(m/s)+m*Phi(m/s)
pos=lambda x:max(x,0)


def stein_test():
    # For shifted positive parts h(t)=(t-u)_+, the derivative is 1_{t>u}.
    A0=lambda x:x*Phi(x)+phi(x)
    B0=lambda x:phi(x)-x*Phi(-x)
    for u in (-2.17,-.02,.57,2.79):
        def values(x):
            P,Q,p=Phi(x),Phi(-x),phi(x)
            A=A0(x)-A0(u) if x>u else 0
            B=B0(max(x,u))
            a=((1+x*x)*Q-x*p)/p
            b=((1+x*x)*P+x*p)/p
            f=-(Q*A+P*B)/p
            return f,x*f+A-B,int(x>u)-a*A-b*B
        for i in range(-16,17):
            x=i/4
            P,Q,p=Phi(x),Phi(-x),phi(x)
            a=((1+x*x)*Q-x*p)/p
            b=((1+x*x)*P+x*p)/p
            le(0,min(a,b),'Stein coefficients positive')
            check(a*A0(x)+b*B0(x),1,'Stein coefficient identity')
            f,g,j=values(x)
            le(abs(f),1,'Stein solution bound')
            le(abs(j),2,'Stein derivative bound')
            check(g-x*f,pos(x-u)-G(-u,1),'Stein equation')
            e=1e-5
            for k,y in enumerate((g,j)):
                check((values(x+e)[k]-values(x-e)[k])/(2*e),y,'Stein derivatives',1e-6)
    for n in (1,2,6,19,60,127):
        for p in (.1,.3,.5,.8):
            s=sqrt(n*p*(1-p))
            law=[(k-n*p,comb(n,k)*p**k*(1-p)**(n-k)) for k in range(n+1)]
            check(sum(x*x*r for x,r in law),s*s,'variance of copies')
            E3=p*(1-p)**3+(1-p)*p**3
            for m in (-8,-.5,0,.33,3):
                v=sum(pos(m+x)*r for x,r in law)
                le(abs(v-G(m,s)),3*n*E3/s**2,'Stein bound')
                le(pos(m),v,'Jensen')
                le(v-pos(m),.5*(sqrt(m*m+s*s)-abs(m)),'tail')
            t=.78
            check(sum(ce(1j*t*x)*r for x,r in law),
                  (p*ce(1j*t*(1-p))+(1-p)*ce(-1j*t*p))**n,'independent characteristic functions')
    for j in range(1,30):
        x=2.**(-j-1)
        for u in (x,1-x):
            c=2.63
            m=c*log(u/(1-u))/3
            s=sqrt(2*c*kappa(u))
            le(G(m,s)-pos(m),s*s/(4*abs(m)),'normal tail')
            le(s*s/(4*abs(m)),1.5,'endpoint uniformity')
    for c in (.1,.95,1,1.5,2,100):
        check(G(0,sqrt(2*c*kappa(.5))),sqrt(4*c*log(2)/(3*pi)),'normal at half')


def examples():
    check((pos(-2)+pos(2))/2,1,'opening')
    for r in (.05,.65,.99,.99999):
        for n in (2,3,5,29,125):
            remainder=(1-r)*r**(n-1)/2*(1/(n-1)-r/(n+1))
            check(-r**n/n+r**(n-1)/(2*(n-1))+r**(n+1)/(2*(n+1)),
                  r**n/(n*(n*n-1))+remainder,'regulated cosine mode')
            le(remainder,(1-r)*r**(n-1)/(2*(n-1)),'regulated remainder')
    var=2*3*kappa(.5)
    check(round(var,5),5.54518,'variance')
    check(round(sqrt(var),3),2.355,'spread')
    b=profile(.5)
    for j in range(20):
        k=4*j+2
        check(abs(b(k)),4/(pi*(k**3-k)),'equal-arc coefficient')
        check(k*k*abs(b(k))**2*(k**3-k)/12,4*k*k/(3*pi*pi*(k**3-k)),'energy obstruction')
        check(b(k+2),0,'vanishing harmonics')
    for N in (4,10,30,200):
        for n in (-100*N,-N,-1,0,1,N//2):
            m=N-n
            F=(N-2*n)/(m**3-m)
            le(abs(-4/m**3+3*N/m**4),80/N**3,'derivative bound')
            le(abs(F-1/N**2),2/(m*m*(m*m-1))+80*abs(n)/N**3,'commutator bound')
    check(norm2(word((2,2),0,0)),4.5,'coincidence example')
    check(round((2*kappa(.5))**2,3),3.417,'pair fourth lower')
    check(3.5/int(3.5),7/6,'copy charge')
    check(3/sqrt(10000),.03,'Stein fair signs')
    check(round(kappa(.25)*1.5/log(3),3),1.365,'outer range')
    check(round(G(0,sqrt(var)),5),.93944,'mean positive part')
    for u in (-40,-3,0,1,40):
        check(log(1+exp(u))-pos(u),log(1+exp(-abs(u))),'soft logarithm')


def exercises():
    partial=64/12*sum(1/(n*(n**2-1)) for n in (2,6,10))
    check(round(partial,5),.91967,'exercise 1 partial')
    check(round(kappa(.5),5),.92420,'exercise 1 exact')
    beta=sqrt(.5/12)
    for h,p in ((.5,sqrt(1-beta**2)),(0,1j*beta)):
        pp=[(2,),(1,1)]
        G2=[[dot(word(i,p.conjugate(),beta),word(j,p,beta)) for j in pp] for i in pp]
        check(G2[0][0],4*h+.75,'exercise 2 top left')
        check(G2[0][1],6*h,'exercise 2 mixed')
        check(G2[1][1],4*h*(2*h+1),'exercise 2 bottom right')
        check(G2[0][0]*G2[1][1]-G2[0][1]*G2[1][0],4*h,'exercise 2 determinant')
    sample=sum(pos((s+t)/sqrt(2)) for s in (-1,1) for t in (-1,1))/4
    check(round(sample,5),.35355,'exercise 3 signs')
    check(round(G(0,1),5),.39894,'exercise 3 normal')
    check(round(abs(G(0,1)-sample),5),.04539,'exercise 3 error')
    check(round(6/sqrt(2)**3,5),2.12132,'exercise 3 bound')
    check(round(2*sample,5),.70711,'exercise 3 scaled signs')
    check(round(G(0,2),5),.79788,'exercise 3 scaled normal')
    for m,s in ((-3,4),(0,4),(2.7,1.5)):
        r=sqrt(m*m+s*s)
        p=(1+m/r)/2
        check(r*(2*p-1),m,'exercise 4 mean')
        check(p*(r-m)**2+(1-p)*(-r-m)**2,s*s,'exercise 4 variance')
        check(p*r,pos(m)+(r-abs(m))/2,'exercise 4 equality')
        if m==-3:
            check(p,.2,'exercise 4 positive probability')
            check(p*r,1,'exercise 4 positive part')
            check(s*s/(4*abs(m)),4/3,'exercise 4 last bound')
        if m==0:
            check(p*r,s/2,'exercise 4 centered')


def added_examples():
    # Exchange scale in kelvin and zero-field molar slope at c=1.
    scale=1.602176634e-22/1.380649e-23
    X=.90*scale
    dX=.01*scale
    check(round(X,2),10.44,'exchange scale in kelvin')
    check(round(dX,2),.12,'exchange uncertainty')
    slope=2*8.31446/(3*X)
    check(round(slope,3),.531,'molar slope per charge')
    check(round(slope*dX/X,3),.006,'propagated slope error')
    inferred=3*X*slope/(2*8.31446)
    check(inferred,1,'inferred unit charge')
    check(round(8*log(2)*inferred/3,4),1.8484,'conditional variance')
    check(round(1/(8*pi),3),.040,'tail bound at eight')
    for n in (4,20,24,160):
        b=range(-n//2,n//2)
        k=[2*pi*(j+.5)/n for j in b]
        check(sum(-2*cos(x)<0 for x in k),n//2,'filled waves')
        for x in k:
            check(ce(1j*x*n),-1,'antiperiodic wave')
            le(1e-3,abs(2*cos(x)),'nonzero levels at sample sizes')
    for j in (2,3,4):
        jump=sum((-2)*(-1)**i*ce(1j*i*j*pi/2) for i in range(4))
        check(abs(jump),8 if j==2 else 0,'equal pair Fourier numerator')
    for N in (2,3,4,6,40):
        for n in range(-110,min(N//2,N-2)+1):
            m=N-n
            le(0,N-2*n,'interchanged difference')
            le(N-2*n,2*m,'negative index control')
            le((N-2*n)/m**3,8/N**2,'crude coefficient')
    for length in (10,50):
        W=sum(1/j**4 for j in range(1,length+1))
        check(sum(j**3/(W*j**4) for j in range(1,length+1)),
              sum(1/j for j in range(1,length+1))/W,'truncated inverse-fourth law')
    beta=sqrt((1.5-1)/12)
    check(beta**2,1/24,'charge parameter')
    p=1j*sqrt(1/24-1/48)
    check((p*p+beta**2)/2,1/96,'imaginary shift')
    for c in (64,128,256):
        for x in (.48,.5,.52):
            m=c*log(x/(1-x))/3
            sd=sqrt(2*c*kappa(x))
            le(pos(m),G(m,sd),'normal graph at least sharp')
            le(G(m,sd)-pos(m),sd/2,'variance estimate for graph')
            if x==.5:
                check(G(m,sd)/c,sqrt(4*log(2)/(3*pi*c)),'height at exchange')
                if c!=128:
                    check(round(G(m,sd)/c,6),.067798 if c==64 else .033899,
                          'printed height')
    partial=64/12*(1/6+1/210+1/990)
    tail=kappa(.5)-partial
    check(round(tail,5),.00452,'three terms tail')
    le(tail,64/(12*220),'telescoping majorant')
    le(64/(12*220),.025,'rounded majorant')
    for u in (-4,0,1.5):
        # s = tan(t), the absolutely integrable Laplace expression.
        steps=5000
        total=0.
        for j in range(steps):
            t=(j+.5)*pi/(2*steps)
            total+=u*u/(sin(t)**2+u*u*cos(t)**2)
        check(total/steps,abs(u),'absolute value integral')
    for a,b,d,e in ((0,1,2,3),(0,2,3,6),(1,2,2.01,3)):
        x=(b-a)*(e-d)/((d-a)*(e-b))
        J1=log((d-b)/(e-b))-log((d-a)/(e-a))
        J2=log((e-a)/(e-b))-log((d-a)/(d-b))
        check(J1,log(1-x),'left cross term')
        check(J2,log(1-x),'right cross term')
        check(-2*64/12*(J1+J2),-64/3*log(1-x),'Dirac two chiralities')
    check(round(64/3*log(2),5),14.78714,'Dirac line at the exchange')
    check(comb(48,2),1128,'even lists')
    p=1/24
    rate=-4*(p*log(p)+(1-p)*log(1-p))
    check(round(rate,6),.692821,'binomial rate')
    for c in (12,120,1200):
        exact=log(comb(4*c,c//6))
        le(rate*c-log(4*c+1),exact,'count lower')
        le(exact,rate*c,'count upper')
    from math import asinh
    n=10**6
    left=2/(3*n)*sum(asinh(sin(pi*j/(2*n))) for j in range(n))
    right=left+2*asinh(1)/(3*n)
    for end in (left,right):
        check(round(end,6),.388748,'light bound coefficient')
        le(end,rate,'count exceeds allowed rate')


if __name__=='__main__':
    for test in (oscillator,geometry,fourth,stein_test,examples,exercises,added_examples):
        test()
        print(test.__name__, 'PASS')
    print('PASS',count,'scalar checks')
