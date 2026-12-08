def takrorlanmas_soni(sonlar):
    return len(set(sonlar))

sonlar = list(map(int, input().split()))
print(takrorlanmas_soni(sonlar))