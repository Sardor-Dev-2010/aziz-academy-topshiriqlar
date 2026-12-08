sonlar = list(map(int, input().split()))
musbatlar = filter(lambda x: x > 0, sonlar)
print(*map(lambda x: x * 2, musbatlar))