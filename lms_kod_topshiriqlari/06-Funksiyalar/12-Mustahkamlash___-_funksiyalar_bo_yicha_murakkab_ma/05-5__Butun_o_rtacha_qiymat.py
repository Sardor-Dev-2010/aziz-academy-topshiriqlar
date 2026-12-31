def ortacha(sonlar):
    return sum(sonlar) // len(sonlar)

sonlar = list(map(int, input().split()))
print(ortacha(sonlar))