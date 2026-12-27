"""Chapter 10A. Run with Python 3.10 or later."""
from math import isfinite, sqrt


def check_detectors():
    count = 0

    def check(x, y):
        nonlocal count
        err = abs(x-y)
        if not isfinite(err) or err > 2.e-12:
            raise AssertionError((x, y, err))
        count += 1

    def inner(v, w):
        return sum(x.conjugate()*y for x, y in zip(v, w, strict=True))

    def vector(v, w):
        for x, y in zip(v, w, strict=True):
            check(x, y)

    def unit(n, k):
        return tuple(int(j == k) for j in range(n))

    # Indices are grouped by the neighbor's label. Each block has size two.
    def switch(v, j, k):
        return tuple(v[2*k+r] if i == j else 0
                     for i in range(2) for r in range(2))

    def sign(v):
        return v[:2]+tuple(-x for x in v[2:])

    for r in range(4):
        w = unit(4, r)
        vector(sign(sign(w)), w)
        for j in range(2):
            vector(switch(sign(w), j, j), sign(switch(w, j, j)))
            for k in range(2):
                for l in range(2):
                    for m in range(2):
                        vector(switch(switch(w, l, m), j, k),
                               switch(w, j, m) if k == l else (0,)*4)
    check(switch(sign(unit(4, 2)), 0, 1)[0], -1)
    check(sign(switch(unit(4, 2), 0, 1))[0], 1)
    psi = (sqrt(3)/2, 0, 0, 1/2)
    check(inner(psi, psi), 1)
    projected = (psi[0], 0, psi[2], 0)
    check(inner(projected, projected), 3/4)
    for i in range(2):
        for j in range(2):
            reduced = sum(psi[2*k+i]*psi[2*k+j].conjugate() for k in range(2))
            check(reduced, (3/4, 1/4)[i] if i == j else 0)

    # Input support is contained in the first four levels.
    for j in range(4):
        w = unit(6, j)
        shifted = (0, 0)+w[:-2]
        check(inner(w, shifted), 0)
        check(inner(unit(6, j+2), shifted), 1)
        cut = w[:2]+(0,)*4
        diff = tuple(a-b for a, b in zip(w, cut))
        check(inner(diff, diff), int(j >= 2))
    check(inner(unit(6, 3), (0,)+unit(6, 2)[:-1]), 1)
    check(inner(unit(6, 2), unit(6, 3)[1:]+(0,)), 1)
    vector(tuple(max(-1, min(t, 1)) for t in (-3, 1/2)), (-1, 1/2))
    for k in (0, 1, 2, 3):
        for b in range(-k, k+1):
            d = (k*k-b*b)/(1+k*k)
            approx = sum(d**j for j in range(320))/(1+k*k)
            check(approx, 1/(1+b*b))

    # Cone coordinates in meters. One interval is empty at the tip.
    for t, lo, hi, opp_lo, opp_hi in (
            (0, 0, 1, 1, 4), (.1, .2, .8, 1.2, 3.8),
            (.25, .5, .5, 1.5, 3.5)):
        for s in (-1, 1):
            vt = 2*s*t
            for a, b, low, high in ((0, 1, lo, hi), (1, 4, opp_lo, opp_hi)):
                check(max(a+vt, a-vt), low)
                check(min(b+vt, b-vt), high)
                for j in range(81):
                    r = j/20
                    check(int(low < r < high),
                          int(a < r+vt < b and -b < vt-r < -a))
    check(.8-.2, .6)

    # Spin preparations. The spin-up quotient sees only the first column.
    def act(a, v):
        return tuple(sum(z*x for z, x in zip(row, v)) for row in a)

    def prod(a, b):
        return tuple(zip(*(act(a, v) for v in zip(*b))))

    def star(a):
        return tuple(tuple(z.conjugate() for z in col) for col in zip(*a))

    u = (1, 0)
    d = (0, 1)
    matrices = [((1, 0), (0, 1)), ((0, 0), (0, 1)),
                ((2j, 1), (1-1j, 0)), ((1, 1j), (0, -1))]
    for y in (u, d, (1/sqrt(2), 1j/sqrt(2))):
        p = tuple(tuple(x*z.conjugate() for z in y) for x in y)
        check(inner(y, act(p, y)), 1)
        check((p[0][0]+p[1][1])/2, .5)
    vector(act(matrices[1], u), (0, 0))
    vector(act(matrices[1], d), d)
    for a in matrices:
        for b in matrices:
            first, second = act(a, u), act(b, u)
            h = prod(star(a), b)[0][0]
            check(h, inner(first, second))
            vector(act(prod(a, b), u), act(a, second))
            p, q = inner(first, first), inner(second, second)
            if p == 0:
                check(h, 0)
                continue
            z = h/p
            v = tuple(y-z*x for x, y in zip(first, second))
            check(inner(v, v), q-abs(h)**2/p)
    return count


