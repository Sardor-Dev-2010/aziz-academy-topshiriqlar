import sys
a,b=map(int,sys.stdin.read().split())
try:
    if b==0: raise ValueError('nolga bolish')
    print(a//b)
except ValueError as e: print(e)
