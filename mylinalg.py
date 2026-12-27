"""Exact linear algebra, written by hand"""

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
