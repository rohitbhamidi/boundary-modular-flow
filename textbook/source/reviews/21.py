"""Numerical checks for Chapter 21. Use Python 3 and the standard library.

Natural logarithms give nats. The measured bit value and its error bar are
inputs. The ring numbers are outputs of the Appendix to Chapter 15. These
tests use floating point and do not certify a field model or an error constant.
"""
from cmath import exp as cexp
from math import erfc, exp, floor, fsum, isclose, log, log1p, pi, sqrt
from random import Random


def close(value, target, tolerance=2e-12):
    assert isclose(value, target, abs_tol=tolerance, rel_tol=0), (value, target)


def printed(value, places, digits):
    assert f"{value:.{places}f}" == digits, (value, digits)


def phi(z):
    return exp(-0.5*z*z)/sqrt(2*pi)


def cdf(z):
    return 0.5*erfc(-z/sqrt(2))


def profile(c, x):
    a, b = log(x), log1p(-x)
    mean = c*(a-b)/3
    spread = sqrt((-2*c/3)*(a/(1-x)+b/x))
    z = mean/spread
    return mean, spread, z, spread*phi(z)+mean*cdf(z)


def positive_integral(mean, spread, n):
    """Composite Simpson quadrature on the positive region up to 12."""
    a, b = -mean/spread, 12
    assert n % 2 == 0 and -12 < a < b
    h = (b-a)/n

    def integrand(j):
        t = a+h*j
        return (mean+spread*t)*phi(t)

    middle = fsum((4 if j % 2 else 2)*integrand(j) for j in range(1, n))
    return h*(integrand(0)+middle+integrand(n))/3


ln2 = log(2)
labels = 144
prob = 1/labels
joint = fsum(prob*log(prob/(prob*prob)) for j in range(labels))
fourth = labels*(sqrt(prob)/(2*prob**2)**0.25)**4
close(joint, log(144))
close(fourth, 72)
residual = joint-ln2
close(residual, -log(2*labels*prob*prob))
printed(joint, 3, "4.970")
printed(residual, 3, "4.277")
printed(log(fourth)+6*ln2, 3, "8.436")
printed(-ln2, 3, "-0.693")
printed(7.2*ln2, 2, "4.99")
printed(0.3*ln2, 2, "0.21")
assert abs(joint-7.2*ln2) < 0.3*ln2
printed((7.2-joint/ln2)/0.3, 3, "0.100")
print("Matched labels and photon comparison (nats)", joint, 7.2*ln2, 0.3*ln2)

# Test the supplied functions for the one-level integral and the converse.
torus = (2**(-0.25))**4
close(torus, 0.5)
for power in [torus, fourth, 1, 1/128, 1.5, 10**4]:
    low, high = -ln2, log(power)+6*ln2
    for E in (low, high, (low+high)/2):
        for v in [-1000, -2, 0, 3.4, 100]:
            close(abs(cexp(E*v*1j)), 1)
            assert abs(cexp(E*(0.25+1j*v))) <= 2*sqrt(2)*power**0.25+1e-12
            assert abs(cexp(-E*(0.5+1j*v))) <= sqrt(2)+1e-12
# The leading derivative error is bounded by h*ln(2)^2*exp(h*ln(2))/2.
h = 1e-6
for slope in [ln2, -ln2]:
    close((exp(slope*h)-1)/h, slope, 2.5e-7)
close(2*sqrt(2)*torus**0.25, 2**1.25)
ring = 2*1.920698973-3.610451729
printed(ring, 5, "0.23095")
printed(64*ring, 2, "14.78")
printed(4.3212, 2, "4.32")
print("Ring information, one and 64 copies (nats)", ring, 64*ring)

m, sd, z, g = profile(100, 0.4)
for v, n, s in [(m, 3, "-13.516"), (sd, 3, "13.673"), (z, 5, "-0.98849"),
                (phi(z), 5, "0.24476"), (cdf(z), 5, "0.16146"),
                (g, 3, "1.164"), (2*log(101)+6*ln2, 3, "13.389"),
                (g-m, 3, "14.680")]:
    printed(v, n, s)
close(g-m, profile(100, 0.6)[3])
print("Trial profile and reflected profile (nats)", m, sd, g, g-m)

# Recompute each printed normal prediction by integrating its density.
# For these settings the upper tail beyond 12 is at most
# (abs(mean)/12+spread)*phi(12) by replacing 1 by z/12 there.
rows = [(100, 0.4, "-0.9885", "1.164"),
        (400, 0.45, "-0.9826", "2.345"),
        (1600, 0.475, "-0.9812", "4.697")]
