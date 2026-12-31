import sys
vals=[int(x) for x in sys.stdin.read().split()]
print(sum(vals[1:1+vals[0]]))