def check_preparations():
    from math import sqrt, isfinite

    count = 0

    def check(x, y):
        nonlocal count
        error = abs(x-y)
        if not isfinite(error) or error > 2.e-12:
            raise AssertionError((x, y, error))
        count += 1

    def dot(u, v):
        return sum(x.conjugate()*y for x, y in zip(u, v, strict=True))

    def norm(u):
        return sqrt(dot(u, u).real)

    def act(a, v):
        return tuple(sum(x*y for x, y in zip(row, v, strict=True)) for row in a)

    def mean(a, v):
        return dot(v, act(a, v))

    def mul(a, b):
        return tuple(tuple(sum(x*y for x, y in zip(row, col, strict=True))
                           for col in zip(*b)) for row in a)

    def trace_pair(t, a):
        return sum(row[i] for i, row in enumerate(mul(t, a)))

    def diagonal(x, y):
        return ((x, 0), (0, y))

    e, f = (1, 0), (0, 1)
    v = (1/sqrt(2),)*2
    p, q = diagonal(1, 0), diagonal(0, 1)
    # The increasing counter readings, and a common upper bound.
    for i in range(1, 11):
        for j in range(i, 11):
            a, b = 1-2**(-i), 1-2**(-j)
            diff = diagonal(0, b-a)
            check(max(0, norm(act(diff, v))**2-mean(diff, v)), 0)
    check(mean(diagonal(0, 1-2**(-3)), v), 7/16)
    check(mean(q, v), 1/2)
    # The two coordinate projections detect both components at v.
    check(norm(act(p, v)), 1/sqrt(2))
    check(norm(act(q, v)), 1/sqrt(2))
    check(norm(act(q, e)), 0)
    check(norm(act(p, e)), 1)
    # On a list longer than either support the shifts have exact unit norm.
    for n in range(1, 8):
        shifted = (0,)*n+v
        check(dot(v+(0,)*n, shifted), .5 if n == 1 else 0)
        check(norm(shifted), 1)
    # Geometric tail after m tests, and the tail starting at n.
    for m in range(1, 21):
        check(1-sum(2.**(-j) for j in range(1, m+1)), 2.**(-m))
        check(1-sum(2.**(-j) for j in range(1, m)), 2.**(1-m))
        check(2*(2.**(-m-1)+2.**(-m)), 3*2.**(-m))
    for n in range(33):
        s = n/16
        h = 1-1/(1+s)
        check(h, s/(1+s))
        check(min(1, s, h), h)
        if s <= 1:
            check(max(s/2, h), h)
    # Horizontal reading, failed extension and complex reconstruction.
    check(dot(e, e), 1)
    check(dot(e, f), 0)
    check(dot((1, 1), (1, 1)), 2)
    check(norm((1, 1)), sqrt(2))
    for z in (1j, -1j, 1+2j, -3+4j):
        check(z.real-1j*(1j*z).real, z)
        check((z.conjugate()/abs(z))*z, abs(z))
    # Trace-class dual test and invisible off-diagonal perturbations.
    check(trace_pair(p, p), 1)
    for t in (diagonal(3, -1), ((3, 2j), (4, -1))):
        check(trace_pair(t, diagonal(1, -1)), 4)
        check(trace_pair(t, diagonal(-1, 1)), -4)
    # Polarization on arbitrary complex matrices tests the phase sign.
    for a in [p, q, ((1j, 2), (3j, 4)), ((2, -1j), (1, 0))]:
        for left in (e, f, v, (1j, -2)):
            for right in (e, f, v, (2j, 1)):
                total = 0j
                for alpha in (1, 1j, -1, -1j):
                    u = tuple(x+alpha*y for x, y in zip(left, right, strict=True))
                    total += alpha.conjugate()*mean(a, u)/4
                check(total, dot(left, act(a, right)))
    # State on the first coordinate, restricted and full matrix actions.
    move = ((0, 0), (1, 0))
    check(norm(act(q, act(diagonal(1, 2), e))), 0)
    check(norm(act(q, act(move, e))), 1)
    check(norm(act(move, act(q, e))), 0)
    # Equal-prior spin test. Two independent decision probabilities for
    # the two recorded outcomes include the four deterministic rules.
    from fractions import Fraction
    first = diagonal(Fraction(3, 4), Fraction(1, 4))
    second = diagonal(Fraction(1, 2), Fraction(1, 2))
    scores, readings = [], []
    for i in range(9):
        for j in range(9):
            up, down = Fraction(i, 8), Fraction(j, 8)
            test = diagonal(up, down)
            opposite = diagonal(1-up, 1-down)
            centered = diagonal(2*up-1, 2*down-1)
            success = (trace_pair(first, test) + trace_pair(second, opposite))/2
            delta = trace_pair(first, centered)-trace_pair(second, centered)
            check(success, Fraction(1, 2)+delta/4)
            scores.append(success)
            readings.append(delta)
    check(max(readings), Fraction(1, 2))
    check(max(scores), Fraction(5, 8))
    check((trace_pair(first, p)+trace_pair(second, q))/2, max(scores))
    check((trace_pair(first, p)+trace_pair(first, q))/2, Fraction(1, 2))
    for z in (1j,-1j,(3+4j)/5):
        test = diagonal(z, -z)
        reading = trace_pair(first,test) - trace_pair(second,test)
        check((z.conjugate()*reading).real, abs(reading))
    return count


if __name__ == '__main__':
    print("Chapter 10A scalar checks:", check_detectors()+check_preparations())
