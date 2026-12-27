"""Numerical checks for Chapter 16. Run with Python 3, standard library only."""
import cmath
from fractions import Fraction as F
from math import acosh, asin, cos, exp, log, pi, sin, sqrt, tan

errors = []
def check(actual, expected):
    error = abs(actual - expected)
    assert error < 2e-12, (actual, expected, error)
    errors.append(error)


# The calibration of Chapter 13, two atoms with the authors' statistical error.
split, sigma = 0.05, 0.02
parity = lambda p: (1-p) - p
check(parity(split), .90)
check(parity(split-sigma) - parity(split), .04)
check(parity(split) - parity(split+sigma), .04)

# Two interval charts and the annulus, keeping amplitudes separate from squares.
r = 1/3
check(1/r, 3)
x = 1-r*r
check(x, 8/9)
ell = 2*acosh(1/sqrt(x))
check(ell, log((1+r)/(1-r)))
check(ell, log(2))
check(exp(-ell), .5)
check(exp(-2*ell), .25)
check(abs(exp(-2*ell))**2, 1/16)
for spin, level in ((0, 0), (2, 2), (-2, 2), (1, 3)):
    check(cmath.exp(2j*pi*spin), 1)
    rot = cmath.exp(.73j*spin)
    check(rot.conjugate()*exp(-level*ell)*rot, exp(-level*ell))

# On the annulus independently recover both velocities by a centered derivative.
from decimal import Decimal, localcontext
with localcontext() as ctx:
    ctx.prec = 60
    length = Decimal(2).ln()
    step = Decimal("1e-18")
    def heat_level_two(t):
        return (-2 * t).exp()
    delta = heat_level_two(length + step) - heat_level_two(length - step)
    check(float(delta / (2 * step)), -0.5)
    radius_plus, radius_minus = (-length-step).exp(), (-length+step).exp()
    radius_derivative = (radius_plus-radius_minus) / (2*step)
    check(float(radius_derivative) / (1j * float((-length).exp())), 1j)

# Unwrap the conjugate on a polygon along a positive turn.
ell_var = log(2)
for radius in (1, 0.75, 0.5):
    ring = [radius * cmath.exp(2j*pi*j/64) for j in range(65)]
    change = -sum(cmath.log(w/z) for z, w in zip(ring, ring[1:]))/ell_var
    check(change, -2j*pi/ell_var)
    check(2*pi/abs(change), ell_var)
    check(-log(radius)/ell_var, log(1/radius)/ell_var)

# Estimate each Fourier coefficient directly on both edges. The heat comparison
# applies only to an allowed transition to a nonnegative final energy.
for order in range(-6, 7):
    mode = 1.25 - 0.35j
    def coefficient(radius, reflected):
        values = []
        for j in range(128):
            unit = cmath.exp(2j*pi*j/128)
            if reflected:
                value = -(mode * (radius * unit.conjugate())**order).conjugate()
            else:
                value = mode * (radius * unit)**order
            values.append(value * unit**(-order))
        return sum(values)/len(values)
    for reflected in (True, False):
        outer = coefficient(1, reflected)
        inner = coefficient(.5, reflected)
        check(outer, -mode.conjugate() if reflected else mode)
        check(inner, outer * exp(-order*ell_var))
        if abs(order) == 2:
            check(inner/outer, .25 if order == 2 else 4)
        for energy in (2, 6, 9):
            if energy >= order:
                check(exp(-(energy-order)*ell_var)*inner,
                      outer*exp(-energy*ell_var))


# Move a seam between concentric circles and retain the two heat factors.
lengths = (log((1/sqrt(2))/.5),log(1/(1/sqrt(2))))
for length in lengths:
    check(length, log(2)/2)
    check(exp(-2*length), .5)
check(exp(-2*lengths[0])*exp(-2*lengths[1]), .25)

# Exact checks of the compression and the rectangle inequalities.
half, quarter = F(1,2), F(1,4)
bottom, top = F(-1), F(1)
new_top = bottom + (top-bottom)/8
check(new_top, -F(3,4))
check(new_top-bottom, quarter)
reach = half+(1-half)*quarter
check(reach, F(5,8))
assert reach < F(3,4)
check(half-quarter, quarter)
check(quarter/half, half)
for m in (F(1,20), half, F(1)):
    for M in (1,2,100):
        check(half*m-M*(m/(4*M)), m/4)
        check(M*m/(4*M)/m, quarter)
        assert m/4 > 0 and quarter < half

# Empty and inserted readings acquire the same scalar under a phase change.
for phase in (1, -1):
    empty_value = phase / 4
    inserted_value = 2 * empty_value
    check(empty_value, phase * .25)
    check(inserted_value, phase * .5)
    check(inserted_value / empty_value, 2)
