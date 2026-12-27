"""Independent, dependency-free numerical audit of the two-spin examples."""
from itertools import product
from math import cos, exp, log, pi, sin, sqrt
from random import Random

TOL = 2e-12
checks = 0
max_error = {}


def close(x, y, label):
    global checks
    if isinstance(x, (tuple, list)):
        if len(x) != len(y):
            raise AssertionError((label, x, y))
        for a, b in zip(x, y):
            close(a, b, label)
        return
    error = abs(x - y)
    if not error <= TOL:
        raise AssertionError((label, x, y))
    max_error[label] = max(error, max_error.get(label, 0))
    checks += 1


def vec(*entries):
    return [[x] for x in entries]


def adj(a):
    return [[x.conjugate() for x in row] for row in zip(*a)]


def mul(a, b):
    return [[sum(x*y for x, y in zip(r, c, strict=True))
             for c in zip(*b)] for r in a]


def kron(a, b):
    return [[x*y for x in r for y in s] for r in a for s in b]


def lin(*terms):
    a = terms[0][1]
    return [[sum(w*m[i][j] for w, m in terms) for j in range(len(a[0]))]
            for i in range(len(a))]


def outer(u, v):
    return mul(u, adj(v))


def proj(u):
    return outer(u, u)


def trace(m):
    return sum(row[i] for i, row in enumerate(m))


def mean(m, op):
    return trace(mul(m, op))


def measure(m, basis):
    return [mean(m, proj(u)) for u in basis]


def joint(m, a, b):
    return [mean(m, kron(proj(u), proj(v))) for u, v in product(a, b)]


def reduce_pair(m):
    a = [[m[2*i][2*j] + m[2*i+1][2*j+1] for j in range(2)] for i in range(2)]
    b = [[m[i][j] + m[i+2][j+2] for j in range(2)] for i in range(2)]
    return a, b


def entropy(p):
    return sum(-x*log(x) for x in p if x > 0)


def one_spin_entropy(m):
    # Characteristic polynomial for a trace-one Hermitian 2 by 2 matrix.
    det = m[0][0]*m[1][1] - m[1][0]*m[0][1]
    close(det.imag, 0, 'determinant')
    d = sqrt(max(0., 1 - 4*det.real))
    return entropy([(1+d)/2, (1-d)/2])


def spectrum(m, basis, weights, label):
    # An orthonormal eigenbasis and the matrix reconstruction certify all eigenvalues.
    close(len(m), len(basis), label)
    close(len(m), len(weights), label)
    close(trace(m), 1, label)
    close(m, adj(m), label)
    for i, u in enumerate(basis):
        for j, v in enumerate(basis):
            close(mul(adj(u), v)[0][0], int(i == j), label)
    if min(weights) < 0:
        raise AssertionError((label, weights))
    close(m, lin(*[(w, proj(u)) for w, u in zip(weights, basis)]), label)
    return entropy(weights)


def rot(t, p):
    z = cos(p) + 1j*sin(p)
    c, s = cos(t), sin(t)
    return vec(c, s*z), vec(-s*z.conjugate(), c)


r = 1 / sqrt(2)
L = log(2)
z0, z1 = Z = (vec(1, 0), vec(0, 1))
plus, minus = X = (vec(r, r), vec(r, -r))
Y = (vec(r, 1j*r), vec(r, -1j*r))
zz = [kron(u, v) for u, v in product(Z, repeat=2)]
a, b, c, d = zz
s, t = lin((r, b), (-r, c)), lin((r, b), (r, c))
f, g = lin((r, a), (1j*r, d)), lin((r, a), (-1j*r, d))
I, D = [[1, 0], [0, 1]], [[.5, 0], [0, .5]]
A, C, F = [0, .5, .5, 0], [.5, 0, 0, .5], [.25]*4
pure = proj(s)
mix = lin((.5, proj(b)), (.5, proj(c)))
free = kron(D, D)
bias = lin((.25, proj(b)), (.75, proj(c)))
phase = proj(f)
mixed_pure = kron(D, proj(plus))

