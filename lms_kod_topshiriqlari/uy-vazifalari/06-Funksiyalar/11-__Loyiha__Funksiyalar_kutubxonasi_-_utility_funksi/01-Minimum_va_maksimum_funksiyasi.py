def min_max(sonlar):
    return min(sonlar), max(sonlar)

sonlar = list(map(int, input().split()))
mn, mx = min_max(sonlar)
print(mn, mx)