"""Chapter 31. Distances in unit curvature radius, entropies in nats."""
from fractions import Fraction as Q
from itertools import combinations
from math import (acos, acosh, asin, asinh, atan, cos, cosh, exp, fsum, isclose, log,
                  pi, sin, sinh, sqrt, tan, tanh)
from random import Random

rng = Random(31)
def check(a,b,tol=2e-10):
    assert isclose(a,b,rel_tol=tol,abs_tol=tol),(a,b)

# The 85-site pulse and the spectral check are separate measurements.
print('period in microseconds',1e6/(500e3))
check(1e6/(500e3),2)
print('multipliers for 2 percent relative error',1-.02,1+.02)

def hinge(a,b,x):
    r = sin(x/2)**2
    return acosh(r*cosh(a+b)+(1-r)*cosh(a-b))

# Equal legs at a right angle, then different cutoff rates.
for a in (log(2),1,2,5,10,20):
    d = hinge(a,a,pi/2)
    print('radius, opposite distance, finite ratio',a,d,exp(d/2-a))
    if a < 20:
        assert exp(d/2-a)>1/sqrt(2)
check(hinge(log(2),log(2),pi/2),acosh(25/16))
for j in range(500):
    a,b,x = rng.uniform(.1,5),rng.uniform(.1,5),rng.uniform(.01,pi-.01)
    d,r = hinge(a,b,x),sin(x/2)**2
    check((cosh(d)-cosh(a-b))/(2*sinh(a)*sinh(b)),r)
    check(2*(cosh(d)-cosh(a+b+log(r))),(1-r)*(2*cosh(a-b)-(1+r)*exp(-a-b)/r))
    assert d>a+b+log(r)
    check(hinge(23,49,x)-72,log(r))
    assert hinge(a,b,x)<a+b

# Saturation identities for ideal lengths, matter convention, and CMI.
for j in range(500):
    x = rng.uniform(.01,pi-.01)
    a,b,c,d = [rng.uniform(-5,5) for _ in range(4)]
    s,t = sin(x/2),cos(x/2)
    D12,D23,D34,D41 = s*exp((a+b)/2),t*exp((b+c)/2),s*exp((c+d)/2),t*exp((d+a)/2)
    D13,D24 = exp((a+c)/2),exp((b+d)/2)
    check(D12*D34+D23*D41,D13*D24)
    check(log(D12*D23/(D34*D41)),b-d)
    check(D12*D34/(D13*D24),s*s)
    ch = rng.uniform(.001,1000)
    check(ch/3*log(D13*D24/(D23*D41)),ch/3*log(1+D12*D34/(D23*D41)))
    G = 1.5/ch
    check(3/ch/(4*G),.5)
check(-1+8*pi*.25/(8*pi),-.75)
print('four equal arcs, c=6, conditional information',2*log(2))

# Four corners. Each pair of sectors at an endpoint is supplementary.
def cell_bounds(t):
    return (sqrt(product(sin(x/2) for x in t)),
            sqrt(product(cos(x/2) for x in t)))

def product(z):
    v = 1
    for x in z:
        v *= x
    return v

angles = [pi/3,pi/2,pi/3,pi/2]
s,t=cell_bounds(angles)
print('alternating angles, bounds, sum',s,t,s+t)
check(s,sqrt(2)/4)
check(t,sqrt(6)/4)
for j in range(500):
    angles = [pi*rng.random() for _ in range(4)]
    s,t = cell_bounds(angles)
    assert s+t<=1+1e-12
    d = hinge(24,38,min(angles))
    assert exp((d-62)/2) <= sin(min(angles)/2)+1e-12

# The angle and renormalized length of a rotationally invariant chord.
def simpson(f,a,b,n=2048):
    h = (b-a)/n
    return h/3*(f(a)+f(b)+fsum((4 if k%2 else 2)*f(a+h*k) for k in range(1,n)))

