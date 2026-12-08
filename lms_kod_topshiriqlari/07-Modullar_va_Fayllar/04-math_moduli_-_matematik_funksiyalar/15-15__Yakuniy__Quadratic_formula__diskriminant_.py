import math

a, b, c = map(float, input().split())
D = b * b - 4 * a * c
if D < 0:
    print('NO')
elif D == 0:
    x = -b / (2 * a)
    print('%.4f' % x)
else:
    r = math.sqrt(D)
    x1 = (-b - r) / (2 * a)
    x2 = (-b + r) / (2 * a)
    lo, hi = (x1, x2) if x1 <= x2 else (x2, x1)
    print('%.4f %.4f' % (lo, hi))