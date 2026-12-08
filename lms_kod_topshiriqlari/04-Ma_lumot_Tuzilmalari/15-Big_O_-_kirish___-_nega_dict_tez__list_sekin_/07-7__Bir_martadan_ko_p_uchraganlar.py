from collections import Counter
sonlar = list(map(int, input().split()))
c = Counter(sonlar)
print(sum(1 for v in c.values() if v > 1))