def inverse(a,u):
    lo,hi = asinh(u),asinh(u/a)
    for _ in range(60):
        r = (lo+hi)/2
        if (1-a)*r+a*sinh(r)<u:
            lo = r
        else:
            hi = r
    return (lo+hi)/2

def polar(a,p):
    def weight(t):
        if t==pi/2:
            return 0
        return 1/(1-a+a*cosh(inverse(a,p/cos(t))))
    return (2*simpson(weight,0,pi/2),
            -2*inverse(a,p)+2*p*simpson(lambda t:weight(t)/(1+sin(t)),0,pi/2))

for a in (1,.5,.1):
    last = pi
    for p in (.5,1,3):
        theta,length = polar(a,p)
        assert 0<theta<last
        last = theta
        assert length<=2*log(sin(theta/2))+1e-9
        if a==1:
            check(theta,2*atan(1/p))
            check(length,-log(1+p*p))
        print('smooth a,p, angle, ideal length',a,p,theta,length)

# Cone reconstruction and free endpoint decorations.
def short(z,g):
    return min(abs(z),g-abs(z))

def cone(A,B):
    g = 4*(A+B)
    marks = [0,2*A,2*(A+B),4*A+2*B]
    return [[sin(short(i-j,g)/2) for j in marks] for i in marks]

def xy(D):
    den = D[0][2]*D[1][3]
    return D[0][1]*D[2][3]/den,D[0][3]*D[1][2]/den

# One equality does not identify the plane. The cone still has a deficit.
near_marks = [j*pi/12 for j in range(4)]
near_angle = 4*pi/3
near = [[sin(short(i-j,near_angle)/2) for j in near_marks] for i in near_marks]
for i,j in combinations(range(4),2):
    gap = near_marks[j]-near_marks[i]
    assert 0 < gap < near_angle/2 < pi
    check(near[i][j],sin(short(gap,2*pi)/2))
check(sum(xy(near)),1)

for A,B in [(pi/6,pi/6),(pi/8,pi/8),(pi/6,pi/12)]:
    x,y = xy(cone(A,B))
    print('cone angle over pi, x, y',4*(A+B)/pi,x,y)
    assert x+y<1<sqrt(x)+sqrt(y)
check(xy(cone(pi/6,pi/6))[0],1/3)
for j in range(250):
    g = rng.uniform(.1,2*pi-.1)
    marks = sorted(rng.random()*g for _ in range(4))
    D = [[sin(short(i-jj,g)/2) for jj in marks] for i in marks]
    x,y = xy(D)
    assert x+y<=1+1e-10 and sqrt(x)+sqrt(y)>1
    A = acos((1+y-x)/(2*sqrt(y)))
    B = acos((1+x-y)/(2*sqrt(x)))
    E = cone(A,B)
    X,Y = xy(E)
    check(x,X)
    check(y,Y)
    w = [rng.uniform(-4,4) for _ in marks]
    def diff(i,k):
        return w[i]+w[k]+log(D[i][k]/E[i][k])
    f = (diff(0,1)+diff(0,2)-diff(1,2))/2
    z = [f]+[diff(0,i)-f for i in range(1,4)]
    for i,k in combinations(range(4),2):
        check(diff(i,k),z[i]+z[k])

# Ordered vacuum test, including asymmetric chiral lists.
def affine(u,v):
    return [[0]+[1]*len(u)]+[[1]+[(x-a)*(y-b) for x,y in zip(u,v)] for a,b in zip(u,v)]

def discriminants(M):
    for i,j,k,l in combinations(range(len(M)),4):
        a = M[i][k]*M[j][l]
        b = M[i][j]*M[k][l]
        d = M[i][l]*M[j][k]
        yield a-b-d,(a-b-d)**2-4*b*d

