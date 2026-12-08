def saralash(sonlar):
    return sorted(sonlar)

def mediana(sonlar):
    s = saralash(sonlar)
    n = len(s)
    o = n // 2
    if n % 2 == 1:
        return s[o]
    return (s[o - 1] + s[o]) / 2

sonlar = list(map(int, input().split()))
print(*saralash(sonlar))
print(mediana(sonlar))