a = set(int(x) for x in input().split())
b = set(int(x) for x in input().split())
print('Ha' if a.issubset(b) else 'Yoq')