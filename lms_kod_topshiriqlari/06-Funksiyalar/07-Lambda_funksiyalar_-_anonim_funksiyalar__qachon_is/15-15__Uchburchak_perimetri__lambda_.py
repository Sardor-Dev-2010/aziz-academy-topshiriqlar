import sys
perimetr = lambda a, b, c: a+b+c
data = sys.stdin.read().split()
if data:
    print(perimetr(int(data[0]), int(data[1]), int(data[2])))