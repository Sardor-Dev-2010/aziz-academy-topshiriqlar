def juftlar(sonlar):
    return [s for s in sonlar if s % 2 == 0]

def toqlar(sonlar):
    return [s for s in sonlar if s % 2 != 0]

sonlar = list(map(int, input().split()))
print(*juftlar(sonlar))
print(*toqlar(sonlar))