# Section 1.2, alternate bases for a full trace. Form the entire change of
# coordinates so the diagonal sum is independent of the overlap shortcut.
for basis, diagonal in ((Z, [1, 0]), (X, [.5, .5])):
    unitary = adj([adj(u)[0] for u in basis])
    changed = mul(adj(unitary), mul(proj(z0), unitary))
    close([changed[i][i] for i in range(2)], diagonal, 'trace diagonal')
    close(trace(changed), 1, 'trace in two bases')

# Section 1.2, eigenvector and trace-rule examples.
close(mul(proj(plus), plus), plus, 'positive eigenvalue')
close(mul(proj(plus), minus), vec(0, 0), 'zero eigenvalue')
close(spectrum(proj(plus), X, [1, 0], 'plus spectrum'), 0, 'pure entropy')
positive_reading = trace(mul(proj(plus), proj(z0)))
close(positive_reading, .5, 'trace reading')
close(positive_reading, abs(mul(adj(z0), plus)[0][0])**2, 'projector reading')

# Section 1.2, proton comparison. Evaluate all four Born probabilities
# from the rotated spinors instead of substituting the cosine law.
def sign_correlation(alpha, beta):
    p00, p01, p10, p11 = joint(pure, rot(alpha/2, 0), rot(beta/2, 0))
    return (p00 + p11 - p01 - p10).real


for alpha, beta in product((0, pi/4, pi/2, 3*pi/4, pi), repeat=2):
    close(sign_correlation(alpha, beta), -cos(alpha-beta), 'singlet angle')
angle = pi/4
AB = sign_correlation(0, angle)
ABp = sign_correlation(0, 3*angle)
ApB = sign_correlation(2*angle, angle)
ApBp = sign_correlation(2*angle, 3*angle)
chsh = abs(AB-ABp) + abs(ApB+ApBp)
signed = 2*AB + ApB - ABp
close(chsh, abs(3*cos(angle)-cos(3*angle)), 'CHSH combination')
close(chsh, 2*sqrt(2), 'CHSH prediction')
close(signed, -2*sqrt(2), 'signed combination')
close(round(chsh, 3), 2.828, 'rounded prediction')
# The measured number and its uncertainties are inputs from Sakai et al.,
# Phys. Rev. Lett. 97, 150405-4 (2006). Keep the uncertainties separate.
observed, stat, systematic = 2.83, .24, .07
offset = observed - abs(signed)
close(round(offset, 4), .0016, 'rounded experimental difference')
if not 0 < offset < min(stat, systematic):
    raise AssertionError('comparison with each measurement uncertainty')
print(f'Proton comparison: prediction {chsh:.6f}, reported {observed:.2f}, '
      f'difference {offset:+.6f}, stat {stat:.2f}, sys {systematic:.2f}.')

# An observed table need not equal its expectation, even at fixed pulse count.
observed = [0, 499, 501, 0]
close(sum(observed), 1000, 'observed pulses')
relative = [n/sum(observed) for n in observed]
close(relative, [0, .499, .501, 0], 'observed cells')
close([sum(relative[:2]), sum(relative[::2])], [.499, .501], 'observed up')
close([n-1000*p for n, p in zip(observed, A)], [0,-1,1,0], 'count deviations')
close(observed[0]+observed[3], 0, 'observed matches')
close(sum(x*sign for x, sign in zip(relative, [1,-1,-1,1])), -1, 'observed signs')
for state, basis, expected in [(free, Z, 500), (mix, Z, 0), (pure, Z, 0),
                               (mix, X, 500), (pure, X, 0)]:
    table = joint(state, basis, basis)
    close(1000*(table[0]+table[3]), expected, 'expected matches')