def recover(M):
    f = sqrt(M[1][2]/(M[0][1]*M[0][2]))
    factors = [f]+[1/(f*m) for m in M[0][1:]]
    C = [[a*b*m for b,m in zip(factors,row)] for a,row in zip(factors,M)]
    s,t = C[1][3:],C[2][3:]
    r = [1+i-j for i,j in zip(s,t)]
    H = [[C[i+3][j+3]-a-b+c*d/2 for j,(b,d) in enumerate(zip(s,r))]
         for i,(a,c) in enumerate(zip(s,r))]
    k = max(range(len(H)),key=lambda i:H[i][i])
    h = [v/sqrt(H[k][k]) for v in H[k]] if H[k][k]>1e-10 else [0]*len(H)
    def roots(sign):
        return [0,1]+[(i+sign*sqrt(2)*j)/2 for i,j in zip(r,h)]
    U,V = roots(1),roots(-1)
    assert sorted(U)==U and sorted(V)==V
    F = affine(U,V)
    for i,j in combinations(range(len(C)),2):
        check(F[i][j],C[i][j],1e-8)
    return U,V

for k in range(50):
    def angles():
        theta = sorted(rng.uniform(0,2*pi) for i in range(8))
        return [[2*sin((a-b)/2) for a in theta] for b in theta]
    U,V = angles(),angles()
    if k%2==0:
        V = U
    z = [rng.uniform(.01,3) for i in range(8)]
    M = [[a*b*u*v for b,u,v in zip(z,i,j)] for a,i,j in zip(z,U,V)]
    for i,j,l,r in combinations(range(8),4):
        a,b = U[i][j]*U[l][r],U[i][r]*U[j][l]
        p,q = V[i][j]*V[l][r],V[i][r]*V[j][l]
        check((a+b)*(p+q)-(sqrt(a*p)+sqrt(b*q))**2,(sqrt(a*q)-sqrt(b*p))**2)
    recover(M)

def det(M):
    if not M:
        return 1
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in M[1:]]) for j,x in enumerate(M[0]) if x)

M = affine([0,1,3],[0,1,2])
print('first unequal quartet, determinant, roots',M,det(M),recover(M))
assert det(M)==1
badorder = affine([0,1,3,2],[0,1,3,2])
assert det(badorder)==0 and any(a<0 for a,d in discriminants(badorder))
u,v = [0,1,3,Q(363,103),11],[0,1,2,Q(220,103),10]
M = affine(u,v)
assert M[3][5]==64 and det(M)==0
M[3][5] = M[5][3] = 63

def minor(i,j):
    return det([row[:j]+row[j+1:] for k,row in enumerate(M) if k!=i])

assert det(M)==-Q(20449,10609)
assert all(minor(i,i)==0 for i in range(6))
assert minor(5,4)==Q(143,103)
assert min(a for a,d in discriminants(M))>0
assert min(d for a,d in discriminants(M))==Q(2944656,112550881)
print('full and mixed determinants',det(M),minor(5,4))
for labels,(a,d) in zip(combinations('123456',4),discriminants(M)):
    print(''.join(labels),a,d)

# Three by three elimination avoids evaluating six large determinants by hand.
Ainv=[[Q(1,2)-(i==j) for j in range(3)] for i in range(3)]
X=[row[3:] for row in M[:3]]
d=[x-y for x,y in zip(u[2:],v[2:])]
T=[[1,1,-1],[1,1,1],[-1,1,1]]
H=[[d[i]*d[j]*Q(T[i][j],2) for j in range(3)] for i in range(3)]
J=[[Q(T[i][j]-(i==j)) for j in range(3)] for i in range(3)]
def mm(A,B):
    return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
K=mm(Ainv,X)
half_sums = [sum(col)/2 for col in zip(*X)]
assert half_sums == [Q(9,2),Q(120889,21218),Q(201,2)]
for j,(values,den) in enumerate([((7,-3,5),2),((99671,-38831,60049),21218),
                                ((199,-19,21),2)]):
    for i in range(3):
        assert half_sums[j]-X[i][j] == K[i][j] == Q(values[i],den)