# Radial collar at two positive widths and the linear correction at midpoint.
for eps, exact in ((1/4, F(16,25)), (1/8, F(64,81))):
    check(exp(-2*log(1+eps)), float(exact))
epsilon = 1/8
mid = log(1+epsilon/2) / log(1+epsilon)
approx = .5+epsilon/8
check(approx, 33/64)
check(mid, log(17/16)/log(9/8))
assert round(mid,6) == .514714 and abs(mid-approx) < .001
# Magnified radius and barrier in a round collar with total scaled width one.
for e in (1/4, 1/8, 1/32):
    for n in range(33):
        s = n/32
        radius = 1+e*s
        normal = 1/(radius*log(1+e))
        check(radius*normal*log(1+e), 1)
        check((-2-2*e*s/radius)*radius, -2-4*e*s)
        assert -2-2*e*s/radius <= -1
# Solve the two endpoint problem for a constant correction source.
for lft,rgt in ((1,0),(0,1),(.25,.75),(.4,1.3)):
    slope = (lft+rgt)/2
    for n in range(33):
        s = -lft+(lft+rgt)*n/32
        check(slope*(s+lft)-(s+lft)**2/2, (s+lft)*(rgt-s)/2)
# Positive variable width, normalized reciprocal angular derivative.
for amplitude in (0., .25, .65):
    n = 1024
    widths = [1/(1+amplitude*cos(2*pi*j/n)) for j in range(n)]
    period = 2*pi*sum(1/w for w in widths)/n
    check(period, 2*pi)
    for j in (0, 1, 199, 512, 777):
        check((2*pi/period)/widths[j],1+amplitude*cos(2*pi*j/n))

# A semicircle is parametrized by H = tan(theta/2). Evaluate the ratio in
# the moving frame and its local inverse in complex angles on a compact arc.
check(tan(pi/4),1)
check(cmath.exp(-1j*pi/2)*tan(pi/4),-1j)
check((pi/2)/(2*pi),.25)
check(exp(.25*log(16)),2)
for j in range(1,32):
    angle = pi*j/32
    ray = tan(angle/2)
    check(ray, sin(angle/2)/sin((pi-angle)/2))
    slope = .5*(1+ray*ray)
    check(-1j*ray/slope, -1j*sin(angle))
    for t in (1/256,1/64,.125):
        moved = cmath.exp(1j*t)*ray
        phi = 2*cmath.atan(moved)
        assert phi.imag > 0
        check(cmath.exp(-1j*t)*cmath.tan(phi/2), ray)
        # d/dtheta at the moving label by differentiation of the inverse.
        derivative = 2*cmath.exp(1j*t)*slope/(1+moved*moved)
        assert derivative.real > 0
    for q in (0,.2,.4):
        z = ray+1j*q
        disk = (z-1)/(z+1)
        assert abs(disk)<1
        check((1+disk)/(1-disk),z)
        check((1-abs(disk)**2)/abs(1-disk)**2,ray)
        for t in (.1,.9,pi/2):
            value = (cmath.exp(1j*t)*z).imag
            check(value,ray*sin(t)+q*cos(t))
            assert value>0
# The bounded window sends each allowed spectral value to a positive power,
# while the excluded coordinates remain zero.
for spectral in (1/16,.2,1.,3.,16.):
    for cutoff in (1.,2.,3.):
        for t in (pi/8,pi/4,pi/2):
            mask = int(abs(log(spectral)) <= cutoff)
            evol = exp(t*log(spectral)/(2*pi))*mask
            check(evol, mask*spectral**(t/(2*pi)))
            check(evol*exp(-t*log(spectral)/(2*pi)),mask)
for chord in (8/9,.25,.93):
    ratio = sqrt(1-chord)
    length_cap = log((1+ratio)/(1-ratio))
    check(length_cap,2*acosh(1/sqrt(chord)))
    check(exp(-length_cap*0),1.)
    if chord == 8/9:
        check(exp(-2*length_cap),.25)
# Finite check of the order of the two conjugations in the cap tensor.
jA = (1+2j, 2-1j)
jC = (3+1j, -1j)
ac = ((1, 0), (0, .25))
matrix_pair = sum(jA[i]*sum(ac[i][j]*jC[j] for j in range(2)) for i in range(2))
tensor_cap = [complex(ac[i][j]).conjugate() for i in range(2) for j in range(2)]
tensor_vector = [x*y for x in jA for y in jC]
check(matrix_pair,sum(u.conjugate()*v for u,v in zip(tensor_cap,tensor_vector)))


