N = int(input())
stock = {}
for _ in range(N):
    p = input().split()
    stock[p[0]] = stock.get(p[0], 0) + int(p[1])
M = int(input())
for _ in range(M):
    p = input().split()
    stock[p[0]] = stock.get(p[0], 0) + int(p[1])
for k in sorted(stock):
    print(k, stock[k])