for ket in (b, c):
    table = joint(proj(ket), X, X)
    close(500*(table[0]+table[3]), 250, 'transverse contribution')

# Recover the complex marginal from three projective settings.
probe_pair = proj(kron(Y[0], z0))
left, right = reduce_pair(probe_pair)
close(right, proj(z0), 'right spectator')
close(left, [[.5, -.5j], [.5j, .5]], 'complex marginal')
close(mul(left, left), left, 'rank-one projector')
p0, p1 = measure(left, Z)
px, py = [mean(probe_pair, kron(proj(test), I)) for test in (plus, Y[0])]
close([p0, p1, px, py], [.5, .5, .5, 1], 'local readings')
entry = px - (p0+p1)/2 + 1j*((p0+p1)/2 - py)
close([[p0, entry], [entry.conjugate(), p1]], left, 'reconstruction')
close(reduce_pair(proj(b)), (proj(z0), proj(z1)), 'pure product 01')

for u, row in [(b, [.5,-.5,.5,-.5]), (c, [.5,.5,-.5,-.5]),
               (s, [0,-r,r,0]), (f, [(1+1j)*r/2, (1-1j)*r/2,
                                      (1-1j)*r/2, (1+1j)*r/2])]:
    close([mul(adj(kron(v, w)), u)[0][0] for v, w in product(X, repeat=2)],
          row, 'transverse amplitudes')
for m, h, xrow in [(proj(plus), 0, [1, 0]), (D, L, [.5, .5])]:
    close(measure(m, Z), [.5, .5], 'single z')
    close(measure(m, X), xrow, 'single x')
    close(one_spin_entropy(m), h, 'single entropy')
close(joint(phase, X, Y), C, 'phase-sensitive measurement')
close(joint(phase, Y, X), C, 'phase-sensitive measurement')
close(joint(phase, Y, Y), F, 'phase state y')
close(mix, lin((.5, proj(s)), (.5, proj(t))), 'two ensemble descriptions')
close(D, lin((.5, proj(plus)), (.5, proj(minus))), 'two ensemble descriptions')
close(kron(proj(plus), proj(z0)), proj(kron(plus, z0)), 'tensor projectors')
h = .5623351446188083
cases = [
    # state, eigenbasis, spectrum, reductions, I(A:B), z and x expectations
    ('singlet', pure, [s, t, a, d], [1,0,0,0], D, D, 2*L,
     [(A,-1,L), (A,-1,L)]),
    ('classical', mix, zz, A, D, D, L, [(A,-1,L), (F,0,0)]),
    ('independent', free, zz, F, D, D, 0, [(F,0,0), (F,0,0)]),
    ('biased', bias, zz, [0,.25,.75,0], [[.25,0],[0,.75]], [[.75,0],[0,.25]], h,
     [([0,.25,.75,0],-1,h), (F,0,0)]),
    ('phase', phase, [f, g, b, c], [1,0,0,0], D, D, 2*L, [(C,1,L), (F,0,0)]),
    ('mixed x pure', mixed_pure, [kron(u, v) for u, v in product(Z, X)],
     [.5,0,.5,0], D, proj(plus), 0, [(F,0,0), ([.5,0,.5,0],0,0)]),
]
rng = Random(3745)
for name, m, e, weights, ma, mb, iq, outcomes in cases:
    ab = spectrum(m, e, weights, name)
    ra, rb = reduce_pair(m)
    close([ra, rb], [ma, mb], name)
    sa, sb = one_spin_entropy(ra), one_spin_entropy(rb)
    close(sa+sb-ab, iq, name)
    print(f'{name:15} S(A)={sa:.9f}  S(B)={sb:.9f}  S(AB)={ab:.9f}  I={iq:.9f}')
    for basis, (row, corr, mi) in zip((Z, X), outcomes):
        p = joint(m, basis, basis)
        close(p, row, name)
        close([1000*x for x in p], [1000*x for x in row], name)
        p = [x.real for x in p]
        q, u = [sum(p[:2]), sum(p[2:])], [sum(p[::2]), sum(p[1::2])]
        close(q, measure(ra, basis), name)
        close(u, measure(rb, basis), name)
        op = lin((1, proj(basis[0])), (-1, proj(basis[1])))
        close(mean(m, kron(op, op)), corr, name)
        close(p[0]-p[1]-p[2]+p[3], corr, name)
        close(entropy(q)+entropy(u)-entropy(p), mi, name)
    for _ in range(20):
        U, V = [rot(rng.random()*pi, rng.random()*2*pi) for _ in range(2)]
        for j, k in product(range(2), repeat=2):
            aa, bb = outer(Z[j], Z[k]), outer(V[j], V[k])
            close(mean(m, kron(aa, I)), mean(ra, aa), 'probe A')
            close(mean(m, kron(I, bb)), mean(rb, bb), 'probe B')
            if name in ('independent', 'mixed x pure'):
                close(mean(m, kron(aa, bb)), mean(ra, aa)*mean(rb, bb), 'product')
        blocks = [kron(I, v) for v in V]
        reduced = lin(*[(1, mul(mul(adj(block), m), block)) for block in blocks])
        close(reduced, ra, 'basis-independent trace')
        if name == 'singlet':
            close(joint(m, U, U), A, 'matched axes')
        point = kron(U[0], V[0])
        val = mean(m, proj(point))
        if val.real < -TOL or abs(val.imag) > TOL:
            raise AssertionError(('Born probability', name, val))

