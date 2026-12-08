N = int(input())
first = int(input())
mn = first
mx = first
for _ in range(N - 1):
    x = int(input())
    if x < mn:
        mn = x
    if x > mx:
        mx = x
print(mx - mn)