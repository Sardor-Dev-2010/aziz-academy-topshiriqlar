start = int(input())
step = int(input())
if step <= 0:
    print('CHEKSIZ')
v = start
c = 0
while step > 0 and v < 100:
    v += step
    c += 1
if step > 0:
    print(c)