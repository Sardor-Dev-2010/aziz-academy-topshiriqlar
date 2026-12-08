n = int(input())
tub = True
if n < 2:
    tub = False
else:
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            tub = False
            break
print('TUB' if tub else 'TUB EMAS')