# Use distinct, complex marginals. A stray conjugation can pass unnoticed
# on all the real symmetric reductions of the chapter's examples.
u = vec(1/sqrt(15), 2j/sqrt(15), -3/sqrt(15), 1j/sqrt(15))
ra, rb = reduce_pair(proj(u))
close(ra, [[5/15, -1/15], [-1/15, 10/15]], 'coefficient contraction A')
close(rb, [[10/15, 1j/15], [-1j/15, 5/15]], 'coefficient contraction B')
v = vec(1/sqrt(15), 2j/sqrt(15), -3j/sqrt(15), -1/sqrt(15))
va, vb = reduce_pair(proj(v))
close(va, [[5/15, 1j/15], [-1j/15, 10/15]], 'complex contraction A')
close(vb, rb, 'local rotation on A')
close(one_spin_entropy(va), one_spin_entropy(vb), 'pure entropies')
for i, j in product(range(2), repeat=2):
    probe = outer(Z[i], Z[j])
    close(mean(proj(v), kron(probe, I)), mean(va, probe), 'complex probe A')
    close(mean(proj(v), kron(I, probe)), mean(vb, probe), 'complex probe B')

for n in range(1, 12):
    for k in range(1, 12):
        close(-log(exp(-k/n)), k/n, 'rational surprise')
        p, q = n/12, k/12
        close(-log(p*q), -log(p)-log(q), 'surprise additivity')
        x, y = [p, 1-p], [q, 1-q]
        close(entropy([u*v for u, v in product(x,y)]), entropy(x)+entropy(y),
              'independent entropy')

# Further checks. B is the second site, called C in the text.
totals = []
for spin in ([[.5,0],[0,-.5]], outer(z0,z1), outer(z1,z0)):
    total = lin((1, kron(spin, I)), (1, kron(I, spin)))
    totals.append(total)
    close(mul(total, s), vec(0,0,0,0), 'total spin in hbar units')
jz, raise_spin, lower_spin = totals
close(lin((1, proj(z0)), (-1, proj(z1))), [[1, 0], [0, -1]], 'vertical signs')
close(lin((1, outer(z0,z1)), (1, outer(z1,z0))),
      lin((1, proj(plus)), (-1, proj(minus))), 'transverse signs from ladders')
