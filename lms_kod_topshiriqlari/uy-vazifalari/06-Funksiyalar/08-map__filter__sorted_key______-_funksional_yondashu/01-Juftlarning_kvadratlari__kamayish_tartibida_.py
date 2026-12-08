sonlar = list(map(int, input().split()))
juftlar = filter(lambda x: x % 2 == 0, sonlar)
kvadratlar = map(lambda x: x * x, juftlar)
print(*sorted(kvadratlar, reverse=True))