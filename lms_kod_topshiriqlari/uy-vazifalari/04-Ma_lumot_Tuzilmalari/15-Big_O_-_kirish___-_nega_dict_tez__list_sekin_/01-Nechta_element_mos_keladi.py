big = set(input().split())
check = input().split()
c = 0
for x in check:
    if x in big:
        c += 1
print(c)