for ket in (b, c):
    close(mul(jz, ket), vec(0,0,0,0), 'vertical cancellation')
    close(mul(raise_spin, ket), a, 'raise opposite spins')
    close(mul(lower_spin, ket), d, 'lower opposite spins')
jx = lin((.5, raise_spin), (.5, lower_spin))
jy = lin((-.5j, raise_spin), (.5j, lower_spin))
for component in [jx, jy]:
    close(mul(component, s), vec(0,0,0,0), 'horizontal spin')
square = lin(*[(1, mul(op, op)) for op in [jx, jy, jz]])
close(mul(square, s), vec(0,0,0,0), 'total spin squared')
diff = [[0, 3+4j], [3-4j, 0]]
for z in (1, 1j):
    test = vec(r, z*r)
    companion = vec(r, -z*r)
    close(mul(adj(test), companion), [[0]], 'companion orthogonal to probe')
    close(lin((1, proj(test)), (1, proj(companion))), I, 'probe basis complete')
close(mean([[1]], [[1]]), 1, 'sole one-dimensional outcome')
close(2*mean(diff, proj(plus)), 6, 'real probe')
close(2*mean(diff, proj(Y[0])), -8, 'imaginary probe')
close(mul(kron(diff, proj(plus)), kron(Y[0], z0)),
      kron(mul(diff, Y[0]), mul(proj(plus), z0)), 'operators on a pair')
close(kron(proj(Y[0]), I), lin(*[(1, proj(kron(Y[0], u))) for u in X]),
      'local projector sum')
derivative_errors = []
curvature_errors = []
for p in [.1, .25, .5, .75, .9]:
    def binary(x):
        return entropy([x, 1-x])
    step = 1e-3
    derivative = (binary(p-2*step)-8*binary(p-step)+8*binary(p+step)
                  -binary(p+2*step))/(12*step)
    curvature = (-binary(p+2*step)+16*binary(p+step)-30*binary(p)
                 +16*binary(p-step)-binary(p-2*step))/(12*step**2)
    derivative_errors.append(abs(derivative-log((1-p)/p)))
    curvature_errors.append(abs(curvature+1/p+1/(1-p)))
    if (derivative_errors[-1] > 1e-8 or curvature_errors[-1] > 2e-7 or binary(p) > L):
        raise AssertionError(('binary derivatives', p, derivative, curvature))
for table in [A, F, C, [0,.25,.75,0], [.5,0,.5,0], [.2,.5,.1,.2]]:
    columns = [table[::2], table[1::2]]
    h_cond = sum(sum(col)*entropy([x/sum(col) for x in col])
                 for col in columns if sum(col) > 0)
    close(h_cond, entropy(table)-entropy(list(map(sum, columns))), 'conditional')
    if table == [.5,0,.5,0]:
        close(list(map(sum, columns)), [1, 0], 'missing column')
        close(h_cond, L, 'missing column')
        close(entropy([sum(table[:2]), sum(table[2:])])-h_cond, 0, 'missing column')
for ket, row in [(a, [.5,.5,.5,.5]), (d, [.5,-.5,-.5,.5])]:
    close([mul(adj(kron(v,w)), ket)[0][0] for v,w in product(X, repeat=2)],
          row, 'phase exercise expansion')
companion = kron([[.75,0], [0,.25]], proj(z1))
close(spectrum(companion, zz, [0,.75,0,.25], 'companion spectrum'), h, 'companion')
ma, mb = reduce_pair(companion)
close(one_spin_entropy(ma)+one_spin_entropy(mb)-h, 0, 'companion information')
for value, places, printed in [
        (log(4), 10, 1.3862943611), (log(3), 10, 1.0986122887),
        (.75*log(3), 10, .8239592165), (log(4)-.75*log(3), 10, .5623351446),
        (one_spin_entropy(ma), 6, .562335), (h, 3, .562),
        (entropy([.5, .5]), 5, .69315), (entropy(F), 5, 1.38629)]:
    close(round(value, places), printed, 'printed decimals')


