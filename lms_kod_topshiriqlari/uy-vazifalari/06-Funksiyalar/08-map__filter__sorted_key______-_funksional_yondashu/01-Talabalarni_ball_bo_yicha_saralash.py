n = int(input())
talabalar = []
for _ in range(n):
    parts = input().split()
    talabalar.append((parts[0], int(parts[1])))

talabalar.sort(key=lambda t: -t[1])

for ism, ball in talabalar:
    print(ism, ball)