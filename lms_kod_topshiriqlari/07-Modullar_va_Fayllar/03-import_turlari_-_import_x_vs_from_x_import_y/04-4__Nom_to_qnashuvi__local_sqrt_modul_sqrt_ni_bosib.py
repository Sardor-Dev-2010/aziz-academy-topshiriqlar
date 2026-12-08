def floor_sqrt(n):
    if n < 0:
        return 0
    x = 0
    while (x + 1) * (x + 1) <= n:
        x += 1
    return x

math_mod = {'sqrt': floor_sqrt}

n = int(input())
print(math_mod['sqrt'](n))