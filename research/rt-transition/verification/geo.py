# Sec 2.3: check side-angle claim and the chart, looking for (x, theta) the text does not cover
import numpy as np, cmath, math
bad={}
def circ_ok(x,th):
    R=1/x; b=math.pi/2-th
    disc=R*R*math.cos(b)**2-R
    return disc
# regions of the discriminant
for x in (.2,.5,.8):
    th=np.linspace(1e-3,math.pi/2-1e-3,9)
    print(x,[('+' if circ_ok(x,t)>0 else '-') for t in th],'zero at sin^2 th = x ->',math.asin(math.sqrt(x)))
# verify chart: d log((z-p+)/(z-p-)) along side A must be prop to du/a(u) with constant direction
def chart(x,th):
    R=1/x;b=math.pi/2-th
    s=cmath.sqrt(R*R*math.cos(b)**2-R)
    pp=cmath.exp(-1j*b)*(R*math.cos(b)+s); pm=cmath.exp(-1j*b)*(R*math.cos(b)-s)
    W=lambda z:1/(z-pp)-1/(z-pm)
    u=np.linspace(-.95,.95,41); 
    k=cmath.exp(1j*th)*math.sqrt(R/(R-1)); w=k*(1+u)/(1-u); z=w/(1+w); dz=k*2/(1-u)**2/(1+w)**2
    A=W(z)*dz*(math.sqrt(1-x)*(1+u*u)+math.cos(th)*(1-u*u))
    k=cmath.exp(1j*b)/math.sqrt(R); w=k*(1+u)/(1-u); z=(w*R+1)/(1+w); dz=k*2/(1-u)**2*(R-1)/(1+w)**2
    B=W(z)*dz*(math.sqrt(x)*(1+u*u)+math.sin(th)*(1-u*u))
    return A,B
for x in (.2,.5,.8):
    for th in (.1,.4,.7853,1.0,1.3,1.5):
        A,B=chart(x,th)
        print(x,th,'A const err %.1e'%(np.ptp(abs(A))/abs(A).mean()),'B %.1e'%(np.ptp(abs(B))/abs(B).mean()),'ratio B/A',np.round((B.mean()/A.mean()),6))