# Site k denotes bit 2**(k-1). All spectators are in |0>.
amplitudes = {2**(2-1): -r, 2**(7-1): r}


def ring_entropy(kept):
    # Only two nonzero coefficients in the 12-site computational basis.
    mask = sum(2**(k-1) for k in kept)
    indices = sorted({x & mask for x in amplitudes})
    red = [[sum(a*b.conjugate()
                for x, a in amplitudes.items() for y, b in amplitudes.items()
                if x & mask == i and y & mask == j and x & ~mask == y & ~mask)
            for j in indices] for i in indices]
    if len(indices) == 1:
        close(red, [[1]], 'ring spectator')
        return 0
    if {2, 7} <= kept:
        close(red, [[.5, -.5], [-.5, .5]], 'ring coherence')
    else:
        close(red, D, 'ring single active site')
    return one_spin_entropy(red)


# Sum all 256 discarded strings for one diagonal entry, independently
# of the sparse reduction used to compute the three entropies.
visible = (1, 2, 7, 8)
hidden = (3, 4, 5, 6, 9, 10, 11, 12)
mask = sum(1 << (k-1) for k in visible)
terms = []
for bits in product((0, 1), repeat=len(hidden)):
    word = dict(zip(visible, (0, 1, 0, 0)))
    word.update(zip(hidden, bits))
    index = sum(word[k] << (k-1) for k in range(1, 13))
    if index & mask != 2:
        raise AssertionError(('visible bits', index))
    terms.append(abs(amplitudes.get(index, 0))**2)
close(len(terms), 256, 'discarded strings')
close(sum(x > 0 for x in terms), 1, 'nonzero discarded terms')
close(sum(terms), .5, 'ring diagonal')
close([2**2, 2**len(visible)], [4, 16], 'observed dimensions')
close([ring_entropy(kept) for kept in ({1,2}, {7,8}, set(visible))],
      [L, L, 0], 'ring entropies')
for left, expected in [({1, 2}, 2*L), ({1}, 0), ({2}, 2*L)]:
    right = {7, 8}
    close(ring_entropy(left) + ring_entropy(right) - ring_entropy(left | right),
          expected, 'twelve sites')
for alpha in (1, 60, 90, 119, 179):
    beta = 180 - alpha
    close(2*(alpha+beta), 360, 'ring angles')
close([360/12, 2*360/12, 4*360/12, 3*360/12], [30, 60, 120, 90], 'cell angles')
close([12-2*3, 12-2*2], [6, 8], 'hidden sites at 90 and 60 degrees')
close([4*360/12, 180-4*360/12, 12-2*4], [120, 60, 4], 'third arc setting')

# Only the finite arithmetic in the illustration of divergent subtractions.
for n in range(1, 13):
    close(n+n-2*n, 0, 'subtraction')
    close(n+n-(2*n-1), 1, 'subtraction')

# Numerical roundoff in the reference run, for reproducing the calculation
# only. Errors are absolute differences between floating-point evaluations.
# Matching counts 2.27e-13, reconstructed matrix entries 2.48e-16,
# ring diagonal 1.11e-16, ring entropies 3.33e-16 nats, information
# 6.66e-16 nats. These are distinct from experimental uncertainties.
print('Maximum absolute errors by example:')
for label in ('expected matches', 'reconstruction', 'ring diagonal',
              'ring entropies', 'twelve sites', 'missing column', 'subtraction'):
    print(f'  {label}: {max_error[label]:.3g}')
print(f'Overall maximum: {max(max_error.values()):.3g} ({max(max_error, key=max_error.get)})')
print('Separate finite differences: '
      f'first derivative {max(derivative_errors):.3g}, '
      f'second derivative {max(curvature_errors):.3g}.')
print(f'PASS: {checks} scalar comparisons, absolute tolerance {TOL:g}.')
