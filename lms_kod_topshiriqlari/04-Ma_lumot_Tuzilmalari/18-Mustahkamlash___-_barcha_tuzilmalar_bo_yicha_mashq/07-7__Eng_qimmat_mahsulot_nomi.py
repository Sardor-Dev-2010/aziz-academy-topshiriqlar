n = int(input())
names = []
prices = []
for _ in range(n):
    names.append(input())
    prices.append(int(input()))
print(names[prices.index(max(prices))])