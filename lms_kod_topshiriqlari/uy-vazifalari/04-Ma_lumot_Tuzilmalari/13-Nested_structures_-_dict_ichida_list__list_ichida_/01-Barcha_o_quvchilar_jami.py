n = int(input())
total = 0
for _ in range(n):
    parts = input().split()
    total += len(parts) - 1
print(total)