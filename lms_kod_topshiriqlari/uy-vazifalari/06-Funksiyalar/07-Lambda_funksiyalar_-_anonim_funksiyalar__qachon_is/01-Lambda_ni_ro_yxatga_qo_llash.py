f = lambda x: x * x + 1

sonlar = list(map(int, input().split()))
print(*[f(x) for x in sonlar])