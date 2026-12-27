"""Independent §§2.3 and 2.6 checks written for the release. All angles are in radians."""
from cmath import exp, sqrt
from math import asin, cos, pi, sin
from collections import Counter
import sympy as sy


def symbolic():
    # Work in rational function fields. Encode cos and sin through T = exp(i theta).
    z, u, T, r, s, x, w = sy.symbols("z u T r s x w", nonzero=True)
    I = sy.I
    R = 1 / x
    H, J = z/(1-z), (z-1)/(R-z)
    flip = (z-R)/(z-1)
    omega = T / (z*(1-x*z) + T**2*(1-z))

    def pull(f, var, point):
        return f.subs(z, point)*sy.diff(point, var)

    ha = T*(1+u)/(r*(1-u))
    za = ha/(1+ha)
    a = r*(1+u**2)+(T+1/T)*(1-u**2)/2
    jb = I*s*(1+u)/(T*(1-u))
    zb = ((1+R*jb)/(1+jb)).subs(x,s**2)
    b = s*(1+u**2)+(T-1/T)*(1-u**2)/(2*I)
    rp = 1/(1-x)
    g = rp*(z-1)/z
    gf = g.subs(z,flip)
    tests = {
        'edge A': a*pull(omega.subs(x,1-r**2),u,za)-1,
        'edge B': b*pull(omega.subs(x,s**2),u,zb)-I,
        'opposite-edge pullback': pull(omega,z,flip)+omega,
        'coefficient at infinity': sy.cancel(pull(omega,w,1/w)).subs(w,0)-T/x,
        'first exchanged origin': g/(1-g)-R*J,
        'second exchanged origin': (gf-1)/(rp-gf)-(1-x)*H,
    }
    for name, residual in tests.items():
        if sy.cancel(residual) != 0:
            raise ArithmeticError(name)
    print(f'{len(tests)} symbolic identities passed')


def numerical():
    counts, worst = Counter(), 0.
    for i in range(1,11):
        x = i/11
        R = 1/x
        for case, y in [('disjoint', x/2), ('tangent',x), ('crossing',(1+x)/2)]:
            theta = asin(y**0.5)
            beta = pi/2-theta
            T = exp(1j*theta)
            # sin²(theta)=y by construction, so the tangent case has an exact double root.
            half_gap = R*sqrt(y-x)
            pp, pm = [exp(-1j*beta)*(R*y**0.5+sign*half_gap) for sign in (1,-1)]
            for j in range(20):
                u = (2*j-19)/20
                for edge, k, start, stop, speed, target in [
                    ('A', T/(1-x)**0.5, 0, 1, (1-x)**0.5*(1+u*u)+cos(theta)*(1-u*u), 1),
                    ('B', 1j*x**0.5/T, 1, R, x**0.5*(1+u*u)+sin(theta)*(1-u*u), 1j)]:
                    h = k*(1+u)/(1-u)
                    z = (start+stop*h)/(1+h)
                    dz = (stop-start)*2*k/((1-u)**2*(1+h)**2)
                    err = abs(-R*T*dz*speed/((z-pp)*(z-pm))-target)
                    if not err < 1e-11:
                        raise ArithmeticError((case,edge,x,u,err))
                    worst = max(worst,err)
                    counts[case] += 1
    if counts != {'disjoint':400,'tangent':400,'crossing':400}:
        raise ArithmeticError(counts)
    print(f'{sum(counts.values())} edge checks passed {dict(counts)}, max error {worst:.3g}')


if __name__ == '__main__':
    symbolic()
    numerical()
