nums = [int(x) for x in input().split()]
freq = {}
for x in nums:
    freq[x] = freq.get(x, 0) + 1
best = None
bestc = -1
for x in freq:
    if best is None or freq[x] > bestc or (freq[x] == bestc and x < best):
        bestc = freq[x]
        best = x
print(best)