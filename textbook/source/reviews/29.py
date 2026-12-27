"""Chapter 29. Enumerations and quadratures, Python 3 standard library."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import permutations, combinations, product
from math import factorial, prod, comb, e, exp, fsum, log, pi, sin, cos, sqrt

getcontext().prec = 60


def distance(p, q):
    inverse = {i: n for n, i in enumerate(p)}
    r = [inverse[j] for j in q]
    seen = set()
    ans = 0
    for j in r:
        while j not in seen:
            seen.add(j)
            j = r[j]
            ans += j not in seen
    return ans


def tree():
    identity = (0, 1, 2, 3)
    a, b = (3, 2, 1, 0), (1, 0, 3, 2)
    double = [(12, 1), (20, 2), (18, 1), (18, 1), (16, 1), (12, 1)]
    for D0, expected in zip(combinations(range(4), 2), double):
        pins = [identity]*4
        i, j = sorted(set(range(4))-set(D0))
        pins[i], pins[j] = a, b
        vals = []
        for p, q in product(permutations(identity), repeat=2):
            v = sum(l*distance(s, t) for l, s, t in
                    zip((4, 5, 4, 5), (p, p, q, q), pins))
            vals.append(v+2*distance(p, q))
        assert (min(vals), vals.count(min(vals))) == expected
        print('doubleton', D0, 'power, multiplicity',
              min(vals)/2, vals.count(min(vals)))
    for n in range(1, 8):
        one = tuple(range(n))
        cycle = one[1:]+one[:1]
        count = sum(distance(one,p)+distance(p,cycle) == n-1
                    for p in permutations(one))
        assert count == comb(2*n, n)//(n+1)
    # Common shortest paths through the four prescribed chains.
    for parts in ((1,1,1,1),(1,1,1,3),(2,2,1,1),(3,1,2,2)):
        n=sum(parts)
        one=tuple(range(n))
        def chain(match):
            out=list(range(1,n+1))
            for j in identity:
                out[sum(parts[:j+1])-1]=sum(parts[:match[j]])
            return tuple(out)
        g,h=chain(a),chain(b)
        count=sum(distance(one,p)+distance(p,g)==n-2 and
                  distance(one,p)+distance(p,h)==n-2 for p in permutations(one))
        assert count==prod(comb(2*k,k)//(k+1) for k in parts)
    assert [comb(2*j,j)//(j+1) for j in range(5)]==[1,1,2,5,14]
    # Four-qubit coherent input, counts in diagonal bases.
    plus = [abs((1+(-1)**sum(bits))/sqrt(32))**2
            for bits in product((0,1),repeat=4)]
    assert abs(sum(plus)-1) < 1e-12 and plus[1] == 0
    assert abs(plus[0]-1/8)<1e-12 and (plus[0]-plus[1])/(plus[0]+plus[1])==1
    assert F(1,2)*F(1,4)**2*2==F(1,16)
    assert (D('1')-D('.79'))/D('.06')==D('3.5')
    assert (4**2,4**2.5,4)==(16,32,4)
    print('coherent bit, two-edge cut',log(2),2*log(2))
    print('visibility shortfall', 1-.79, 'in quoted errors', (1-.79)/.06)
    m = 16
    small = 2*m**-3.5
    assert round((2/small)**(1/7))**2 == m
    assert small==1/8192 and abs((2/small)**(1/7)-4)<1e-14
    L=log(m)
    print('L, separation, gap scale',L,L-log(2),small)
    print('tree fit example',4*L,4.5*L-.5,2*L)
    # Each cut assignment, in units of L/2.
    colors=[(0,0),(1,1),(1,0),(0,1)]
    for subset,target in [('u',(4,14,7,15)),('B',(5,13,6,16)),
                          ('uB',(9,9,2,20)),('uv',(8,10,11,11)),
                          ('uC',(9,9,12,10))]:
        costs=tuple(2*(l!=r)+sum(z*((i in subset)!=v)
                    for i,z,v in zip('uBvC',(4,5,4,5),(l,l,r,r)))
                    for l,r in colors)
        assert costs==target
    for m in range(1,33):
        moments=[factorial(k)*comb(m+k-1,k) for k in range(5)]
        poly=[m,-2,1]
        mean=sum(v*moments[i] for i,v in enumerate(poly))
        second=sum(v*w*moments[i+j] for i,v in enumerate(poly)
                   for j,w in enumerate(poly))
        assert mean==m*m and second-mean**2==4*m**3+2*m*m+2*m
    assert 9>2*log(9) and 6*log(4)>5
    assert F(11,2)-F(2,5)==F(51,10)
    assert F(3,2)*F(1,2)==F(3,4)
    assert (1-F(3,4))*F(1,2)==F(1,8)
    print('test counts',4+comb(4,2)//2,comb(4,2)*2,comb(4,2))
    print('pure and mixed crossed constants',2*log(2)-1,4*log(3*pi/8))


def integral(f):
    n = 40000
    def term(j):
        a = (j+.5)*pi/(2*n)
        return 2*cos(a)**2*f(4*sin(a)**2)/n
    return fsum(term(j) for j in range(n))


def balanced():
    for f, goal in [(lambda x:x*log(x),.5), (lambda x:x*x,2),
                    (sqrt,8/(3*pi)),(lambda x:x/(x+.5),.5)]:
        value = integral(f)
        assert abs(value-goal)<1e-9
        print('balanced integral',value,'analytic difference',value-goal)


def phase():
    d = D(16384)
    h = 2*(1+1/d).ln()
    H = lambda p: -(1-p)*(1-p).ln()-p*(p/(d-1)).ln()
    lo,hi = D('.0000053'),D('.000006')
    assert H(lo)<h<H(hi)
    assert D('2.718')**22>(d-1)/lo
    assert D('2.719')**21<(d-1)/hi
    assert 23*lo<2/(d+1)<h<2/d<21*hi
    assert hi<4*(d-1)/d**2
    base=sum(F(1,factorial(k)) for k in range(7))
    assert base==F(1957,720)>F(2718,1000)
    assert base+F(8,7*factorial(7))<F(2719,1000)
    print('target entropy',h)
    for i in range(145):
        p = (lo+hi)/2
        if H(p)>h:
            hi=p
        else:
            lo=p
    assert abs(H(p)-h)<D('1e-47')
    A = (1-p).sqrt()+((d-1)*p).sqrt()
    B = (1-p).sqrt()-(p/(d-1)).sqrt()
    c = 1-d*p/(d-1)
    g1 = ((A**4+(d-1)*B**4)/d).ln()
    g2 = 2*h+((1+(d-1)*c**4)/d).ln()
    assert 0 < g1 < g2 < 2*h < 4/d < D('.00025')
    assert 0<B<1 and A<D('1.32')
    assert (D('1.32')**4-1)/d<D('.00025')
    assert abs(A*A+(d-1)*B*B-d)<D('1e-52')
    assert 4*3+2*3==18
    r = 10000*(1+1/d)**2
    T = p*(1-(r-1)/(d-1))
    assert T>D('2.06e-6')>D('1e-6')+D('1e-12')
    print('p,g1,g2,T', *map(float,(p,g1,g2,T)))
    for N in (1,3,100):
        q = 2*d*N+1
        X,M = (d*N)**2*q,(d+1)*N*q
        assert M<X<M*M
        if N==1:
            assert (q,X,M)==(32769,8796361457664,536920065)
        for adjacent,pair in product((True,False),(True,False)):
            if adjacent:
                E=(d*N).ln() if pair else h+(d*N*q).ln()
                R=(2*(d*N).ln()-g1 if pair else
                   2*(d*N*q).ln()-((1+(d-1)*c**4)/d).ln())
                expected=g1 if pair else g2
            else:
                E=D(0) if pair else X.ln()
                R=2*E
                expected=0
            assert abs(2*E-R-expected)<D('1e-50')
        assert abs(2*M.ln()-(2*(d*N*q).ln()+H(p)))<D('1e-47')
        assert abs(T-p*(1-((100*M)**2-(d*N*q)**2) /
                           ((d-1) * (d*N*q)**2))) < D('1e-45')
    rows=((1,0),(0,1),(1,1),(1,2))
    det=[a*d0-b*c0 for (a,b),(c0,d0) in combinations(rows,2)]
    assert det==[1,1,2,-1,-1,1]
    for q in (3,5,9,15):
        rows = [(a,b,(a+b)%q,(a+2*b)%q) for a,b in product(range(q),repeat=2)]
        for i,j in combinations(range(4),2):
            assert len({(row[i],row[j]) for row in rows})==q*q
    # Two-outcome products read on opposite sites.
    for a,b in product(range(21),repeat=2):
        x,y=F(a,20),F(b,20)
        miss=x*(1-y)+y*(1-x)
        if miss<F(1,2):
            assert min(x*y,(1-x)*(1-y))<=miss**2


def exercises29():
    assert abs(abs((1+1j)/sqrt(32))**2-1/16)<1e-14
    assert 1j*(-1j)==1
    for eta in (0,.1,.4):
        L=20
        assert (1-2*eta)*L-log(2)>0
    head=sum((F(1,2),F(1,4)))
    assert 1-head==F(1,4)
    assert abs(2-2*sqrt(head)-(2-sqrt(3)))<1e-14
    rows=[(a,b,(a+b)%4,(a+2*b)%4) for a,b in product(range(4),repeat=2)]
    assert len({(r[0],r[3]) for r in rows})==8
    assert len({(r[1],r[2]) for r in rows})==16
    assert abs(log(16)-log(8)-log(2))<1e-14


def rings():
    states=list(product((0,1),repeat=4))
    for p,b in [(1,1),(2,1),(3,2),(5,1)]:
        x,m=p+2*b,p+b
        sizes=[]
        for t in states:
            w=sum(t[i]!=t[i-1] for i in range(4))
            sizes.append((m*w,b*w+p*min(sum(t),4-sum(t))))
        for s in product(range(x+1),repeat=4):
            costs=[sum((x-a if u else a) for a,u in zip(s,t)) for t in states]
            r=[u+v[0] for u,v in zip(costs,sizes)]
            c=[u+v[1] for u,v in zip(costs,sizes)]
            assert min(r)==min(c)
            if s==(b,b,0,0):
                assert min(r)==2*b and r.count(min(r))==1
            if s==(x,x,0,0):
                assert min(r)==2*m and r.count(min(r))==1
            if s==(x,0,x,0):
                assert min(r)==2*x and r.count(min(r))==2
        print('binary log sizes',p,b,'tested',(x+1)**4,'register choices')
    for a,c in product(range(1,19),repeat=2):
        X=a*c
        if X==1: continue
        alpha,beta=F(a*(c*c-1),X*X-1),F(c*(a*a-1),X*X-1)
        assert alpha*X*X+beta*X==a*c*c
        assert beta*X*X+alpha*X==c*a*a
        assert alpha*a<=1 and beta*c<=1
    for P,B in ((2,2),(4,3),(8,2)):
        s=P*(P*B)**2
        t=4*s
        D0=P**4
        assert comb(s+t-1,t)**4<=15**t
        assert comb(D0+t-1,t)*t**t>=D0**t
    P,B=2**16,4
    K=4*P**3*B**2
    delta=sqrt(10*e*K/P**4)
    assert abs(delta-2*sqrt(10*e)*B/sqrt(P))<1e-12
    print("cap, distance bound",delta,sqrt(2-2*delta))


def phase_and_ring_checks():
    from fractions import Fraction as Q
    from itertools import permutations, product
    from math import comb
    d = 16384
    q = 2*d+1
    M = (d+1)*q
    F = (d*q)**2
    assert (q,M,F)==(32769,536920065,288247968606191616)
    assert (100*M)**2==2882831561996042250000
    assert d*F==4722654717643843436544
    eps = Q(1,1000)
    for j,lo in [(100,10001),(110,12101),(120,14401)]:
        R = Q(j*M)**2/F
        assert lo<R<lo+1<d
        for n in (1,2,19,10**5):
            h = 2*d*n+1
            assert Q((j*(d+1)*n*h)**2,(d*n*h)**2)==R
        L,U = (p*(d-R)/(d-1) for p in (Q(53,10**7),Q(6,10**6)))
        if j==100:
            assert R==Q(167792640625,16777216)
            assert L>Q(53,10**7)*(1-Q(10002,d))>Q(194,10**8)
        if j==110:
            assert L>Q(138,10**8)>eps**2+eps**4
        if j==120:
            assert U<Q(73,10**8)<eps**2+eps**4
        print('bond multiplier, missed interval',j,float(L),float(U))
    P,B=4,2
    X,M=P*B**2,P*B
    assert (X,M**2,X**2)==(16,64,256)==(P*B**2,P**2*B**2,P**2*B**4)
    alpha=Q(2*(8**2-1),X**2-1)
    beta=Q(8*(2**2-1),X**2-1)
    assert (alpha,beta)==(Q(42,85),Q(8,85))
    assert alpha+beta/16==Q(1,2) and alpha+beta==Q(10,17)
    print('single qubit',alpha,beta,alpha+beta/16,alpha+beta)
    ident4=range(4)
    for j in (2,3,4):
        ident=tuple(range(j))
        cycle=ident[1:]+ident[:1]
        def distance(u,v):
            p=[u.index(i) for i in v]
            seen=set()
            length=j
            for i in ident:
                if i in seen:
                    continue
                length-=1
                while i not in seen:
                    seen.add(i)
                    i=p[i]
            return length
        group=list(permutations(ident))
        dist={(u,v):distance(u,v) for u,v in product(group,repeat=2)}
        count=0
        for t in product(group,repeat=4):
            D=sum(dist[t[i],t[i-1]] for i in ident4)
            W=sum(dist[(cycle if i%2==0 else ident),t[i]] for i in ident4)
            excess=4*W+3*D-8*(j-1)
            assert excess>=D
            count+=excess==0
        assert count==comb(2*j,j)//(j+1)
        print('opposite copies, leading count',j,count)


def cap_tests():
    from fractions import Fraction
    from itertools import product
    from math import comb, e, isclose, log, sqrt
    from random import Random

    # One swap mask per subset of the four sites. Averaging all
    # masks projects onto the four local symmetric subspaces.
    trace = wick = 0
    for i, j, mask in product(range(16), repeat=3):
        changes = (i ^ j) & mask
        swapped = (i ^ changes, j ^ changes)
        trace += swapped == (i, j)
        wick += (swapped == (i, j)) + (swapped == (j, i))
    assert trace == 16 * 81
    mean = Fraction(wick, 16 * 16 * 17)
    assert mean == Fraction(81, comb(17, 2))
    print("Power dimension and projection", trace // 16, mean)
    assert 5 * e > 1
    for s in range(1, 65):
        K = 4 * s
        assert log(comb(s + K - 1, K)) <= s * log(5 * e)
        for D in (1, 16, 81, 4096):
            assert comb(D + K - 1, K) * K**K >= D**K

    # In the two-sector example the leading amplitudes cancel.
    for j in (1, 2):
        for t in (2, 12, 52):
            eps = 2.0 ** (-t)
            v = [1 - 1, eps * (j == 1), eps * (j == 2)]
            assert sqrt(sum(x * x for x in v)) == eps
            assert v[j] / eps == 1
    rng = Random(297)
    for B in (2, 3, 4):
        # Complex coefficients in the matching sectors. A unit
        # contribution in a mismatched sector is discarded.
        z = [complex(rng.random(), rng.random())
             for _ in product(range(B), repeat=4)]
        total = sqrt(1 + sum(abs(x)**2 for x in z))
        assert abs(sum(z)) <= sum(map(abs, z)) <= B**2 * total
        assert isclose(sum([1 / B**4] * len(z)), 1)
        assert (B**4 > 40 * e) == (B == 4)

    for B, sq, amp in [(2, .106183, .325857),
                       (4, .424732, .651714)]:
        P = 4096
        M, X = P * B, P * B**2
        K = 4 * P * M**2
        value = 10 * e * K / P**4
        d = min(1, sqrt(value))
        assert round(value, 6) == sq and round(d, 6) == amp
        assert isclose(value, 40 * e * B**2 / P)
        assert M == B * 2**12 and X == M * B
        print("P, B, M, X, K, bound", P, B, M, X, K, d)
        if B == 2:
            assert (M, X, K) == (8192, 16384, 2**40)
        else:
            assert (M, X, P) == (16384, 65536, B**6)
            a = 2 * log(M)
            assert isclose(a, 14 * log(B))
            assert round(a, 6) == 19.408121
            assert round(a - .5, 6) == 18.908121
            assert round(sqrt(2 - 2 * d), 6) == .834609
            print("Adjacent predictions, distance", a, a - .5,
                  sqrt(2 - 2 * d))


if __name__ == '__main__':
    tree()
    balanced()
    phase()
    exercises29()
    rings()
    phase_and_ring_checks()
    cap_tests()
    print('All finite Chapter 29 checks passed.')
