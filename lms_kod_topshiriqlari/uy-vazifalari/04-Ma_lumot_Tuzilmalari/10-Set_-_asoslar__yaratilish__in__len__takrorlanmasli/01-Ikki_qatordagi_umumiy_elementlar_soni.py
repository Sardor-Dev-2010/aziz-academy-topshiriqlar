a = set(input().split())
b = set(input().split())
c = 0
for x in a:
    if x in b:
        c += 1
print(c)