def kichik_musbat(sonlar):
    musbat = [x for x in sonlar if x > 0]
    return min(musbat)

sonlar = list(map(int, input().split()))
print(kichik_musbat(sonlar))