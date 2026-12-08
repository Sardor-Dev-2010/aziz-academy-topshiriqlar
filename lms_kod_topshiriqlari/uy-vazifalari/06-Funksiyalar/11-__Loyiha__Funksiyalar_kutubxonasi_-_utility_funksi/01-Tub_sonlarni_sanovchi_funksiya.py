def tubmi(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i = i + 1
    return True

a, b = map(int, input().split())
soni = 0
for x in range(a, b + 1):
    if tubmi(x):
        soni = soni + 1
print(soni)