# Four real sides. Check the normalizations by two evaluations of dW.
def test_face(x, theta, u, v):
    R = 1/x
    beta = pi/2 - theta
    T = cmath.exp(1j*theta)
    center = R*cos(beta)
    root = cmath.sqrt(center**2-R)
    poles = tuple(cmath.exp(-1j*beta)*(center + sign*root) for sign in (1,-1))
    def q(z):
        return z*(1-x*z)+T*T*(1-z)
    def opposite(z):
        return (z-R)/(z-1)
    def differential(z, velocity):
        factored = -x*(z-poles[0])*(z-poles[1])
        direct = T*velocity/q(z)
        check(T*velocity/factored, direct)
        dual = opposite(z)
        check(opposite(dual), z)
        check(T*velocity*(R-1)/(z-1)**2/q(dual), -direct)
        return direct
    for pole in poles:
        assert pole.imag < 0
        check(q(pole), 0)
    pa = T/sqrt(1-x)
    pb = cmath.exp(1j*beta)*sqrt(x)
    H = pa*(1+u)/(1-u)
    J = pb*(1+v)/(1-v)
    za, zb = H/(1+H), (1+R*J)/(1+J)
    assert 0 < za.real < 1 < zb.real < R
    assert min(za.imag, zb.imag) > 0
    check(opposite(za)-R, (R-1)*H)
    check(opposite(zb)*J, -1)
    check(H/T, (1+u)/(sqrt(1-x)*(1-u)))
    check(cmath.exp(-1j*beta)*J, sqrt(x)*(1+v)/(1-v))
    du = 2*pa/((1-u)*(1+H))**2
    dv = 2*pb*(R-1)/((1-v)*(1+J))**2
    a = sqrt(1-x)*(1+u*u)+cos(theta)*(1-u*u)
    b = sqrt(x)*(1+v*v)+sin(theta)*(1-v*v)
    check(a*differential(za,du), 1)
    check(b*differential(zb,dv), 1j)
    return a,b

faces = 0
for x in (.05,.2,.36,.5,.65,.8,.95):
    contact = asin(sqrt(x))
    for theta in (.5*contact,contact,(contact+pi/2)/2):
        for u in (-.85,-.35,0,.4,.88):
            for v in (-.75,-.1,.25,.9):
                test_face(x,theta,u,v)
                faces += 1
assert faces == 420

# The square at equal real tilts and chord ratio one half.
theta = 2*pi/8
check(theta, pi/4)
check(pi/2-theta, pi/4)
check(2*cmath.exp(-1j*theta)*cos(theta), 1-1j)
check((2*cos(theta))**2-2, 0)
n = 64
dx = 2/n
width = height = energy = 0
for j in range(n):
    u = -1+(j+.5)*dx
    a,b = test_face(.5,theta,u,-u)
    check(a,sqrt(2))
    check(b,sqrt(2))
    check(a/b,1)
    check(b/a,1)
    width += dx/a
    height += dx/b
    energy += 4*2*dx*(a/b)*(1/4)**2
check(width, sqrt(2))
check(height, sqrt(2))
check(energy, 1)
check(energy, height/width)

# Test the coefficients for complex tilts, including both signs of the shift.
for x in (.05,.5,.95):
    for alpha in (pi/64,pi/4,pi/2-pi/64):
        for shift in (-2,-1,0,1,2):
            theta = alpha + 1j*shift
            for u in (-1,-.53,0,.8,1):
                for v in (-1,-.1,0,.7,1):
                    a = sqrt(1-x)*(1+u*u)+cmath.cos(theta)*(1-u*u)
                    b = sqrt(x)*(1+v*v)+cmath.sin(theta)*(1-v*v)
                    assert (a/b).real > 0 and (b/a).real > 0
                    check((a/b)*(b/a), 1)

# Section 16.2. The normalized period for four identical squares.
for z in (0j, .2+.3j, 1.9-2.6j):
    W = lambda z: z/4
    check(W(z+4)-W(z), 1)
    check(W(z+4j)-W(z), 1j)
    check(W(z.conjugate()).conjugate(), W(z))
check(16 * (1/4), 4)
check(16 * (1/4)**2, 1)
check(16 * (1/4)**2, energy)

# Complex angle at the center of one face. Check local weights, no torus fit.
q = log(2)
angle = pi/4+1j*q
check(exp(q), 2)
check(exp(-q), .5)
check(cmath.cosh(q), 5/4)
check(cmath.sinh(q), 3/4)
a = sqrt(.5) + cmath.cos(angle)
b = sqrt(.5) + cmath.sin(angle)
check(a, (9-3j)/(4*sqrt(2)))
check(b, (9+3j)/(4*sqrt(2)))
check(a/b, .8-.6j)
check(b/a, .8+.6j)