assert [row[1]/d[1] for row in K] == [Q(697,206),Q(-29,22),Q(53,26)]
Z=mm(list(map(list,zip(*X))),K)
for i in range(3):
    for j in range(3):
        assert H[i][j]==M[i+3][j+3]-Z[i][j]
        assert mm(T,J)[i][j]==2*(i==j)
assert det(T)==-4
assert Q(det(T),4)*d[1]**2==det(M)
for row in K:
    x,y,z=[a/b for a,b in zip(row,d)]
    print('scaled row of first block',x,y,z)
    assert 2*(x*y-x*z+y*z)==Q(1,2)

# Printed numbers and finite checks accompanying the Chapter 31 text.
# Exercise and table comparisons use exact values or stated rounding.
def printed(x, s):
    places = len(s.split(".")[1])
    assert f"{x:.{places}f}" == s, (x, s)

check(1-.02, .98)
check(1+.02, 1.02)
printed(exp(hinge(log(2), log(2), pi/2)/2-log(2)), "0.8311")
printed(sin(pi/4), "0.7071")
printed(2*log(2), "1.3863")
printed(sum(cell_bounds([pi/3,pi/2,pi/3,pi/2])), "0.9659")
for a, first, second in [(1, "1.5708","-0.6931"), (.5, "1.8640","-0.5974"),
                         (.1, "2.4036","-0.3659")]:
    t, ell = polar(a,1)
    printed(t,first)
    printed(ell,second)
    assert 0 < t < pi
check(1/sqrt(2),tanh(asinh(1)))
check(sin(pi/6),.5)
check(sin(pi/3),sqrt(3)/2)
check(1/sqrt(3)+1/sqrt(3),2/sqrt(3))
assert 2/sqrt(3)>1 and 2*sqrt(.25)==1

# Compare the half-plane and polar distance formulas via the disk.
for _ in range(100):
    a,b,phi = rng.uniform(.05,3),rng.uniform(.05,3),rng.uniform(.05,3)
    zeta = tanh(a/2),tanh(b/2)*complex(cos(phi),sin(phi))
    z,w = [1j*(1-r)/(1+r) for r in zeta]
    d0 = 1+abs(z-w)**2/(2*z.imag*w.imag)
    check(d0,cosh(hinge(a,b,phi)))
    alpha = rng.uniform(.01,1)
    f = (1-alpha)*a+alpha*sinh(a)
    fp = 1-alpha+alpha*cosh(a)
    fpp = alpha*sinh(a)
    curvature = -fpp/f
    assert -1 <= curvature <= 0
    check(fpp*sinh(a)-f*sinh(a),-(1+curvature)*f*sinh(a))
    assert fp*sinh(a)-f*cosh(a) <= 1e-12
    check(exp(-a)*f,(1-alpha)*a*exp(-a)+alpha*(1-exp(-2*a))/2)
    check(exp(-a)*(fp-f),(1-alpha)*(1-a)*exp(-a)+alpha*exp(-2*a))
    check((1-sin(phi/2))/cos(phi/2)**2,1/(1+sin(phi/2)))
    check(1-tanh(a/2),2/(exp(a)+1))
    assert 1-tanh(a/2)**2 <= 4*exp(-a)
    check(simpson(lambda x: 1/cosh(x/2)**2,0,a,200),2*tanh(a/2))
    check(hinge(24,34,phi)-58,2*log(sin(phi/2)))
    # Paired-arc ratios at the model endpoint and strict metric triangles.
    check(sin(phi/2)**2+sin((pi-phi)/2)**2,1)
    g = rng.uniform(.5,6.1)
    marks3 = sorted(rng.uniform(0,g) for _ in range(3))
    sides = [sin(short(i-j,g)/2) for i,j in combinations(marks3,2)]
    assert 2*max(sides)<sum(sides)

