"""Chapter 8.4. Two independently prepared pairs. Order A, C, B, D_arc."""
from itertools import product
from math import exp, fsum, log, log1p, sqrt

errors = []
def check(a, b):
    error = abs(a - b)
    assert error < 2e-14, (a, b)
    errors.append(error)

bits = (0, 1)
pairs = list(product(bits, repeat=2))
w = (1/5, 4/5)
def ket(a, c):
    return sqrt(w[a]) if a == c else 0

psi = {(a, c, b, d): ket(a, c)*ket(b, d)
       for a, c, b, d in product(bits, repeat=4)}
M = [[psi[row + col] for col in pairs] for row in pairs]
prob = [[abs(entry)**2 for entry in row] for row in M]
check(fsum(map(sum, prob)), 1)
for i, j in product(range(4), repeat=2):
    expected = w[i//3]*w[j//3] if i in (0, 3) and j in (0, 3) else 0
    check(prob[i][j], expected)

def reduced(site):
    def amplitude(result, hidden):
        key = hidden[:site] + (result,) + hidden[site:]
        return psi[key]
    return [[sum(amplitude(r, h) * amplitude(s, h).conjugate()
                 for h in product(bits, repeat=3))
             for s in bits] for r in bits]

def tensor(X, Y):
    return [[X[r][s]*Y[u][v] for s, v in pairs] for r, u in pairs]

A, C, B, gap = map(reduced, range(4))
P = tensor(A, C)
Q = list(zip(*tensor(B, gap)))
for R in (A, C, B, gap):
    for r, s in pairs:
        check(R[r][s], w[r] if r == s else 0)
for R in (P, Q):
    for i, j in product(range(4), repeat=2):
        check(R[i][j], [1, 4, 4, 16][i]/25 if i == j else 0)

readings = []
law = {-1: 0., 0: 0., 1: 0.}
for i, j in product(range(4), repeat=2):
    if prob[i][j]:
        D = log(Q[j][j]) - log(P[i][i])
        label = (j-i)//3
        check(D, label*2*log(4))
        readings.append((D, prob[i][j]))
        law[label] += prob[i][j]
for k in law:
    check(law[k], (4 if k else 17)/25)

def average(f):
    return fsum(p*f(d) for d, p in readings)

mean = average(lambda d: d)
variance = average(lambda d: (d-mean)**2)
positive = average(lambda d: max(d, 0))
soft = average(lambda d: log1p(exp(d)))
check(mean, 0)
check(max(mean, 0), 0)
check(variance, 32*log(4)**2/25)
check(positive, 8*log(4)/25)
check(soft, (17*log(2)+4*log(17)+4*log(17/16))/25)

# The tensor product of the two normalized pair kets makes each pair pure.
def entropy(R):
    return -fsum(R[i][i]*log(R[i][i]) for i in bits)
info = entropy(A) + entropy(C)
check(info, entropy(B)+entropy(gap))
check(info, 2*log(5)-8*log(4)/5)
check(mean, info-entropy(B)-entropy(gap))
residual = info-soft
def cost(i, j):
    return -log(P[i][i]+Q[j][j])*prob[i][j]
check(residual, fsum(cost(i, j) for i, j in product(range(4), repeat=2)))

# Static leading comparison only, in the units of the example of Section 8.3.
for x in (1/4, 1/2, 3/4):
    m = (12/3)*log(x/(1-x))
    check(max(0, m)-max(0, -m), m)

print("D mean, variance, information, positive mean, smooth mean, residual")
values = [mean, variance, info, positive, soft, residual]
print(*values)
print("PASS", len(errors), "scalar comparisons. Maximum error", max(errors))
