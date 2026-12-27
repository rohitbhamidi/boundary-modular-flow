"""Chapter 32. Python 3.10+ and NumPy. No input files.

Run all checks, or call one function from the last seven lines.
The finite spin scan and the Slater sums use the most memory.
For a small machine, set the BLAS thread count to one before starting.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import acosh, cosh, gcd, lcm, log, pi, sin, cos, sqrt
import numpy as np

def check(x, y, tol=1e-11):
    assert np.max(np.abs(np.subtract(x, y))) < tol, (x, y)

def H(weights):
    p = weights[weights > 0]
    return -p @ np.log(p)

def wedge():
    # Horizontal position x and height z. Multiply the lapse by z
    # before comparing the two expressions, including at z = 0.
    for a, b, c, d in [(0, 1, 2, 3), (-2, .3, .7, 4)]:
        w = (b-a)*(d-c)/((c-a)*(d-b))
        v = 1-w
        x, z = np.meshgrid(np.linspace(a-1, d+1, 121),
                           np.linspace(0, d-a, 97))
        def f(l, r):
            return ((x-l)*(r-x)-z*z)/(r-l)
        def g(l, r):
            return np.maximum(f(l, r), 0)
        total = (w*(g(a, b)+g(c, d)) + v*(g(a, d)+g(b, c))
                 - g(a, c) - g(b, d))
        cap = np.minimum.reduce([v*f(a, d), -v*f(b, c),
                                 -w*f(a, b), -w*f(c, d)])
        check(total, np.maximum(0, cap))
        check(total[0], 0)
        assert total.max() > 0
    # Chiral displacements of alternate quarter marks, one chirality fixed.
    def cross(t):
        p = [i*pi/2 + (-1)**i*t for i in range(4)]
        def length(i, j):
            return sin((p[j]-p[i])/2)
        return length(0, 1)*length(2, 3)/length(0, 2)/length(1, 3)
    def excess(t):
        w = cross(t)
        return -log(sqrt(w/2)+sqrt((1-w)/2))
    h = .0001
    slope = (cross(h)-cross(-h))/(2*h)
    second = (excess(h)+excess(-h)-2*excess(0))/h**2
    check(slope, -1, 1e-7)
    check(second, 1, 1e-7)
    print("Quarter marks, slope and Hessian", slope, second)
    # Scalar mass term with unit field and vanishing gradients.
    for delta in [1.5, 2, 3]:
        print("Dimension and energy density", delta, delta*(delta-2)/2)

def vertices():
    # Units (1/2, sqrt(3)/2). Count ordered transitions.
    shell = [(2, 0), (-2, 0)] + list(product([-1, 1], repeat=2))
    n = Counter((a-c, b-d) for (a, b), (c, d) in product(shell, repeat=2))
    assert {Q(i*i+3*j*j, 4) for i, j in n} == {0, 1, 3, 4}
    assert all(n[k] == 2 for k in shell)
    v = sum(n[k] for k in shell) / sqrt(6)**3
    check(v, sqrt(2/3))
    # Gauss quadrature of the cubic kernel on the two real axes.
    nodes, weights = np.polynomial.legendre.leggauss(480)
    u = 5*nodes[:, None]
    t = u.T
    def g(x):
        return (.5/np.sin(pi*(1/3-1j*x)))**2
    a = (2*pi/3)*25*weights @ (g(u)*g(t)*g(-u-t)) @ weights
    check(a, 1/(24*pi))
    def reading(j):
        return 2*2**j - .5 - .75*(1+3**j)
    assert reading(2) == 0 and reading(3) == -5.5
    check((-11/2)*1.5, -33/4)
    k = v**4*a.real
    check(k, 1/(54*pi))
    check(1.5*reading(3)*k, -11/(72*pi))
    print("Cubic kernel, entropy, excess", a.real, k, 1.5*reading(3)*k)

    def arc(x):
        s, p = sin(x), cos(x)
        h = 6*(1-x*p/s)-3*pi*s*(.5-p/(1+p))-3*pi*s**3/8
        # Independent integral with the substitution u = sin t.
        t = pi*nodes/2
        integrand = 3*s*s*np.sin(t)**2*np.cos(t)/(1+s*np.cos(t))
        check(h, pi/2*weights @ (integrand-s**3*np.cos(t)**4))
        return h
    check(arc(pi/2)-arc(pi/4), 3*pi/32*(25*sqrt(2)-36))
    for g in [pi/2, pi/4]:
        bracket = arc(g)+arc(pi/2)-arc(g/2)-arc((pi-g)/2)
        print("g, bracket and coefficient", g, bracket, 1.5*bracket)

def resolvents():
    # A noncommuting pure perturbation of a faithful reference.
    p = np.array([.1, .3, .6])
    u = np.array([1, 1j, 1])/sqrt(3)
    Y = np.outer(u, u.conj())-np.diag(p)
    x, w = np.polynomial.legendre.leggauss(128)
    t = (1+x)/(1-x)
    r = 1/np.sqrt(t[:, None]+p)
    lam = np.linalg.eigvalsh(r[:, :, None]*Y*r[:, None, :])
    def q(j):
        return (2*w/(1-x)**2) @ np.sum(lam**j, axis=1)
    d = -abs(u)**2 @ np.log(p)
    rem = d - q(2)/2 + q(3)/3
    assert 0 < rem < q(4)
    print("Relative entropy and remainder", d, rem)
    pair = p[:, None]*p
    W = Y/np.sqrt(pair)
    def moment(n):
        z = np.linalg.eigvalsh(W*pair**(.5/n))
        return sum(z**n)
    assert q(4) <= moment(4)/3 and q(2) <= moment(2)
    for shifts in product([-.5, 0, 1], repeat=3):
        A = np.eye(3)
        for h in shifts:
            A = A @ np.diag(p**(1/3-1j*h)) @ W
        assert abs(np.trace(A))**2 < moment(2)*moment(4)

def sector(L, N):
    # Equal amplitudes on a cyclic orbit. Each basis vector has norm one.
    words = np.arange(1 << L)
    words = words[sum((words >> i) & 1 for i in range(L)) == N]
    rot = least = words
    for i in range(L-1):
        rot = ((rot << 1) & ((1 << L)-1)) | (rot >> (L-1))
        least = np.minimum(least, rot)
    reps, index, sizes = np.unique(least, return_inverse=True,
                                   return_counts=True)
    index = index.ravel()
    address = np.full(1 << L, -1)
    address[words] = index
    links = []
    for i in range(L):
        j = (i+1) % L
        unequal = ((reps >> i) ^ (reps >> j)) & 1
        target = reps ^ (1 << i) ^ (1 << j)
        links.append(np.where(unequal, address[target], -1))
    links = np.array(links)
    bond, row = np.nonzero(links >= 0)
    col = links[bond, row]
    hopping = -.5*np.sqrt(sizes[row]/sizes[col])
    diag = L/4-np.bincount(row, minlength=len(reps))/2

    def ground(D):
        def act(u):
            hops = np.bincount(row, hopping*u[col], minlength=len(reps))
            return D*diag*u+hops
        # Lanczos with reorthogonalization. Check the full residual.
        v = np.sqrt(sizes/len(words))
        basis = np.empty((120, len(v)))
        alpha, beta = [], []
        for k in range(120):
            basis[k] = v
            T = basis[:k+1]
            y = act(v)
            alpha.append(v@y)
            if k % 4 == 3:
                block = np.diag(alpha)+np.diag(beta, 1)+np.diag(beta, -1)
                energies, vectors = np.linalg.eigh(block)
                z = vectors[:, 0] @ T
                if np.linalg.norm(act(z)-energies[0]*z) < 1e-12:
                    break
            y -= (T@y) @ T
            y -= (T@y) @ T
            beta.append(np.linalg.norm(y))
            v = y/beta[-1]
        else:
            raise ArithmeticError("Lanczos residual too large")
        psi = np.zeros(1 << L)
        psi[words] = (np.sign(z.sum())*z/np.sqrt(sizes))[index]
        return psi
    return ground

def verify(L, N, D, psi):
    # Recompute H psi on each original bit string.
    x = np.arange(1 << L)
    action = np.zeros_like(psi)
    for i in range(L):
        j = (i+1) % L
        a, b = (x >> i) & 1, (x >> j) & 1
        action += D*(a-.5)*(b-.5)*psi
        flip = x ^ (1 << i) ^ (1 << j)
        action -= .5*(a != b)*psi[flip]
    mask = sum((x >> i) & 1 for i in range(L)) == N
    energy = psi @ action
    error = np.linalg.norm(action-energy*psi)
    small = psi[mask].min()
    assert small > 0 and not psi[~mask].any() and error < 1e-10
    print("L, N, D, energy, residual, least occupied amplitude")
    print(L, N, D, energy, error, small)

def blocks(v, L):
    ent = {}
    for j in range(2, 1+L//2):
        A = v.reshape(1 << j, -1)
        ent[j] = ent[L-j] = H(np.linalg.eigvalsh(A @ A.T))
    return ent

def excess(s, lengths):
    a, b, c, d = lengths
    return 3*(s[a+b]+s[b+c])-np.logaddexp(3*(s[a]+s[c]), 3*(s[b]+s[d]))

def spin():
    check((-.211005-.011118)/6, -.03702, 5e-6)
    lower = np.array([[0, 1], [0, 0]])
    assert not (lower @ lower).any()
    assert np.kron(lower, lower)[0, 3] == 1
    for L in (12, 16, 20):
        mid = sector(L, L//2)
        up = sector(L, L//2+1)
        cuts = [(a, b-a, c-b, L-c) for a, b, c in
                combinations(range(2, L-1), 3) if b-a >= 2 and c-b >= 2]
        assert len(cuts) == {12:35, 16:165, 20:455}[L]
        equal = (L//4,)*4
        print("L, cuts, D, min, max, equal quarters, adjacent lowering")
        for D in [-.7, -.4, -.2, 0, .2, .4, .7, .9]:
            base, high = mid(D), up(D)
            pair = (high+high[::-1])/sqrt(2)
            ref, s = blocks(base, L), blocks(pair, L)
            values = [excess(s, c)-excess(ref, c) for c in cuts]
            val = values[cuts.index(equal)]
            print(L, len(cuts), D, min(values), max(values), val,
                  pair[3::4] @ pair[::4])
            if D:
                assert all(z*D > 0 for z in values)
            elif L == 20:
                assert min(values) < 0 < max(values)
            if D == 0:
                single = blocks((base+high)/sqrt(2), L)
                print("Single raw and ground", excess(single, equal),
                      excess(ref, equal))
            if L == 16 and D == .9:
                verify(L, 8, D, base)
                verify(L, 9, D, high)
                verify(L, 7, D, high[::-1])
                raw, back = excess(s, equal), excess(ref, equal)
                print("Raw, ground, difference", raw, back, raw-back)
                check(raw, .46174044965, 1e-9)
                check(back, .0103544142, 1e-9)
                check(val, .45139, .000005)

def paired(L, outside):
    # Full matrices are orthogonal. For each parity block and each
    # restricted singular value z, the outer block gives u^2 = 1-z^2.
    def block(m):
        result = 0
        for parity in [0, 1]:
            rows = np.arange(parity, m, 2)
            cols = np.arange(m, L) if outside else np.arange(m)
            cols = cols[cols % 2 != parity]
            r = rows[:, None]-cols
            angle = r*pi/L
            G = (2/L)*np.where(r % 4 == 1, 1, -1)/np.sin(angle)
            P = G*(np.cos(angle)+np.sin(angle))
            def entropy(M):
                w = np.linalg.svd(M, compute_uv=False).clip(0, 1)
                if outside:
                    q = w*w/(2*(1+np.sqrt(1-w*w)))
                else:
                    q = (1-w)/2
                return H(q)-(1-q) @ np.log1p(-q)
            result += entropy(P)-entropy(G)
        return result
    return 6*(block(L//2)-block(L//4))

def orbitals(L, N):
    # Real standing waves for the N consecutive occupied momenta.
    theta = 2*pi*np.arange(L)/L
    basis = [np.ones(L)/sqrt(L)] if N % 2 else []
    for r in range(1 + N % 2, N, 2):
        angle = r*theta/2
        basis += [sqrt(2/L)*np.cos(angle), sqrt(2/L)*np.sin(angle)]
    A = np.array(basis).T
    check(A.T @ A, np.eye(N))
    return A

def split(L, N, m, cap):
    V = orbitals(L, N)
    _, _, R = np.linalg.svd(V[:m], full_matrices=True)
    A, B = np.split(V @ R.T, [m])
    a, b = np.linalg.norm(A, axis=0), np.linalg.norm(B, axis=0)
    # Append a left orbital past every earlier right orbital.
    terms = [(1., (), ())]
    for k in range(N):
        new = []
        for w, i, j in terms:
            if a[k] > 1e-12:
                new.append((w*a[k]*(-1)**len(j), i+(k,), j))
            if b[k] > 1e-12:
                new.append((w*b[k], i, j+(k,)))
        terms = sorted(new, key=lambda t: -abs(t[0]))[:cap]
    return terms, A/np.maximum(a, 1e-30), B/np.maximum(b, 1e-30)

def overlaps(X, Y, side):
    # Exterior products of different particle numbers are orthogonal.
    U = X[side].T @ Y[side]
    A = [t[side] for t in X[0]]
    B = [t[side] for t in Y[0]]
    M = np.zeros((len(A), len(B)))
    for n in sorted(set(map(len, A)) & set(map(len, B))):
        left = [k for k, a in enumerate(A) if len(a) == n]
        right = [k for k, b in enumerate(B) if len(b) == n]
        if n == 0:
            M[np.ix_(left, right)] = 1
            continue
        I = np.array([A[k] for k in left])
        J = np.array([B[k] for k in right])
        # Limit the memory used by the simultaneous determinants.
        step = max(1, 1000000//(n*n*len(right)))
        for k in range(0, len(I), step):
            block = U[I[k:k+step, None, :, None], J[None, :, None, :]]
            M[np.ix_(left[k:k+step], right)] = np.linalg.det(block)
    p, q = M.shape
    return np.block([[np.eye(p), M], [M.T, np.eye(q)]])

def single(L, cap=800):
    # Spin reversal replaces N+1 by N-1, keeping the half-filled state.
    def at(m):
        N = L//2
        X, Y = split(L, N, m, cap), split(L, N-1, m, cap)
        miss = max(1-sum(w*w for w, _, _ in t[0]) for t in (X, Y))
        w = np.array([w for w, _, _ in X[0]+Y[0]])/sqrt(2)
        w /= np.linalg.norm(w)
        # If R* R is the left Gram, the reduced state is R w G_B w R*.
        lam, V = np.linalg.eigh(overlaps(X, Y, 1))
        assert lam.min() > -1e-8
        Rw = np.sqrt(lam.clip(0))[:, None]*V.T*w
        ev = np.linalg.eigvalsh(Rw @ overlaps(X, Y, 2) @ Rw.T)
        assert ev.min() > -1e-8 and abs(ev.sum()-1) < 1e-8
        base = orbitals(L, N)[:m]
        q = np.linalg.eigvalsh(base @ base.T).clip(0, 1)
        return H(ev)-H(q)-H(1-q), miss
    x, a = at(L//4)
    y, b = at(L//2)
    return 6*(y-x), max(a, b)

def free():
    # Compare the small rings with the full spin calculation.
    for L in [12, 16, 20, 32, 48, 64, 96, 128, 512, 2048]:
        direct, other = paired(L, False), paired(L, True)
        check(direct, other, 1e-10)
        if L <= 20:
            check(direct, {12:-.069897, 16:.001336, 20:-.024840}[L], 1e-6)
        print("Paired, inner and outer", L, direct, other)
    fits = []
    for L in [12, 16, 20, 32, 40, 48, 64, 96, 128]:
        value, mass = single(L)
        print("Single, difference and largest discarded mass", L, value, mass)
        if L >= 40:
            fits.append((L, value))
    sizes, y = np.array(fits).T
    for r in [1., 1.5, 2.]:
        A = np.column_stack([np.ones_like(sizes), sizes**(-r)])
        intercept, slope = np.linalg.lstsq(A, y, rcond=None)[0]
        print("Fit, power and intercept", r, intercept)
    low, m = single(128, 600)
    high, n = single(128, 1000)
    print("Change at 128 sites, discarded masses", high-low, m, n)

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def responses(t):
    # With rational t every calculation stays rational. The omitted
    # height factor is positive and constant within each crossing row.
    pairs = list(combinations(range(len(t)), 2))
    forms, sources = [], []
    for i, j, k, l in combinations(range(len(t)), 4):
        a, b, c, d = t[i], t[j], t[k], t[l]
        w = (b-a)*(d-c)/((c-a)*(d-b))
        f = {(i, k):1, (j, l):1, (i, j):-w, (k, l):-w,
             (i, l):w-1, (j, k):w-1}
        forms.append([f.get(pair, 0) for pair in pairs])
        x = (b*d-a*c)/(b+d-a-c)
        q = x*(b+d)-b*d
        assert q > x*x
        def response(u, v):
            return min(0, q-x*(u+v)+u*v)/(v-u)
        sources.append([response(t[u], t[v]) for u, v in pairs])
    return pairs, forms, sources

def pentagons():
    z = np.array([.3, .4, .5, .2, .3])
    def near(s):
        return np.roll(s, 1)*np.roll(s, -1)
    factors = 2/(z+np.sqrt(z*z+4*near(z)))
    f = factors.min()
    p = np.roll(z, 2-factors.argmin())
    q = f*p
    q[0], q[4] = (1-q[1])/q[2], (1-q[3])/q[2]
    assert (q >= p).all()
    check(q+near(q), 1)
    print("Original sides, enlargement, final sides", p, f, q)
    print("Shortenings", 2*np.log(q/p))
    R = 100
    T = 300*R
    r0 = R+acosh(cosh(R)/.99)
    assert 200 < r0 < 201 and .95**2+1/(.99*cosh(2))**2 < 1
    print("Trough position and saving", r0, .02*(T-1)-2*r0)
    # The intersection of diagonals 13 and 25 is the second row.
    phi = (1+sqrt(5))/2
    regular = np.tan(np.arange(-2, 3)*pi/5)
    irregular = list(map(Q, [0, 1, 2, 3, 11]))
    for t in [regular, irregular]:
        _, f, s = responses(t)
        v = [dot(y, s[1]) for y in reversed(f)]
        if t is regular:
            check(np.array(v)/max(v), [0, 0, 1/phi, 1, 1/phi])
            check(v[3]/sum(v), 1/sqrt(5))
        else:
            assert v == [Q(11*j, 600) for j in [0, 0, 16, 27, 15]]
            assert v[3]/sum(v) == Q(27, 58) > 1/sqrt(5)
            assert v[3]/(v[2]+v[4]) == Q(27, 31) > phi/2
        print("Fractions by omitted label", [float(y/sum(v)) for y in v])
    q = Q(1)
    for a, b, h in [(q, q, -q/2), (q/3, q*4, -q)]:
        A = 1+a
        B = A+a*b
        C = B+b+h
        k = A/a
        U, V = k*(1-1/B), k*(1-1/C)
        new = k-V-(V-U)/(U-1)
        assert (U-1)*new == -k*h/(B*C) > 0

def primitive(v):
    den = lcm(*(x.denominator for x in v))
    row = [int(x*den) for x in v]
    factor = gcd(*row)
    return tuple(x//factor for x in row)

def independent(A):
    # Return the indices of the first independent rows.
    pivots = {}
    chosen = []
    for i, a in enumerate(A):
        row = list(map(Q, a))
        for j, b in sorted(pivots.items()):
            if row[j]:
                row = [x-row[j]*y for x, y in zip(row, b)]
        if any(row):
            j = next(k for k, x in enumerate(row) if x)
            pivots[j] = [x/row[j] for x in row]
            chosen.append(i)
    return chosen

def inverse(A):
    d = len(A)
    T = [list(map(Q, a))+[Q(i == j) for j in range(d)]
         for i, a in enumerate(A)]
    for j in range(d):
        k = next(i for i in range(j, d) if T[i][j])
        T[j], T[k] = T[k], T[j]
        T[j] = [x/T[j][j] for x in T[j]]
        for i in range(d):
            if i != j and T[i][j]:
                T[i] = [x-T[i][j]*y for x, y in zip(T[i], T[j])]
    return {primitive(c) for c in zip(*(row[d:] for row in T))}

def census(t):
    pairs, f, s = responses(list(map(Q, t)))
    d = (len(t)-2)*(len(t)-3)//2
    # The first d quartets all begin with the first two marks.
    A = [primitive([dot(row, x) for row in f[:d]]) for x in s]
    start = independent(A)
    assert len(start) == d and min(map(min, A)) >= 0
    old = [A[i] for i in start]
    rays = inverse(old)
    for i, row in enumerate(A):
        if i in start:
            continue
        val = {u: dot(u, row) for u in rays}
        active = {u: {k for k, a in enumerate(old) if not dot(u, a)}
                  for u in rays}
        pos = [u for u in rays if val[u] > 0]
        neg = [u for u in rays if val[u] < 0]
        new = rays.difference(neg)
        for p, n in product(pos, neg):
            common = active[p] & active[n]
            if len(common) < d-2:
                continue
            if sum(common <= a for a in active.values()) > 2:
                continue
            new.add(primitive([val[p]*y-val[n]*x for x, y in zip(p, n)]))
        old.append(row)
        rays = new

    counts = Counter()
    profiles = Counter()
    extra = []
    for u in sorted(rays):
        assert min(dot(a, u) for a in A) >= 0
        zero = [a for a in A if dot(a, u) == 0]
        assert len(independent(zero)) == d-1
        law = [dot(u, col) for col in zip(*f[:d])]
        used = {i for e, x in zip(pairs, law) if x for i in e}
        counts[len(used)] += 1
        if len(used) > 4:
            extra.append(law)
            if len(used) == len(t):
                profiles[len(zero)] += 1
    print("Marks, support counts, active counts for full support")
    print(t, sorted(counts.items()), sorted(profiles.items()))
    if len(t) == 7:
        assert profiles == {9:12, 10:40, 11:60, 12:38, 13:27, 14:9, 15:6}
    if extra:
        # Move a small rational distance off an extra supporting plane.
        v = extra[0]
        on = [a for a in s if not dot(a, v)]
        p = [sum(col) for col in zip(*on)]
        scale = min(dot(p, row) for row in f)
        step = scale/(2*max(abs(dot(v, row)) for row in f))
        z = [x-step*y for x, y in zip(p, v)]
        assert dot(z, v) < 0 < min(dot(z, row) for row in f)
    return counts

def polygons():
    assert census([0, 1, 2, 3, 11]) == {4:5}
    assert census([-3, -2, -1, 2, 3, 6]) == {4:15, 6:4}
    assert census([-3, -2, -1, 2, 3, 7]) == {4:15, 6:9}
    marks = [0, 1, 3, 6, 11, 19, 31]
    assert census(marks) == {4:35, 6:63, 7:192}

# Sparse integer polynomials in a, b, h. Each key is an exponent triple.
class Poly(dict):
    @staticmethod
    def lift(x):
        if isinstance(x, Poly):
            return x
        return Poly({(0, 0, 0):x}) if x else Poly()

    def __add__(self, other):
        z = Poly(self)
        for k, c in Poly.lift(other).items():
            z[k] = z.get(k, 0)+c
            if not z[k]:
                del z[k]
        return z

    __radd__ = __add__

    def __neg__(self):
        return Poly({k:-c for k, c in self.items()})

    def __sub__(self, other):
        return self+(-other)

    def __rsub__(self, other):
        return other+(-self)

    def __mul__(self, other):
        z = Poly()
        for (i, j, k), c in self.items():
            for (r, s, t), v in Poly.lift(other).items():
                key = i+r, j+s, k+t
                z[key] = z.get(key, 0)+c*v
        return Poly({k:c for k, c in z.items() if c})

    __rmul__ = __mul__

    def sign(self):
        if not self:
            return 0
        if min(self.values()) > 0:
            return 1
        if max(self.values()) < 0:
            return -1
        return 2   # Both signs occur. No conclusion.

    def negative_part(self):
        sign = self.sign()
        assert sign != 2
        return self if sign == -1 else Poly()

def crossing_matrix(n, concurrent):
    one = Poly.lift(1)
    a, b, h = [Poly({key:1}) for key in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]]
    t = [None, Poly(), one, 1+a, 1+a+a*b]
    if n == 6:
        t.append(t[-1]+b+(0 if concurrent else h))
    columns = list(combinations(range(2, n), 2))
    Y = []
    for i, j, k, l in combinations(range(n), 4):
        if i == 0:              # first mark at infinity
            m, x = one, t[k]
        else:
            m = t[j]+t[l]-t[i]-t[k]
            x = t[j]*t[l]-t[i]*t[k]
        assert m.sign() == 1
        q = x*(t[j]+t[l])-m*t[j]*t[l]
        def edge(i, j):
            u, v = t[i], t[j]
            first = (q-x*(u+v)+m*u*v).negative_part()
            ends = (x-m*u).negative_part()+(x-m*v).negative_part()
            return first-(v-u)*ends
        row = [edge(1, i)+edge(i, j)-edge(1, j) for i, j in columns]
        assert all(max(k) <= 3 for entry in row for k in entry)
        Y.append(row)
    return Y

def sign_table(n, concurrent):
    Y = crossing_matrix(n, concurrent)
    rows, d = range(len(Y)), len(Y[0])
    # Laplace expansion in the last column. Only the preceding level
    # is needed for each successive size of minor.
    B = {():Poly.lift(1)}
    for size in range(1, d+1):
        C = {}
        for I in combinations(rows, size):
            b = Poly()
            for j, i in enumerate(I):
                term = Y[i][size-1]*B[I[:j]+I[j+1:]]
                b += term if (size+j) % 2 else -term
            C[I] = b
        B = C
    signs = {I:b.sign() for I, b in B.items()}
    counts = Counter(signs.values())
    facets = set()
    rejected = dependent = supporting = 0
    for I in combinations(rows, d-1):
        zero = set(I)
        cert = set()
        for j in rows:
            if j in I:
                continue
            sign = signs[tuple(sorted(I+(j,)))]
            if sign == 0:
                zero.add(j)
            elif sign == 2:
                cert.add(2)
            else:
                cert.add(sign*(-1)**sum(i > j for i in I))
        if {-1, 1} <= cert:
            rejected += 1
        elif not cert:
            dependent += 1
        else:
            assert 2 not in cert
            supporting += 1
            facets.add(frozenset(zero))
    stats = (counts[1], counts[-1], counts[0], counts[2],
             rejected, dependent, supporting, len(facets))
    print("Marks, concurrence, minor and support counts", n, concurrent, stats)
    return stats

def signs():
    assert sign_table(5, False) == (0, 10, 0, 0, 5, 0, 5, 5)
    assert sign_table(6, False) == (2033, 1381, 1561, 30, 1905, 276, 822, 24)
    assert sign_table(6, True) == (1361, 923, 2715, 6, 1434, 954, 615, 19)

def polygon_supplement():
    # Numerical tables of §32.5, with exact integer or rational arithmetic.
    t = [0, 1, 2, 3, 11]
    nums = [22-11*(u+v)+10*u*v for u,v in combinations(t,2)]
    assert nums == [11,0,-11,-99,9,8,0,27,99,198]
    assert Q(11,5)-Q(11,10)**2 == Q(99,100)
    def w(x):
        a,b,c,d=x
        return Q((b-a)*(d-c),(c-a)*(d-b))
    assert list(map(w, combinations(t,4)))[::-1] == [Q(4,9),Q(16,27),Q(4,15),Q(9,20),Q(1,4)]
    assert Q(27,58) > 0 and 27**2*5 > 58**2 and 27*6 > 5*31 and 7**2 > 5*9
    # Same determinant recursion as the all-shapes check, but now on
    # evaluated rows to identify exactly which planes belong to quartets.
    for n, conc, extra in [(5,False,{}),(6,True,{6:1,9:3}),(6,False,{5:3,6:6})]:
        Y = [[sum(x.values()) for x in row] for row in crossing_matrix(n,conc)]
        d = len(Y[0])
        if n == 5:
            assert Y == [[-1,-1,0],[-1,-2,-1],[0,-1,-2],[0,0,-1],[-1,0,0]]
        rows = range(len(Y))
        B = {():1}
        for k in range(1,d+1):
            B = {I:sum((-1)**(j+k+1)*Y[i][k-1]*B[I[:j]+I[j+1:]]
                       for j,i in enumerate(I)) for I in combinations(rows,k)}
            if n == 5 and k == 2:
                assert B[(0,1)] == 1
        facets = set()
        for I in combinations(rows,d-1):
            E = [0 if j in I else B[tuple(sorted(I+(j,)))] * (-1)**sum(i>j for i in I)
                 for j in rows]
            if min(E)==0<max(E) or min(E)<0==max(E):
                facets.add(frozenset(i for i in rows if E[i]==0))
        marks = [None,0,1,2,3,4 if conc else 5][:n]
        def distance(i,j):
            return 1 if i==0 else marks[j]-marks[i]
        cols = list(combinations(range(2,n),2))
        S = [{p:Q(y,distance(*p)) for p,y in zip(cols,row)} for row in Y]
        quartet_planes = set()
        for i,j,k,l in combinations(range(n),4):
            share = Q(distance(i,j)*distance(k,l),distance(i,k)*distance(j,l))
            values = [s.get((i,k),0)+s.get((j,l),0)
                      -share*(s.get((i,j),0)+s.get((k,l),0))
                      -(1-share)*(s.get((i,l),0)+s.get((j,k),0)) for s in S]
            assert min(values)==0<max(values)
            quartet_planes.add(frozenset(r for r in rows if values[r]==0))
        assert len(quartet_planes)==len(Y) and quartet_planes <= facets
        assert Counter(map(len,facets-quartet_planes)) == extra
    # First crossing of the seven finite marks, then the two exercise cases.
    x = Q(1*6-0*3,1+6-0-3)
    assert (x,7*x-6)==(Q(3,2),Q(9,2))
    for t6 in [6,7]:
        t = [-3,-2,-1,2,3,t6]
        x=Q(t[1]*t[4]-t[0]*t[3],t[1]+t[4]-t[0]-t[3])
        q=x*(t[0]+t[3])-t[0]*t[3]
        assert x==0 and q==6
        assert (q==x*(t[2]+t[5])-t[2]*t[5]) == (t6==6)
    print('Pentagon entries, quartet planes, residual multiplicities and exercise pass.')

def check_excursion_and_balance():
    R = 100
    T = 300*R
    r0 = R+acosh(cosh(R)/.99)
    assert T-1 == 29999 and 70*R == 7000
    assert 1.9*(r0-5) > 3.7*R
    check(r0,200.01005034,5e-9)
    check(.02*(T-1)-2*r0,199.95989933,5e-9)
    for m in range(2,32):
        assert 140*(m-1)-(m+2)-6*m == 133*m-142 > 0
    phi = (1+sqrt(5))/2
    u = 1/phi
    r = np.exp(4j*pi/5)
    check(r+r**-1,-phi)
    check(r**3+r**2,u)
    def excess(a,b):
        return np.array([b[(k+1)%5]+b[(k+2)%5]-u**2*(a[(k+1)%5]+a[(k+3)%5])
                         -u*(b[(k+4)%5]+a[(k+2)%5]) for k in range(5)])
    for e in np.eye(10):
        P = excess(e[:5],e[5:])
        check(P @ (r**np.arange(5)),0)
        check(P,phi/2*(np.roll(P,1)+np.roll(P,-1))
                  -u/2*(np.roll(P,2)+np.roll(P,-2)))
    P = excess([0,0,-phi,0,0],np.zeros(5))
    check(P,[1,u,0,0,u])
    check(P[0]/sum(P),1/sqrt(5))
    check(P[0]/(P[1]+P[-1]),phi/2)
    print('Excursion, ten independent directions and equality example pass.')

if __name__ == "__main__":
    wedge()
    vertices()
    resolvents()
    spin()
    free()
    pentagons()
    polygons()
    signs()
    polygon_supplement()
    check_excursion_and_balance()
