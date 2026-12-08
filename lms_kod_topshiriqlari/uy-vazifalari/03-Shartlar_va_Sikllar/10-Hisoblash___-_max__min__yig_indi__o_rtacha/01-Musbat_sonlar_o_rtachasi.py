N = int(input())
s = 0
c = 0
for _ in range(N):
    x = int(input())
    if x > 0:
        s += x
        c += 1
if c == 0:
    print(0)
else:
    print(s // c)