"""Chapter 10B. Spin operations, positive clocks and changes of screen."""
from cmath import exp as phase
from math import atan, cos, e, exp, log, pi, sin, sqrt, tan
from itertools import product

tests = 0
largest = 0.0


def check(x, y, note, tol=2e-12):
    global tests, largest
    error = abs(x-y)
    assert error <= tol, (note, x, y)
    tests += 1
    largest = max(largest, error)


def matrix(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def star(a):
    return [[x.conjugate() for x in c] for c in zip(*a)]


def act(a, v):
    return [sum(x*y for x, y in zip(r, v)) for r in a]


def inner(u, v):
    return sum(x.conjugate()*y for x, y in zip(u, v))


def tensor(a, b):
    return [[x*y for x in r for y in s] for r in a for s in b]


def same(a, b, name):
    assert len(a) == len(b)
    for x, y in zip(a, b):
        check(x, y, name)


def spin(j, k):
    return [[int(i == j and l == k) for l in range(2)] for i in range(2)]


def ident(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


I = ident(2)
units = [spin(j, k) for j, k in product(range(2), repeat=2)]
psi = [1/2, 0, 0, sqrt(3)/2]
check(inner(psi, psi), 1, "initial spin pair")
for p in [0, .25, .5, 1]:
    vector = [sqrt(p), 0, 0, sqrt(1-p)]
    orbit = [act(tensor(a, I), vector) for a in units]
    for n, row in enumerate(orbit):
        amplitude = sqrt(p if n%2 == 0 else 1-p)
        same(row, [amplitude*int(j == n) for j in range(4)], "selected direction")
    check(sum(inner(u, u)>0 for u in orbit), 4 if 0<p<1 else 2, "directions")
    if p == .25:
        same([sqrt(inner(u, u)) for u in orbit],
             [.5, sqrt(3)/2]*2, "lengths")
        check(1/sqrt(inner(orbit[0], orbit[0])), 2, "normalization")
        check(inner(vector, act(tensor(units[0], I), vector)), .25, "projection")

# Frequency zero and two, in inverse time units.
def clock(z):
    return (1+phase(2j*z))/2


for z, answer in [(1j*log(2), 5/8), (pi/2, 0), (0, 1)]:
    check(clock(z), answer, "clock amplitude")
for height in [.15, .6, 2]:
    delta = height/2
    z = .3+1j*height
    for freq in [0, 1, 2, 1/delta, 100]:
        check(abs(phase(1j*freq*z)), exp(-freq*height), "damping")
        cap = freq*exp(-delta*freq)
        check(max(0, cap-1/(e*delta)), 0, "frequency envelope")
        for h in [delta/2, -.4j*delta, (.3+.3j)*delta]:
            q = (phase(1j*freq*(z+h))-phase(1j*freq*z))/h
            check(max(0, abs(q)-cap), 0, "difference quotient")


def rotation(angle):
    c, s = cos(angle/2), sin(angle/2)
    return [[c, s], [-s, c]]


def screen(a, r):
    x, y = act(a, [r, 1])
    return x/y


half = rotation(pi)
check(screen(half, 1), -1, "one becomes minus one")
check(screen(half, 3), -1/3, "half turn")
check(-4/screen(half, 3), 12, "conjugated half turn")
both = matrix(matrix(half, [[2, 0], [0, .5]]), half)
same(both[0]+both[1], [-.5, 0, 0, -2], "matrix order")
check(screen(both, 3), .75, "two outer turns")
for d in [.5, 1, 2, 4]:
    v, w = rotation(.7), rotation(-.5)
    diag = [[d, 0], [0, 1/d]]
    g = matrix(matrix(w, diag), star(v))
    gram = matrix(matrix(star(v), matrix(star(g), g)), v)
    same(gram[0]+gram[1], [d*d, 0, 0, 1/(d*d)], "orthogonal frame")
    for r in [-1, .13, 3]:
        check(screen(v, r), tan(atan(r)+.35), "angle change")
        check(screen(g, r), screen(w, d*d*screen(star(v), r)), "three factors")
for a, b, c, d in [(-1, 2, 1, 8), (2, 5, -7, 2)]:
    q = (d-c)/(b-a)
    g = [[sqrt(q), (c-q*a)/sqrt(q)], [0, 1/sqrt(q)]]
    check(screen(g, a), c, "left endpoint")
    check(screen(g, b), d, "right endpoint")
    check(g[0][0]*g[1][1]-g[1][0]*g[0][1], 1, "determinant")

# Finite word with noncommuting operators and one invariant input.
omega, eta = [1, 0], [1j/2, sqrt(3)/2]
operators = [[[1, .5j], [1j, 0]], [[1, 1], [0, 2]], [[0, 1j], [1, 1]]]
for times in product([0, .21, -.33], repeat=3):
    unitaries = [[[1, 0], [0, phase(1j*t)]] for t in times]
    current = I
    direct = I
    moved = I
    for u, a in zip(unitaries, operators):
        previous = current
        current = matrix(current, u)
        for row, target in zip(matrix(star(previous), current), u):
            same(row, target, "increment")
        direct = matrix(matrix(direct, u), a)
        shifted = matrix(matrix(current, a), star(current))
        moved = matrix(moved, shifted)
    same(act(direct, omega), act(moved, omega), "cumulative word")
    for j in range(3):
        left, right = eta, omega
        for k in range(j):
            left = act(star(operators[k]), act(star(unitaries[k]), left))
        for k in range(2, j, -1):
            right = act(unitaries[k], act(operators[k], right))
        right = act(operators[j], right)
        check(inner(left, act(unitaries[j], right)), inner(eta, act(direct, omega)),
              "moving slot")

# Independent copies and the correlated extension to four spin labels.
four = [0]*16
four[0], four[9] = .5, sqrt(3)/2
check(inner(four, four), 1, "four spin normalization")
checks = units+[[[1j, .2], [0, 1-.1j]]]
outputs = []
for a, b in product(checks, repeat=2):
    first, second = tensor(a, I), tensor(I, b)
    joint = matrix(first, second)
    for x, y in zip(joint, tensor(a, b)):
        same(x, y, "physical product")
    t = tensor(first, second)
    small, large = act(joint, psi), act(t, four)
    check(inner(psi, small), inner(four, large), "normal extension example")
    if a in units and b in units:
        i, j = divmod(units.index(a), 2)
        k, l = divmod(units.index(b), 2)
        means = [[1/4, sqrt(3)/4], [sqrt(3)/4, 3/4]]
        expected = means[i][j] if i == k and j == l else 0
        check(inner(psi, small), expected, "pair, sixteen tests")
        check(inner(four, large), expected, "copies, sixteen tests")
    outputs.append((small, large))
    for u, v in product(range(2), repeat=2):
        for i, j in product(range(2), repeat=2):
            check(joint[2*i+u][2*j+v], b[u][v]*a[i][j], "slice")
for (x, y), (u, v) in product(outputs, repeat=2):
    check(inner(x, u), inner(y, v), "class inner product")

# Compare central diagonal matrices before and after testing both flips.
flip = [[0, 1], [1, 0]]
values = list(product([0, 1], repeat=4))
for change, expected in [(tensor(flip, I), 4), (tensor(I, flip), 2)]:
    values = [v for v in values if act(change, v) == list(v)]
    check(len(values), expected, "binary central diagonal choices")
check(len(set(values[-1])), 1, "one free diagonal value")
p = units[0]
both_zero = tensor(p, p)
independent = inner(psi, act(tensor(p, I), psi))*inner(psi, act(tensor(I, p), psi))
measured = inner(psi, act(both_zero, psi))
check(independent, 1/16, "independent zero readings")
check(measured, 1/4, "correlated readings")
check(measured-independent, 3/16, "connected reading")
print(f"PASS {tests} scalar comparisons, largest discrepancy {largest:.3g}")