for c, x, z_text, g_text in rows:
    m, sd, z, g = profile(c, x)
    printed(z, 4, z_text)
    printed(g, 3, g_text)
    close(x, 0.5-1/sqrt(c))
    print("Figure 21.1", c, x, z, g)
for c, z_text, l_text in [(100, "-2.590", "4.625"), (400, "-5.180", "5.996")]:
    m, sd, z, g = profile(c, 0.25)
    printed(z, 3, z_text)
    printed(log(2+c), 3, l_text)
    if c == 100:
        printed(g, 5, "0.02138")
    else:
        printed(g*1e7, 2, "5.68")
    print("Fixed ratio", c, z, g, log(2+c))
run_cases = [(c,x) for c,x,*rest in rows]
run_cases += [(100, 0.25), (400, 0.25), (100, 0.6), (84, 0.5), (3, 0.5)]
largest = 0
for c,x in run_cases:
    m, sd, z, g = profile(c, x)
    assert (abs(m)/12+sd)*phi(12) < 1e-28
    again = positive_integral(m, sd, 32768)
    close(again, positive_integral(m, sd, 16384), 2e-11)
    largest = max(largest, abs(g-again))
assert largest < 1e-11
print("Largest absolute difference from Simpson quadrature (nats)", largest)

# The threshold itself is light. The next test level obeys the open shift test.
close(84/12, 7)
close(7.1-84/12, 0.1)
assert 0 < 7.1-84/12 < 1
close(7.1+1, 8.1)
m, sd, z, g = profile(84, 0.5)
close(m, 0)
close(sd**2, 8*84*ln2/3)
printed(sd, 3, "12.461")
printed(sd/2, 3, "6.230")
printed(g, 3, "4.971")
printed(sd/2-g, 2, "1.26")
eta, count = 0.001, 6000
steps = sd*eta*fsum(cdf(-j*eta) for j in range(1, count+1))
upper = sd*(eta/2+phi(6))
assert 0 <= g-steps <= upper < 0.00624
printed(steps, 5, "4.96792")
printed(sqrt(4*ln2/(3*pi)), 5, "0.54238")
print("Six-thousand-threshold prediction, error, bound (nats)", steps, g-steps, upper)
ystar = (-4/3)/sqrt(8*ln2/3)
printed(ystar, 3, "-0.981")
for c in [5, 100, 400, 1600, 10**5, 10**7]:
    m, sd, z, g = profile(c, 0.5-1/sqrt(c))
    assert abs(m/sqrt(c)+4/3) <= 16/(9*c*(1-4/c))+1e-12
print("Limiting standardized mean", ystar)
g3 = profile(3, 0.5)[3]
printed(g3, 5, "0.93944")
printed(g3+ln2, 5, "1.63258")
print("Charge-three scalar information bounds (nats)", g3, g3+ln2)

rng = Random(21)
R = 4*(1+1/log(4))/3
smin, smax = sqrt(4/3), sqrt((16/3)*log(4))
for j in range(5000):
    c = 10**rng.uniform(0, 5)
    x = rng.uniform(1e-7, 1-1e-7)
    M = rng.uniform(0, 4)
    m, sd, z, g = profile(c, x)
    close(g-profile(c, 1-x)[3], m, 5e-8)
    assert -1e-10 <= g-max(m, 0) <= sd/2+1e-10
    assert log(2+c)/sqrt(c) <= 4*3**0.25*c**(-0.25)
    if 0.25 < x < 0.75:
        assert smin <= sd/sqrt(c) <= smax
        d = abs(x-0.5)*sqrt(c)
        assert 4*d/(3*smax) <= abs(z) <= 16*d/(9*smin)
        if abs(z) <= M:
            assert smin*phi(M+2) <= g/sqrt(c) <= smax*(M+0.5)
    else:
        assert sd**2 <= 4*R*abs(m)
        assert z*z >= c*log(3)/(12*R)

    # Uniform bound in the least favorable directions of all three errors.
    L, D, q = rng.random()*5, exp(10*rng.random()), 6*rng.random()
    maximum = L+7*ln2+log(D)+q*log1p(c)
    C = (L+7*ln2+log(D))/ln2+q
    assert L+ln2 <= maximum <= C*log(2+c)
    # A one-label record has half-open endpoints even at integer threshold.
    c1 = rng.randint(1, 500)
    level = c1/12
    for t in [level, level-1, level+rng.uniform(-2, 2)]:
        if t >= 0:
            assert (t <= level < t+1) == (level-1 < t <= level)
assert [t for t in [6, 6.5, 7, 7.5] if t <= 7 < t+1] == [6.5, 7]
assert not any(c >= 5 for c in [1, 2, 3, 4])
print("5,000 checks of reflected means, growth, window, constants and bins passed")
