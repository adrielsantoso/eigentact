"""Exact linear algebra using fractions."""

from fractions import Fraction


def eliminate(a, b):
    a = [[Fraction(x) for x in row] for row in a]
    b = [Fraction(x) for x in b]
    n = len(a)
    swaps = 0

    for c in range(n):
        r = c
        while r < n and a[r][c] == 0:
            r += 1
        if r == n:
            continue
        if r != c:
            a[r], a[c] = a[c], a[r]
            b[r], b[c] = b[c], b[r]
            swaps += 1

        for i in range(c + 1, n):
            m = a[i][c] / a[c][c]
            for j in range(len(a[c])):
                a[i][j] -= m * a[c][j]
            b[i] -= m * b[c]

    return a, b, swaps


def solve(a, b):
    a, b, _ = eliminate(a, b)
    n = len(a)
    u = [Fraction(0)] * n

    for i in reversed(range(n)):
        if a[i][i] == 0:
            raise ValueError("The determinant of the matrix is zero.")
        else:
            known = sum(a[i][j] * u[j] for j in range(i + 1, n))
            u[i] = (b[i] - known) / a[i][i]

    return u


def det(a):
    n = len(a)
    a, _, swaps = eliminate(a, [0] * n)

    d = (-1) ** swaps
    for i in range(n):
        d *= a[i][i]

    return d


def multiply(a, b):
    u = [[Fraction(0) for _ in range(len(b[0]))] for _ in range(len(a))]

    for i in range(len(a)):
        for j in range(len(a[0])):
            for k in range(len(b[0])):
                u[i][k] += a[i][j] * b[j][k]

    return u


def null_space(a):
    a = [[Fraction(x) for x in row] for row in a]
    rows, cols = len(a), len(a[0])
    pivots = []
    top = 0

    for c in range(cols):
        r = top
        while r < rows and a[r][c] == 0:
            r += 1
        if r == rows:
            continue
        a[top], a[r] = a[r], a[top]
        p = a[top][c]
        a[top] = [x / p for x in a[top]]

        for i in range(rows):
            if i != top:
                m = a[i][c]
                a[i] = [x - m * y for x, y in zip(a[i], a[top])]

        pivots.append(c)
        top += 1

    free = [c for c in range(cols) if c not in pivots]

    shapes = []

    for f in free:
        u = [Fraction(0)] * cols
        u[f] = Fraction(1)
        for row, c in enumerate(pivots):
            u[c] = -a[row][f]
        shapes.append(u)

    return shapes
