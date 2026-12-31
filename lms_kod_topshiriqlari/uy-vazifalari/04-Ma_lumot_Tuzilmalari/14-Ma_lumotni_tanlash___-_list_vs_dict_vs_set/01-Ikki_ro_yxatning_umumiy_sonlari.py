a = set(input().split())
b = set(input().split())
common = []
for x in a:
    if x in b:
        common.append(int(x))
common.sort()
print(*common)