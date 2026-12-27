"""Independent finite-scale checks of Chapter 9D: operator ideals and tensor tables."""
from math import exp, fsum, sqrt, log, pi, sin
from cmath import exp as ce
from random import Random

count=0


def check(x,y,note,tol=1e-9):
    global count
    if not abs(x-y)<tol:
        raise AssertionError((note,x,y))
    count+=1


rng=Random(903)
for n in [2,3,5,12]:
    root=[[ce(2j*pi*i*j/n)/sqrt(n) for j in range(n)] for i in range(n)]
    s=sorted([rng.random() for _ in range(n)],reverse=True)
    def entry(i,j,rank):
        return sum(root[i][k]*root[j][k].conjugate()*s[k] for k in range(rank))
    check(sum(entry(i,i,n) for i in range(n)),sum(s),'trace')
    for rank in range(n):
        z=[[entry(i,j,n)-entry(i,j,rank) for j in range(n)] for i in range(n)]
        check(sum(abs(x)**2 for row in z for x in row),sum(x*x for x in s[rank:]),'HS tail')
        check(sum(abs(sum(row[j]*root[j][rank] for j in range(n)))**2 for row in z),
              s[rank]**2,'rank approximation')
        check(sum(s[rank:])<=sqrt(n-rank)*sqrt(sum(x*x for x in s[rank:])),True,'rank trace')


for p in [1,2,4]:
    norm=fsum(2**(-j*p) for j in range(1,120))**(1/p)
    tail=fsum(2**(-j*p) for j in range(11,120))**(1/p)
    check(norm,(2**p-1)**(-1/p),'Schatten')
    check(tail/norm,2**(-10),'relative tail')
t=pi**2/6-fsum(j**-2 for j in range(1,101))
check(1/101<t<1/100,True,'best rank squared error')
# Calibration, threshold projections and finite tests.
for n in (1,2,10,30):
    entries=[2.**-j for j in range(1,70)]
    check(entries[n],2.**(-n-1),'worst truncation error',1.e-14)
    for z in (.1,.5,.9):
        x=[z**j for j in range(len(entries))]
        error=sum(abs(a*b)**2 for a,b in zip(entries[n:],x[n:]))
        check(error<=entries[n]**2*sum(a*a for a in x), True,'unit ball bound')
check(round(1/1024,6),.000977,'fractional error')
check(sum(2.**(-j) for j in range(1,80)),1,'trace class')
check(round(1/sqrt(101),5),.09950,'integral lower bound')
check(round(sqrt(1/100),5),.10000,'integral upper bound')
partial=fsum(1/(j*j) for j in range(101,50001))
check(partial<=t<=partial+1/50000,True,'finite tail bracket')


def ip(x,y):
    return sum(a.conjugate()*b for a,b in zip(x,y))


def adj(A):
    return [[q.conjugate() for q in col] for col in zip(*A)]


def mat(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]


def mv(A,x):
    return [sum(a*b for a,b in zip(row,x)) for row in A]


def hs2(A):
    return sum(abs(q)**2 for row in A for q in row)


def fourth(A):
    return hs2(mat(adj(A),A))**.25


def trace(A):
    return sum(A[j][j] for j in range(len(A)))


def outer(x,y):
    return [[a*b.conjugate() for b in y] for a in x]


def random_table(m,n):
    return [[complex(rng.random(),rng.random()) for j in range(n)] for i in range(m)]


D=[[.5,0],[0,.25]]
T=[[0,0],[1,0]]
P=[[1,0],[0,0]]
readings=0.
for sign in (-1,1):
    x=(1/sqrt(2),sign/sqrt(2))
    value=ip(x,mv(D,x))
    check(value,3/8,'rotated reading')
    readings+=abs(value)**2
    check(ip(x,mv(T,x)),sign/2,'opposite readings')
check(readings,9/32,'rotated squared readings')
check(hs2(D),10/32,'full squared readings')
check(hs2(mat(mat(P,T),P)),0,'compressed table')
check(trace(T),0,'trace of missed direction')
check(trace(mat(adj(T),T)),1,'polar test')
for p in [1,2,4]:
    check(sum(q**p for q in [1,0])**(1/p),1,'rank one norm')
A=[[1,0],[0,2]]
B=[[2,0],[0,1]]
check(fourth(A),17**.25,'fourth norm')
check(fourth(B),17**.25,'other fourth norm')
check(round(sqrt(hs2(mat(A,B))),3),2.828,'product second norm')
check(round(fourth(A)*fourth(B),3),4.123,'product upper bound')
check(sqrt(hs2(mat(A,A))),sqrt(17),'aligned product')
check(trace(mat(mat(A,B),mat(A,B))),8,'four factors')
check((fourth(A)*fourth(B))**2,17,'four factor bound')
for m,n in [(1,2),(2,2),(2,3),(3,5),(7,4)]:
    for _ in range(12):
        A=random_table(m,n)
        B=random_table(n,m)
        AB=mat(A,B)
        check(trace(AB),trace(mat(B,A)),'cyclic trace')
        check(trace(mat(adj(A),A)),hs2(A),'square norm')
        check(trace(mat(mat(adj(A),A),mat(B,adj(B)))),hs2(AB),'fourth product')
        check(sqrt(hs2(AB))<=fourth(A)*fourth(B)+1e-10,True,'fourth inequality')
        check(abs(trace(AB))**2<=hs2(A)*hs2(B)+1e-10,True,'entry bound')
        Y=random_table(m,n)
        check(fourth([[a+b for a,b in zip(c,d)] for c,d in zip(A,Y)])
              <=fourth(A)+fourth(Y)+1e-10,True,'fourth triangle')
        # A right operation acts by a transpose in the coefficient table.
        u=random_table(1,m)[0]
        v=random_table(1,n)[0]
        S=random_table(m,m)
        R=random_table(n,n)
        M=outer(u,[q.conjugate() for q in v])
        W=mat(mat(S,M),list(zip(*R)))
        for i,a in enumerate(mv(S,u)):
            for j,b in enumerate(mv(R,v)):
                check(W[i][j],a*b,'two local operations')

v=[1/sqrt(2),1j/sqrt(2)]
M=[v,[0,0]]
nu=mat(adj(M),M)
rho_bar=[[a.conjugate() for a in row] for row in nu]
check(nu[0][1],.5j,'input copy')
check(rho_bar[0][1],-.5j,'physical right entry')
check(ip(v,mv(rho_bar,v)),1,'right detector')
check(ip(v,mv(nu,v)),0,'wrong conjugation')
for N,target,err,places in [(4,1.3125,.020833,6),(40,1.333125,.00020833,8)]:
    # Average the linear row at the bin endpoints.
    table=[[(i/N+(i+1)/N)/N for j in range(N)] for i in range(N)]
    value=hs2(table)
    check(value,target,'piecewise constant detector')
    check(round(4/3-value,places),err,'missing squared weight')
    if N==4:
        check(sum((N*N*row[0])**2 for row in table),84,'bin numerators')
    # The omitted part in each output bin is linear about its midpoint.
    loss=fsum(8*((i+.5)/N-i/N)**3/3 for i in range(N))
    check(loss+value,4/3,'orthogonal error integral')
print(f'PASS: {count} scalar checks.')