# Affine-to-cylinder conversion, endpoint derivatives and strict quartet sign.
for _ in range(100):
    w1,w2=sorted(rng.uniform(-20,20) for _ in range(2))
    a,b=pi+2*atan(w1),pi+2*atan(w2)
    check(sin((b-a)/2),(w2-w1)/sqrt((1+w1*w1)*(1+w2*w2)))
    check(sin(a/2),1/sqrt(1+w1*w1))
    p,q=exp(rng.uniform(-4,4)),exp(rng.uniform(-4,4))
    check(((p+q)/2)**2-((p-q)/2)**2,p*q)
    check(exp(-.5*log(p*q)),(p*q)**(-.5))
check(6-(sqrt(2)+1)**2,(sqrt(2)-1)**2)
assert Q(5**2-4*6,2)==Q(1,2)
check((5+sqrt(2)*sqrt(.5))/2,3)
check((5-sqrt(2)*sqrt(.5))/2,2)

# Check every scaled integer in the six-mark test rather than using rounded
# square roots to decide the signs.
m=103**2
assert m==10609
assert [m*M[i][4] for i in (1,2,3,5)] == [79860,30420,756,623700]
assert [M[1][5], M[2][5]] == [110,90]
numerators=[
    (3,1),(38831,216943441),(19,1),(15450,46212804),(41,169),
    (463430,15532636900),(8446,7171684),(25,121),(300690,14522660100),(43911,42107121),
    (22044,2944656),(257,10609),(3217500,2004206490000),
    (1205820,209196464400),(601020,21732656400)]
for idx,((p,q),labels) in enumerate(zip(discriminants(M),combinations(range(1,7),4))):
    e=m if 5 in labels else 1
    assert (e*p,e*e*q)==numerators[idx]
assert [M[1][3]*M[2][4]*m,M[1][2]*M[3][4]*m,M[1][4]*M[2][3]*m]==[182520,756,159720]
assert 22044**2-4*756*159720==2944656
assert d==[1,Q(143,103),1]
for row, (a,b,c,n) in zip(K,[(4879,143479,138703,412),(87,627,551,44),(265,1365,1113,52)]):
    x,y,z=[value/scale for value,scale in zip(row,d)]
    assert [x*y,x*z,y*z]==[Q(a,n),Q(b,n),Q(c,n)]
    assert Q(a-b+c,n)==Q(1,4)

# Paired basis of the four-component columns. Test an orientation reversal too.
J2=((0,1),(-1,0))
for U,V in [((1,0),(0,1)),((0,1),(1,0)),((1,2),(2,-1))]:
    detuv=U[0]*V[1]-U[1]*V[0]
    assert sum(U[a]*J2[a][b]*V[b] for a in range(2) for b in range(2))==detuv
    left=[2*x*y for x in U for y in V]
    right=[3*x*y for x in V for y in U]
    pairing=sum(left[2*a+b]*J2[a][c]*J2[b][d0]*right[2*c+d0]
                for a in range(2) for b in range(2) for c in range(2) for d0 in range(2))
    assert pairing==-6*detuv**2
    if abs(detuv)==1:
        assert detuv**2==1

# Worked exercises.
printed(hinge(1,1,pi/2),"1.5134")
printed(exp(hinge(1,1,pi/2)/2-1),"0.7840")
check(sin(pi/6)**2, .25)
printed(2*log(4/3),"0.5754")
s3,q3=cell_bounds([pi/3,pi/2,pi/3,2*pi/3])
printed(s3,"0.3913")
printed(q3,"0.5149")
printed(s3+q3,"0.9062")
E=cone(pi/6,pi/6)
shift=exp(2*log(2)/2)
D=[[E[i][j]*shift**((i==0)+(j==0)) for j in range(4)] for i in range(4)]
check(D[0][1],1)
check(D[0][3],1)
check(D[0][2],sqrt(3))
for ratio in xy(D):
    check(ratio,1/3)
assert D[0][2]>D[0][1]+D[1][2]
check(sqrt(badorder[0][3]*badorder[1][4]),2)
check(sqrt(badorder[0][1]*badorder[3][4])+sqrt(badorder[0][4]*badorder[1][3]),4)
print("Numerical and exact arithmetic checks passed.")
