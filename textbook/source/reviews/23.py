"""Numerical checks for Chapter 23. Frequencies in Hz, information in nats."""
from fractions import Fraction as F
from math import asinh, exp, fsum, hypot, log, pi, sin, sinh, sqrt


def light(t, c=24, panels=256):
    """Composite midpoint rule for the graph, not a test for an infinite family."""
    assert c > 0 and 0 <= t <= c / 12
    a = sqrt(1 - 12 * t / c)
    width = (1 - a) / panels
    return (2 * c / 3) * width * fsum(
        asinh(sin(pi * (a + (j + .5) * width) / 2)) for j in range(panels)
    )


def check():
    # The transition center and the two uncertainty components are data.
    center = F("1420405748.4")
    stat, systematic = F("3.4"), F("1.6")
    assert stat**2 + systematic**2 == F("14.12")
    assert round(hypot(stat, systematic), 1) == 3.8
    levels = [0] + [center] * len(range(-1, 2))
    assert [sum(u <= f for u in levels) for f in (0, center)] == [1, 4]

    c = 24
    assert c / 12 == 2 and 2 * c / 3 == 16
    counts = [sum(u <= t for u in [0] + [1] * 80) for t in (0, 1, 2)]
    assert counts == [1, 81, 81]
    v = F(1, 2)
    assert 2*v + 2*v**3/3 == F(13, 12)
    assert 2*v + 8*v**3/9 == F(10, 9)
    assert F(13, 3) < log(81) < F(40, 9)
    y = F(9, 10)
    assert sinh(y) > y + y**3/6 == F(2043, 2000) > 1
    assert F(7, 10)**2 < F(1, 2)
    assert 16 * F(3, 10) * y == F(108, 25) < F(13, 3)
    assert 1 / sqrt(3) < asinh(1 / sqrt(2))
    assert F(64, 3) > F(40, 9)**2
    assert light(0) == 0
    assert light(1) < 108/25 < log(81) < 8/sqrt(3) < light(2)
    # All plotted abscissas, including both endpoints.
    grid = [light(k/100) for k in range(201)]
    assert all(x < y for x, y in zip(grid, grid[1:]))
    assert max(abs(value - light(k/100, panels=2048))
               for k, value in enumerate(grid)) < 2e-5
    excess = [log(1 if k < 100 else 81) - z for k, z in enumerate(grid)]
    assert max(excess) == excess[100] and excess[-1] < 0
    assert sum(u <= 1 for u in [0]+[1]*32) == 33

    def cost(disks, annulus):
        return 1/disks + 5 - (1/annulus + 3)

    a, b = F(1, 10), F(1, 20)
    assert (1/a + 5, 1/a + 3, 1/b + 5) == (15, 13, 25)
    assert cost(a, a) == cost(b, b) == 2
    assert cost(a, 2*a) == 7 and cost(b, a) == 12
    readings = (2, -2)
    assert max(sum(readings)/2, 0) == 0
    assert sum(max(w, 0) for w in readings)/2 == 1
    assert 1 + a == F(11, 10) and a * 1000 == 100
    charge, x = 120, .5
    m = charge * log(x/(1-x)) / 3
    var = -2*charge/3 * (log(x)/(1-x) + log(1-x)/x)
    assert m == 0 and 4*charge/3 == 160
    assert abs(sqrt(var/(2*pi)) - sqrt(160*log(2)/pi)) < 1e-14
    assert round(sqrt(var/(2*pi)), 3) == 5.942
    print("Hydrogen, light thresholds, 201 plot points, cutoffs and tie passed.")


if __name__ == "__main__":
    check()
