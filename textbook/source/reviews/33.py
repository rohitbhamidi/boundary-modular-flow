"""Finite checks for Chapter 33. All calculations here use only the standard library."""
from math import (acos, asin, asinh, atan, cos, cosh, exp, fsum, isclose,
                  log, pi, sin, sinh, sqrt, tan, tanh)

def near(x, y, tol=1e-10):
    assert isclose(x, y, abs_tol=tol, rel_tol=tol), (x,y)

near(log(2**2 / (2*sqrt(2)**2)),0)
assert (417-3,417+3)==(414,420)
assert (3*2*5*2,15*2,3*5*2)==(60,30,30)
q=1/3
near(2*q/(1-q)**2,3/2)
near(1+2*q/(1-q)**2 * 2**2,7)
near(2*log(2/sqrt(2)),log(2))
for alpha in (pi/4-.001, pi/4-.0099, pi/4-1e-8):
    excess=log((1+cos(2*alpha))/(1-cos(2*alpha)))
    near(excess,2*log(1/tan(alpha)))
    assert .69<sin(alpha)<.71
    if alpha==pi/4-.001:
        assert round(excess,3)==.004
assert .35**2>.11>.31**2 and 100*.04**2>.11
assert .04/.65<tan(pi/12) and .04**2+cos(pi/12)**2<1
assert .69<sin(pi/4-.01)<sin(pi/4)<.71
assert .65/(2*sqrt(1-.65**2))>.42>.01
assert asinh(.02)<.02 and tanh(.8)<1/sqrt(2)
assert 2*.02/cos(.01)**2<.041 and 3*.041<1/8
assert tanh(.4)>1/3 and .8/cosh(.8)>pi/6
for i in range(101):
    s=i/100
    for c in (.2, .99, .9999):
        near(1-c*c*s-(1-c*s)**2,c*s*(2-c*(1+s)))
        assert (1-c*s)/sqrt(1-c*c*s) <= 1+1e-14
assert .2*.12/(cosh(.3)**2*sqrt(1+.12**2))>.021
assert -2*asinh(.02)-.12*.02/2>-.0412>log(.5)
for i in range(1,101):
    ang=pi*i/101
    near(sin(ang/2)**2+cos(ang/2)**2,1)
    a,b=1+i/10,2+i/7
    h=cosh(a)*cosh(b)-sinh(a)*sinh(b)*cos(ang)
    near(2*exp(-a-b)*h,sin(ang/2)**2*(1+exp(-2*(a+b)))+
         cos(ang/2)**2*(exp(-2*a)+exp(-2*b)))
near((.5+2)/2,5/4)
near((.5*4+2)/2,2)
assert 81/17**2.5<1
for i in range(1,20):
    for j in range(1,20):
        x,y=-i/10,j/10
        a,b=(-x)**3,(y/(1+y))**3
        ax,by=-3*x*x,3*y*y/(1+y)**4
        K=y-x-a*b/100
        W=K*(-ax*by/100)-(-1-ax*b/100)*(1-a*by/100)
        near(W-1,(-ax)*by*(-2*x+2*y-y*y)/300)
        assert K>0 and W>=1-1e-14
        if y>1: assert -a*6*y*(1-y)/(1+y)**5>0
near(.1-.4/2,-.1)
# The full survey is separate. Check both constant-mass transfers,
# the proper velocities just before the shell, and the sign totals.
assert 50000+4228+311 == 54539 and 50000+8761+1946 == 60707
assert 4*25000*4*6*4 == 9600000
for m in (0,1):
    for p,a in ((1.8,.3),(2.3,-.5),(4.,0.)):
        d=p+a
        x=.5*log((d+1)/(d-1)) if m else 1/d
        near(1/sqrt(d*d-m),sinh(x) if m else x)
        def position(s):
            c,u=1/cosh(s),tanh(s)
            d=p+a*u
            R=sqrt(d*d-m*u*u)
            if m:
                return R/c,.5*log((d+u)/(d-u)),log((d+1)/(R+c))
            return R/c,u/d,(1-c)/d
        for s in (.1,.6,1.2,2.):
            c,u=1/cosh(s),tanh(s)
            d=p+a*u
            R=sqrt(d*d-m*u*u)
            r,x,w=position(s)
            dr=c*(a*d-m*u)/R+R*u/c
            W=u*c/d-(1-c)*a*c*c/d**2
            if m:
                W=a*c*c/(d+1)-(c*c*(a*d-u)/R-u*c)/(R+c)
            h=1e-5
            rates=zip(position(s+h),position(s-h),(dr,p/r**2,W))
            for hi,lo,v in rates:
                near((hi-lo)/(2*h),v,1e-8)
            near(2*dr*W-(r*r-m)*W*W+p*p/(r*r),1)
            jump=1-2*m
            out=dr-jump*W/2
            near(2*out*W-(r*r-m-jump)*W*W+p*p/(r*r),1)
            U,B=(sinh(w),cosh(w)-1) if m else (w,0)
            C=p*U-B
            z=u/(1+c)
            near((2-C)*z*z-2*a*U*z-C,0)
a,R=.3,100
def geometry(r):
    y=r*r/(r*r+R*R)
    h=a+(1-a)*y*y*(3-2*y)
    H=a*a+a*(1-a)*y*(2-y)
    return y,h,H
def g(r):
    _,h,H=geometry(r)
    return h/sqrt(r*r+H)
near((3/8)**2*(-9+22*3/8-12*(3/8)**2),-351/1024)
assert a-(1-a)*351/1024>1/20>12/R**2
assert 3*(1-a)*(36/R**2)**2<a/1e4
near(3*(1-a)*(36/R**2)**2,.000027216)
near(a-(1-a)*351/1024,615/10240)
assert round(2/3-log(2),5)==-.02648
assert 2*atan(1/19)>.1 and asin(1/18)<1/9
assert 2.0002*atan(.9)+asin(1/18)/3<pi/2
assert (1+2*a*(1-a)/R**2)/a**2>1
for i in range(-200,201):
    r=10**(i/35)
    y,h,H=geometry(r)
    dy=2*y*(1-y)/r
    dh=6*(1-a)*y*(1-y)*dy
    dH=2*a*(1-a)*(1-y)*dy
    near(H-r*dH/2,a*h)
    near(3*(1-a)*dy**2/h,dh/(r*h))
    assert 0<g(r)<=1+1e-14
    assert h*(1+dH/(2*r))-r*dh-H*dh/r>0

def integral(fn,t,n):
    # composite Simpson on the fixed angular and radial ranges
    return t/(3*n)*fsum(fn(t*i/n)*(1 if i in (0,n) else 4 if i%2 else 2)
                        for i in range(n+1))
def quarter(n):
    lo,hi=0,1/3
    for _ in range(38):
        b=(lo+hi)/2
        if 2*integral(lambda x:g(b/cos(x)),pi/2,n)>pi/2:
            lo=b
        else:
            hi=b
    diff=2*integral(g,b,n)-2*b*integral(lambda x:g(b/cos(x))/(1+sin(x)),pi/2,n)
    return b,diff-log(2)
old=quarter(4096)
b,P=quarter(8192)
near(b,old[0],1e-8)
near(P,old[1],1e-8)
assert round(b,7)==.3000063 and round(P,4)==-.4852
assert P<2/3-log(2)<0 and round(2/3-log(2),4)==-.0265
print('quarter radius and excess',b,P,'change',b-old[0],P-old[1])
