import sys
yuza = lambda a, b: a*b
data = sys.stdin.read().split()
if data:
    print(yuza(int(data[0]), int(data[1])))