"""Soft pad model: seven points joined by springs."""

SPRINGS = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6),
           (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (1, 6)]

def stiffness(base=1):
    K = [[0] * 7 for _ in range(7)]

    for i, j in SPRINGS:
        K[i][i] += 1
        K[j][j] += 1
        K[i][j] -= 1
        K[j][i] -= 1

    for i in range(7):
        K[i][i] += base
        
    return K
