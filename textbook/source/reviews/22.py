"""Numerical checks for Chapter 22. Run with Python 3.10 or later."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import asinh, comb, exp, floor, fsum, isqrt, log, log1p, pi, sin, sqrt
from random import Random

# Write each binary word as a 16-bit integer.
positions = range(16)
all_ones = 2**16 - 1
def word(a, b):
    return sum(((a + (b & v).bit_count()) % 2) << v for v in positions)

code = {word(a, b) for a, b in product(range(2), positions)}
assert Counter(w.bit_count() for w in code) == {0: 1, 8: 30, 16: 1}
dual = [d for d in range(2**16)
        if all((d & w).bit_count() % 2 == 0 for w in code)]
assert len(dual) == 2048
assert min(d.bit_count() for d in dual if d) == 4
assert all_ones in dual
assert word(0, 1) in code

def allowed(x):
    bits = sum((z % 2) << v for v, z in enumerate(x))
    return bits in code and sum(x) % 4 == 0

# Work in coordinates before division by sqrt(2).
# No odd entries can occur below squared length 8. Test even
# coordinates with one or two signed entries of magnitude 2.
short = Counter()
for k in (1, 2):
    for sites in combinations(positions, k):
        for signs in product((-2, 2), repeat=k):
            x = [0] * 16
            for i, s in zip(sites, signs):
                x[i] = s
            if allowed(x):
                short[sum(t*t for t in x)//2] += 1
assert short == {4: 4*comb(16, 2)}

# For the dual take 4z = 4n + 2d + j. Nearest multiples of
# four minimize each coordinate square for a fixed residue.
smallest = 10**6
for d, j in product(dual, range(4)):
    residues = [(2*((d >> v) & 1) + j) % 4 for v in positions]
    cost = sum(min(u, 4-u)**2 for u in residues)
    # In the zero class, a shortest nonzero vector costs 4^2.
    smallest = min(smallest, cost or 16)
assert F(2*smallest, 16) == 2
assert allowed([1]*16)       # Twice the test dual vector.

# Exact checks on boosted coordinates in units of 1/sqrt(2).
def norm2(x):
    return sum(u*u for u in x) * F(1, 2)

def boost(p, q, r):
    a = (r + 1/r)/2
    b = (r - 1/r)/2
    return ([a*u+b*v for u, v in zip(p, q)],
            [b*u+a*v for u, v in zip(p, q)])

def trial(p, q, r):
    left, right = boost(p, q, r)
    assert boost(left, right, 1/r) == (p, q)
    assert norm2(left)-norm2(right) == norm2(p)-norm2(q)
    value = (norm2(left)+norm2(right))/2
    assert value >= (norm2(p)+norm2(q))/(2*r*r)
    return value

w = [F(1, 2)]*16
minus_w = [-u for u in w]
radii = sorted({F(a, b) for b in range(1, 61)
                for a in range(b, 6*b//5+1)})
rng = Random(2201)
for r in radii:
    assert trial(w, minus_w, r) == 2/r**2 > F(4, 3)
    # Generate an allowed q by the dual formula and p-q in 4Z^16.
    d, j = rng.choice(dual), rng.randrange(4)
    q = [2*rng.randint(-2, 2)+((d >> v) & 1)+F(j, 2)
         for v in positions]
    p = [u+4*rng.randint(-2, 2) for u in q]
    assert trial(p, q, r) >= 2/r**2
r = F(6, 5)
assert ((r+1/r)/2, (r-1/r)/2) == (F(61, 60), F(11, 60))
assert trial(w, minus_w, r) == F(25, 18)
assert trial(w, minus_w, r) - F(4, 3) == F(1, 18)
assert round(1000/18, 1) == 55.6
assert trial(w, minus_w, F(5, 4)) == F(32, 25) < F(4, 3)
print(len(code), "words,", len(dual), "dual words,", len(radii), "radii")

# Build the neutral generating polynomial one mode at a time.
# Occupation n adds n times the frequency. Truncate at degree 2.
def spectrum(c, max_level, frequencies):
    counts = [1] + [0]*max_level
    for k in frequencies:
        for _ in range(2*c):
            for i in range(k, max_level+1):
                counts[i] += counts[i-k]
    return counts

counts = spectrum(16, 2, (1, 2))
# At two, two distinct unit modes, two in the same unit mode,
# or a single mode of frequency two give disjoint classes.
assert counts == [1, 32, comb(32, 2)+32+32]
for t in [F(0), F(999, 1000), F(1), F(4, 3)]:
    assert sum(counts[:floor(t)+1]) == (1 if t < 1 else 33)
assert 64+sum(counts[:2]) == 97
assert 37**16 < 97**3 * 16**16
assert 17+12*sqrt(2) > 33

# Decimal comparisons below use floating point. The analytic
# inequalities in the text do not require numerical quadrature.
n = 100000
g = [asinh(sin(pi*(1+j/n)/4)) for j in range(n+1)]
step = 16/(3*n)
low = step*fsum(g[:-1])
high = step*fsum(g[1:])
mid = step*fsum(asinh(sin(pi*(1+(j+0.5)/n)/4)) for j in range(n))
assert low < mid < high
assert abs(high-low-step*(g[-1]-g[0])) < 3e-15
assert round(low, 8) == 4.30754002 and round(high, 8) == 4.30755191
assert round(exp(low), 5) == 74.25759
assert round(exp(high), 5) == 74.25847
print("Endpoint sums, midpoint sum", low, high, mid)
print("Exponentials", exp(low), exp(high))

# Treat the quoted upper value as a conditional input.
assert 1-(F(13, 100)+F(3, 100)) == F(84, 100)
for law in ((870, 130, 0), (935, 0, 65)):
    assert sum(law) == 1000
    mean = F(sum(j*v for j, v in enumerate(law)), 1000)
    assert mean == F(13, 100) and F(law[0], 1000) >= 1-mean

# Compare distinct selections with unrestricted occupations.
assert comb(4, 2) == 6
assert spectrum(2, 3, (1,))[3] == comb(6, 3) == 20
for c in range(1, 21):
    values = spectrum(c, 2*c, (1,))
    for m in range(1, 2*c+1):
        assert values[m] == comb(2*c+m-1, m)
        assert values[m] >= comb(2*c, m) >= F(2*c, m)**m
c = 262144
m = isqrt(c)
assert m == 512 and 12*m == 6144 < c
assert 2*c == 1024*m
lower = m*log(2*c/m)
linear = 2*pi*m
exact_log = log(comb(2*c, m))
independent = fsum(log((2*c-j)/(m-j)) for j in range(m))
assert abs(exact_log-independent) < 1e-10
assert round(lower-linear, 2) == 331.92
assert [round(a, 2) for a in (linear, lower, exact_log)] == [
    3216.99, 3548.91, 4056.63]
print("Log comparisons, nats", linear, lower, exact_log)

# Algebra and signs for the chiral comparison. Synthetic data
# test the substitution only. They do not test a conformal net.
assert sum(i == j for i, j in product(range(2), repeat=2)) == 2
assert round(8*log(3)/6, 3) == 1.465
assert round(log(4)/2, 3) == 0.693
for x in (0.1, 0.5, 0.75, 0.99):
    for mu in (1, 4, 9):
        z = 1-x
        y = log(x/(1-x))
        h = z*log(mu)
        gap = 8/6*log((1-z)/z) + h - log(mu)/2
        assert abs(gap-h-(8*y/6-log(mu)/2)) < 1e-12
        if x == 0.5:
            assert gap == 0
        if mu == 1:
            assert abs(2*gap-8*y/3) < 1e-12
        # Independent trial readings for the two errors.
        m_y, i_z, extended = 2.0, 4.0, 3.5
        r1 = m_y - (gap+i_z) + extended
        r2 = extended - h - i_z
        assert abs((r1-r2)-(m_y-8*y/6+log(mu)/2)) < 1e-12
for _ in range(60):
    data = [rng.randrange(8) for _ in range(20)]
    m = F(sum(data), len(data))
    v = sum((a-m)**2 for a in data)/len(data)
    assert m > 0
    assert F(sum(2*a <= m for a in data), len(data)) <= 4*v/m**2

# Ratios for adjoining intervals and the change of logarithm.
for j in range(1,100):
    gap = j/100
    x = (1-gap)/(1+gap)
    assert abs((1-x)/(1+x)-gap) < 3e-16
    direct = log(x/(1-x))
    split = -log(2*gap) + log1p(-gap)
    assert abs(direct-split) < 2e-14

# Test the scalar scale removal on synthetic readings, without
# assuming a bound on the conditional strip excess.
def scaled(z, t):
    w = log(t)-z
    return max(w,0) + log1p(exp(-abs(w)))

for m in (2, 5, 10, 100, 1000):
    # Integer multiplicities, mean m, variance 4m.
    data = [-m, 3*m] + [m]*(2*m-2)
    v = sum((z-m)**2 for z in data)/len(data)
    assert sum(data) == m*len(data) and v == 4*m
    losses = []
    for z in data:
        loss = scaled(z,1)-scaled(z,1/m)
        assert 0 <= loss <= log(m)+1e-12
        if 2*z > m:
            assert loss <= exp(-m/2)
        assert abs(scaled(-z,1)-scaled(z,1)-z) < 1e-12
        losses.append(loss)
    average = fsum(losses)/len(data)
    assert average <= exp(-m/2) + 4*v*log(m)/m**2
print("Gap substitutions and scale removal passed")
