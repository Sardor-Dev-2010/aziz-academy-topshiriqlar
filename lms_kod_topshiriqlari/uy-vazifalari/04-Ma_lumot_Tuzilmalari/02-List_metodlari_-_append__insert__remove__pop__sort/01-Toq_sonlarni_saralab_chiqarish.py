N = int(input())
odd = []
for _ in range(N):
    x = int(input())
    if x % 2 != 0:
        odd.append(x)
odd.sort()
print(*odd)