from math import factorial
# Section 16.3 boundary labels. All shifts and angular frequencies in radians.
s = .25
h = lambda t: t-s
check(h(1), .75)
check(h(.75+s)+s, 1)
check(2*pi*abs(h(1)-1)**2, pi/8)
check(cmath.exp(-1j*s)*cmath.exp(1j), cmath.exp(.75j))
check(abs(2j*s), .5)
check(cmath.exp(2j*s), cmath.exp(.5j))
check(abs(cmath.exp(2j*s)-1), 2*sin(.25))
assert round(abs(cmath.exp(2j*s)-1), 6) == .494808

# Subtracted circle integral and Fourier signs. Midpoints skip the pole.
K = 256
tt = [2*pi*(k+.5)/K-pi for k in range(K)]
for j in (-9,-2,-1,0,1,2,9):
    mult = sum((cmath.exp(1j*j*t)-1)/tan(t/2) for t in tt)/K
    check(mult, 1j*((j>0)-(j<0)))
    if abs(j) == 1:
        sine = sum(sin(t)*cmath.exp(-1j*j*t) for t in tt)/K
        check(sine, j/(2j))
        check(mult*sine, .5)
for angle in (-2.6,-1,0,.33,1.25,3.0):
    val = sum((sin(angle+t)-sin(angle))/tan(t/2) for t in tt)/K
    check(val, cos(angle))

# A regular analytic strip mode exp(i*j*(angle+i*t)).
from math import sinh, cosh
for j in (-3,-1,1,3):
    for l in (.125,.5,1):
        m = abs(j)
        v0 = 1/(2j)
        v1 = v0*exp(-j*l)
        denom = sinh(m*l)
        for t in (0,.3*l,.65*l,l):
            check((v0*sinh(m*(l-t))+v1*sinh(m*t))/denom,
                  v0*exp(-j*t))
            du = m*(-v0*cosh(m*(l-t))+v1*cosh(m*t))/denom
            check(du/(1j*j), exp(-j*t)/2)

# Angular change, inverse, derivative and regular seams.
for a in (-.4,0,.4):
    for y in tt[::8]:
        for t in (0,.25,.5,1):
            z = y+t*a*sin(y)
            k = 1+t*a*cos(y)
            check((z-y-t*a*sin(y))/k, 0)
            check((-a*sin(y)/k)/(1/k),-a*sin(y))
            check((-t*a*sin(y))*(1/k)**2+k*t*a*sin(y)/k**3,0)
        # One-sided conformal jet with h(y)=y+a sin y at the cut.
        for t in (0,.01,-.01,.2):
            v = lambda j: (y if j == 0 else int(j == 1)) + a*sin(y+pi*j/2)
            dy = sum((1j*t)**j*v(j+1)/factorial(j) for j in range(7))
            dt = sum(1j*(1j*t)**j*v(j+1)/factorial(j) for j in range(6))
            check(dy+1j*dt, (1j*t)**6*v(7)/factorial(6))
            mu = (dy+1j*dt)/(dy-1j*dt)
            x0,y0=mu.real,mu.imag
            det=1-abs(mu)**2
            g11=((1-x0)**2+y0**2)/det
            g22=((1+x0)**2+y0**2)/det
            g12=-2*y0/det
            check(g11*g22-g12**2,1)
            check(g11*dy.real+g12*dt.real, dt.imag)
            check(g12*dy.real+g22*dt.real,-dy.imag)

# Tilt on a finite arc, reciprocal derivative at the following mark.
for epsilon in (-1,1):
    for ss in (.01, .015-.02j, 1j*log(2)/(2*pi)):
        a = cmath.exp(-2j*pi*ss*epsilon)
        next_a = cmath.exp(2j*pi*ss*epsilon)
        check(1/a, next_a)
        check(cmath.exp(-2j*pi*ss.conjugate()*epsilon).conjugate(),next_a)
        point = lambda z: a*z/(1-z+a*z)
        check(point(0),0)
        check(point(1),1)
        for y in (.15,.35,.5,.85):
            check(point(y)/(1-point(y)), a*y/(1-y))
        if ss.real==0:
            check(point(.5), 2/3 if epsilon==1 else 1/3)
            check((1-point(.5)), 1/3 if epsilon==1 else 2/3)

