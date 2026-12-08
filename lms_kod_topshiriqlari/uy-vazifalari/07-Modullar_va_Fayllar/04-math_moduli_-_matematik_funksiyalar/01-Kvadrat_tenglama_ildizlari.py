import math

a, b, c = map(int, input().split())
D = b * b - 4 * a * c
if D < 0:
    print("Haqiqiy ildiz yo'q")
elif D == 0:
    x = -b / (2 * a)
    if x == 0:
        x = 0.0
    print(round(x, 2))
else:
    x1 = (-b - math.sqrt(D)) / (2 * a)
    x2 = (-b + math.sqrt(D)) / (2 * a)
    r1, r2 = sorted([x1, x2])
    print(round(r1, 2), round(r2, 2))