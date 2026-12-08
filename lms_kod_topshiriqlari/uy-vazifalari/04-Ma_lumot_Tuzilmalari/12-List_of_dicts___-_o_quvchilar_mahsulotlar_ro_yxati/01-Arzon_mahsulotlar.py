n = int(input())
items = []
for _ in range(n):
    p = input().split()
    items.append({'name': p[0], 'price': int(p[1])})
limit = int(input())
for it in items:
    if it['price'] < limit:
        print(it['name'])