# Section 16.4. Tests of a row. The chosen amplitude is supported on one entry.
p0, q0 = 1/4, 3/4
s0 = 1/8
leg = p0**(s0-1/4)*q0**(-s0)
empty = leg*leg*sqrt(p0)
check(empty, exp(2*s0*log(p0/q0)))
check(empty, 3**(-1/4))
assert round(empty, 5) == .75984
check((2**(-1/4))**4, .5)
check(2*pi/32, pi/16)
check(pi/2-2*pi/32, 7*pi/16)
check(pi/16+7*pi/16, pi/2)
for H0 in (.125, .5, 1, 2, 8):
    for epsilon in (-1, 1):
        check(cmath.exp(log(H0)+1j*epsilon*pi/2), 1j*epsilon*H0)
        check((-1j*H0).conjugate(), 1j*H0)

# Return through a sector with nonzero change of reciprocal.
xi = 1/10
check(xi/(1+2*xi), 1/12)
check(1/(xi/(1+2*xi))-1/xi, 2)
check(2*pi, 4*(pi/2))
for kappa in (0, 2, -.25+.5j):
    beta = kappa/(2j*pi)
    for radius in (.01, .025, .04):
        for angle in (-1.9, -.12, .32, 1.42):
            prescribed = radius*cmath.exp(1j*angle)
            l0 = cmath.log(prescribed)
            xi = prescribed/(1+beta*prescribed*l0)
            z = xi
            for _ in range(35):
                z = xi/(1-beta*xi*cmath.log(z))
            check(z, prescribed)
            check(1/(xi/(1+kappa*xi)), 1/z+beta*(l0+2j*pi))
            slope = (z/xi)**2/(1-beta*z)
            check(slope*(1-beta*prescribed)/(1+beta*prescribed*l0)**2, 1)
            check(-1, (-1+beta*z)*slope*(xi/z)**2)
            check((xi*slope-z)/xi**2, beta*slope*(1+l0))
check(log(4/3), -log(.75))
check(exp(-2*log(4/3)), 9/16)
for deficit in (0, .1, .25, .4):
    for j in range(-32,33):
        alpha = pi*j/32
        length_sq = abs((1-deficit)*cmath.exp(1j*alpha)-1)**2
        check(length_sq, deficit**2 + 2*(1-deficit)*(1-cos(alpha)))
        check(length_sq, deficit**2 + 4*(1-deficit)*sin(alpha/2)**2)
        assert deficit**2 + 2*alpha**2/pi**2 - 1e-14 <= length_sq <= deficit**2 + alpha**2 + 1e-14
check(factorial(0)+2*factorial(1)+factorial(2), 5)

# Verify complex table realignment independently of the physical interpretation.
def row_inner(u, v):
    return sum(a.conjugate()*b for a,b in zip(u,v))
def row_tensor(u,v):
    return [a*b for a in u for b in v]
def row_mat(u,v,input_star):
    return [a*row_inner([b.conjugate() for b in v],input_star) for a in u]
for u in ([1,0], [.5+.5j,.25j]):
    for v in ([0,1j], [.5j,-1]):
        e, f = [1,0], [0,1]
        measured = row_inner(row_tensor(e,f),row_tensor(u,v))
        if u==e and v==[0,1j]:
            check(measured, 1j)
        for e,f in ((e,f), ([1j,-.5],[1-1j, .5j])):
            table = row_mat(u,v,[b.conjugate() for b in f])
            check(row_inner(e,table), row_inner(row_tensor(e,f),row_tensor(u,v)))
        for x,y in (([1,-1j],[2j,1]),([1,1],[.5,1j])):
            z43=row_tensor(x,y)
            z12=row_tensor(u,v)
            def transformed(t):
                return [1j*t[3], -1j*t[2], t[1], -t[0]]
            check(row_inner(z43,z12),row_inner(transformed(z43),transformed(z12)))

# End exercises.
a,b=2*sqrt(1-1/5),2*sqrt(1/5)
check(a/b,2)
check(b/a,.5)
check((a/b)*(.25**2),.125)
label=.25
ratio=label/(1-label)
check(ratio,1/3)
for epsilon,expected in ((1,.5),(-1,.1)):
    s=1j*log(3)/(2*pi)
    moved=ratio*cmath.exp(-2j*pi*s*epsilon)
    check(moved,1 if epsilon==1 else 1/9)
    check(moved/(1+moved),expected)
    restored=moved/3**epsilon
    check(restored/(1+restored),label)
for phase in (1,1j):
    a,c=.25*phase,.5j*phase
    check(a/c,-.5j)
    check(empty*a/c,-.5j*3**(-.25))

print("Face samples", faces, "scalar comparisons", len(errors),
      "maximum absolute error", max(errors))
